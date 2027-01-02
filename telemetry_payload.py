"""
Normalize JSON bodies from the grow-room ESP before they hit DataManager.
Supports flat keys, nested `relays` / `relay_states`, modern light state,
legacy water_pump → pump alias, and device_info with I2C scan results.
"""

from __future__ import annotations

from typing import Any
import json
import math

_RELAY_KEYS = frozenset({"light", "heater", "pump", "circulation_vent", "exhaust_vent", "lamp_cooling"})

# Valid ranges for sensor values (prevent unrealistic/erroneous data)
_VALUE_RANGES = {
    "air_temperature": (-5.0, 60.0),
    "water_temperature": (-5.0, 50.0),
    "case_temperature": (-10.0, 80.0),
    "humidity": (0.0, 100.0),
    "light_level": (0.0, 200000.0),
    "ec": (0.0, 10.0),
    "ph": (0.0, 14.0),
    "vpd": (-5.0, 10.0),
    "vpd_air": (0.0, 10.0),
    "leaf_temperature_c": (-5.0, 80.0),
    "tds_ppm": (0.0, 10000.0),
    "ph_voltage": (0.0, 3.3),
    "tds_voltage": (0.0, 3.3),
    "dht1_temperature": (-5.0, 60.0),
    "dht1_humidity": (0.0, 100.0),
    "dht2_temperature": (-5.0, 60.0),
    "dht2_humidity": (0.0, 100.0),
    "dht3_temperature": (-5.0, 60.0),
    "dht3_humidity": (0.0, 100.0),
    "ds18b20_1_temperature": (-5.0, 50.0),
    "ds18b20_2_temperature": (-5.0, 50.0),
}


def relay_extra_status(value: str | dict[str, Any] | None, key: str) -> bool | None:
    """Return a stored, explicitly boolean relay observation, or unknown.

    Handles SQLite JSON strings and PostgreSQL JSON/JSONB dictionaries
    without interpreting absent states as switched off.
    """
    if key not in ("light", "lamp_cooling"):
        return None
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except (ValueError, TypeError):
            return None
    if not isinstance(value, dict):
        return None
    state = value.get(key)
    return state if isinstance(state, bool) else None


def _validate_range(key: str, value: float | None) -> float | None:
    """Clamp numeric values to expected ranges. Return None if invalid."""
    if value is None or isinstance(value, bool):
        return None
    if key not in _VALUE_RANGES:
        return value
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    low, high = _VALUE_RANGES[key]
    if not math.isfinite(v) or v < low or v > high:
        return None  # Reject out-of-range values
    return v


def normalize_ingest_payload(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise TypeError("payload must be a JSON object")
    out: dict[str, Any] = dict(raw)

    # Validate numeric sensor fields
    for key in _VALUE_RANGES.keys():
        if key in out:
            out[key] = _validate_range(key, out[key])

    nested = raw.get("relays")
    if nested is None:
        nested = raw.get("relay_states")
    if isinstance(nested, dict):
        for k in _RELAY_KEYS:
            if k in nested:
                out[k] = nested[k] if isinstance(nested[k], bool) else None

    if isinstance(nested, dict) and "water_pump" in nested and "pump" not in nested:
        out["pump"] = nested["water_pump"] if isinstance(nested["water_pump"], bool) else None
    if "water_pump" in raw and "pump" not in out:
        out["pump"] = raw["water_pump"] if isinstance(raw["water_pump"], bool) else None

    for key in _RELAY_KEYS:
        if key in out and not isinstance(out[key], bool):
            out[key] = None
    if out.get("ph_alarm") == "sensor_fault":
        out["ph"] = None
    for i in range(1, 4):
        t, h = f"dht{i}_temperature", f"dht{i}_humidity"
        if out.get(t) == 0 and out.get(h) == 0:
            out[t] = out[h] = None
    if out.get("air_temperature") == 0 and out.get("humidity") == 0:
        out["air_temperature"] = out["humidity"] = None

    # Preserve device_info (I2C scan results, firmware version, etc.)
    device_info = raw.get("device_info")
    if isinstance(device_info, dict):
        out["device_info"] = device_info

    return out

