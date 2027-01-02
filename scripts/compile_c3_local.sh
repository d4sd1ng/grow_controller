#!/usr/bin/env bash
# Compile-only diagnostic for the C3, using the installed or isolated Arduino toolchain.
# No Git checkout/reset, no real device credentials, no upload.
set -euo pipefail

repo="${1:-.}"
ref="${2:-HEAD}"
repo="$(git -C "$repo" rev-parse --show-toplevel)"
commit="$(git -C "$repo" rev-parse --verify "$ref^{commit}")"
work="$(mktemp -d "${TMPDIR:-/tmp}/grow-c3-build.XXXXXXXX")"
trap 'printf "\nBuild and diagnostic files: %s\n" "$work"' EXIT
mkdir -p "$work/source" "$work/output"
cli="${ARDUINO_CLI:-}"
if [[ -z "$cli" ]]; then
  cli="$(command -v arduino-cli || true)"
fi
if [[ -z "$cli" ]]; then
  # Arduino IDE installations sometimes carry a private CLI binary.
  for d in /opt/arduino-ide /opt/ArduinoIDE /opt/arduino /usr/local/lib/arduino-ide "$HOME/.local/opt/arduino-ide" "$HOME/Applications"; do
    if [[ -d "$d" ]]; then
      cli="$(find "$d" -maxdepth 7 -type f -name arduino-cli -executable -print -quit 2>/dev/null || true)"
      [[ -z "$cli" ]] || break
    fi
  done
fi
if [[ -z "$cli" || ! -x "$cli" ]]; then
  # Fetch the pinned official Linux x86-64 release in the temporary directory.
  [[ "$(uname -s)" == Linux && "$(uname -m)" == x86_64 ]] || {
    echo 'Set ARDUINO_CLI to a compatible executable.' >&2; exit 2;
  }
  echo 'Arduino CLI not found; downloading the official pinned release 1.3.1.'
  curl --fail --location --retry 2 -o "$work/release.json" \
    https://api.github.com/repos/arduino/arduino-cli/releases/tags/v1.3.1
  python3 - "$work" <<'PYTHON'
import json, pathlib, sys
d = pathlib.Path(sys.argv[1])
release = json.loads((d / "release.json").read_text())
assets = release["assets"]
binary = next(a for a in assets if a["name"] == "arduino-cli_1.3.1_Linux_64bit.tar.gz")
checksums = next(a for a in assets if a["name"].endswith("checksums.txt"))
(d / "asset-urls.txt").write_text(binary["browser_download_url"] + "\n" + checksums["browser_download_url"] + "\n")
PYTHON
  mapfile -t urls < "$work/asset-urls.txt"
  archive=arduino-cli_1.3.1_Linux_64bit.tar.gz
  curl --fail --location --retry 2 -o "$work/$archive" "${urls[0]}"
  curl --fail --location --retry 2 -o "$work/checksums.txt" "${urls[1]}"
  (cd "$work"; awk -v file="$archive" '$2 == file || $2 == "*" file {print}' checksums.txt > checksum-selected.txt; test -s checksum-selected.txt; sha256sum -c checksum-selected.txt)
  tar -xzf "$work/$archive" -C "$work" arduino-cli
  cli="$work/arduino-cli"
fi
args=()
if [[ -n "${ARDUINO_CLI_CONFIG_FILE:-}" ]]; then
  args+=(--config-file "$ARDUINO_CLI_CONFIG_FILE")
elif [[ -f "$HOME/.arduinoIDE/arduino-cli.yaml" ]]; then
  args+=(--config-file "$HOME/.arduinoIDE/arduino-cli.yaml")
fi

printf 'Commit: %s\nCLI: %s\nBuild directory: %s\n' "$commit" "$cli" "$work"
# Reuse installed dependencies when available. Otherwise install the CI-pinned
# dependencies into a private directory, not into the user's Arduino installation.
core_list="$("$cli" "${args[@]}" core list 2>&1 || true)"
lib_list="$("$cli" "${args[@]}" lib list 2>&1 || true)"
if ! grep -Eq '^esp32:esp32[[:space:]]' <<<"$core_list" ||
   ! grep -Eq '^ArduinoJson[[:space:]]+7\.' <<<"$lib_list"; then
  echo 'ESP32 core or ArduinoJson 7 missing; setting up isolated build dependencies.'
  cat > "$work/arduino-cli.yaml" <<EOF
board_manager:
  additional_urls:
    - https://espressif.github.io/arduino-esp32/package_esp32_index.json
directories:
  data: "$work/data"
  downloads: "$work/downloads"
  user: "$work/user"
EOF
  args=(--config-file "$work/arduino-cli.yaml")
  {
    "$cli" "${args[@]}" core update-index
    "$cli" "${args[@]}" core install esp32:esp32@3.3.12
    "$cli" "${args[@]}" lib update-index
    "$cli" "${args[@]}" lib install ArduinoJson@7.4.3
  } 2>&1 | tee "$work/dependency-install.log"
fi
{
  "$cli" "${args[@]}" version
  "$cli" "${args[@]}" core list
  "$cli" "${args[@]}" lib list
} 2>&1 | tee "$work/toolchain.log"

git -C "$repo" archive "$commit" firmware/C3 | tar -xf - -C "$work/source"
sketch="$work/source/firmware/C3"
if ! grep -Eq 'HARDWARE_OUTPUTS_ARMED[[:space:]]*=[[:space:]]*false;' "$sketch/C3.ino"; then
  echo 'Hardware output lock absent; refusing this build.' >&2
  exit 3
fi
if grep -Eq 'PCA_FAN_FIRST|applyFan\(' "$sketch/C3.ino"; then
  printf '%s\n' 'Obsolete PCA fan-control source detected; refusing this build.' >&2
  exit 3
fi

cat > "$sketch/device_secrets.h" <<'HEADER'
#pragma once
const char *WIFI_SSID = "CI_NO_WIFI";
const char *WIFI_PASS = "CI_NON_SECRET_PLACEHOLDER";
const char *TELEMETRY_API_KEY = "CI_DUMMY_KEY_ONLY";
HEADER

# Use the installed core and ArduinoJson; their versions are recorded above.
# If a dependency is missing, the compiler error is preserved in compile.log.
printf 'C3 SHA: %s\n' "$(git -C "$repo" rev-parse "$commit:firmware/C3/C3.ino")"
set +e
"$cli" "${args[@]}" compile --fqbn esp32:esp32:esp32c3 --warnings all --output-dir "$work/output" "$sketch" 2>&1 | tee "$work/compile.log"
status="${PIPESTATUS[0]}"
set -e
if [[ "$status" == 0 ]]; then
  printf 'COMPILE PASSED: %s (dummy credentials, NO upload)\n' "$commit"
else
  printf 'COMPILE FAILED: exit %s\n' "$status" >&2
fi
printf '%s\n' "$status" > "$work/exit-code.txt"
exit "$status"
