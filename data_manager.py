import math
import json
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import pandas as pd

from env_config import get_grow_data_db_path, get_grow_data_retention_days
from telemetry_store import STORE_COLUMNS, TelemetryStore, get_shared_telemetry_store
from vpd_calculator import calculate_vpd

_LOG_COLUMNS = [
    "timestamp",
    *STORE_COLUMNS,
]


def _json_safe_extras(data_point: dict[str, Any]) -> dict[str, Any]:
    """Fields not in the fixed log schema (ESP32 extras, nested relay state, …)."""
    core = set(_LOG_COLUMNS)
    out: dict[str, Any] = {}
    for k, v in data_point.items():
        if k in core or k == "timestamp":
            continue
        if isinstance(v, (dict, list, str, int, float, bool)) or v is None:
            out[k] = v
        else:
            out[k] = str(v)
    return out


def parse_extras(value: Any) -> dict:
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except (ValueError, TypeError):
            return {}
    return value if isinstance(value, dict) else {}


class DataManager:
    """
    Normalizes incoming readings (local sim + optional ESP payload), persists to SQLite,
    and serves time-range queries for charts. One physical ESP32 can fill the same row:
    map its JSON keys into these fields in your ingest layer later.
    """

    def __init__(
        self,
        db_path: str | Path | None = None,
        retention_days: int | None = None,
    ) -> None:
        self._explicit_db = db_path is not None
        if db_path is not None:
            rd = retention_days if retention_days is not None else get_grow_data_retention_days()
            self._store = TelemetryStore(db_path, rd)
        else:
            self._store = get_shared_telemetry_store()

    def _normalize_row(self, data_point: dict[str, Any]) -> dict[str, Any]:
        row: dict[str, Any] = {col: data_point.get(col) for col in _LOG_COLUMNS if col != "timestamp"}
        row["timestamp"] = data_point.get("timestamp", datetime.now())
        for key in ("circulation_vent", "exhaust_vent", "heater", "pump"):
            if row.get(key) is None:
                row[key] = False
            else:
                row[key] = bool(row[key])
        return row

    def add_data_point(self, data_point: dict[str, Any]) -> None:
        row = self._normalize_row(data_point)
        extras = _json_safe_extras(data_point)
        # Legacy fixed DB columns are NOT NULL. Preserve observation validity separately.
        extras["observed_relays"] = {
            k: data_point[k] for k in ("circulation_vent", "exhaust_vent", "heater", "pump", "light", "lamp_cooling")
            if isinstance(data_point.get(k), bool)
        }
        device = extras.get("device_info")
        if isinstance(device, dict) and device.get("actuator_controller") == "esp32_c3_offline":
            extras["observed_relays"] = {}
        self._store.insert_reading(row, extras)

    def ping_db(self) -> None:
        self._store.ping()

    def get_historical_data(self, start_time: datetime, end_time: datetime) -> pd.DataFrame:
        return self._store.query_range(start_time, end_time)

    def get_latest_reading(self) -> dict[str, Any] | None:
        row = self._store.fetch_latest()
        if row is not None:
            extras = parse_extras(row.get("extras"))
            row["source"] = extras.get("ingest_source", "legacy_unknown")
            row["observed_relays"] = extras.get("observed_relays", {})
            row["received_at_utc"] = extras.get("received_at_utc")
        return row

    def get_control_state(self) -> dict[str, Any]:
        return self._store.get_control_state()

    def set_control_mode(self, mode: str) -> None:
        self._store.set_control_mode(mode)

    def set_control_targets_partial(self, updates: dict[str, Any], *, switch_to_manual: bool = True) -> None:
        self._store.set_control_targets_partial(updates, switch_to_manual=switch_to_manual)

    def sync_relay_targets_from_automation(self, snapshot: dict[str, bool]) -> None:
        self._store.sync_relay_targets_from_automation(snapshot)

    def add_alert(self, severity: str, message: str, source: str | None = None) -> None:
        self._store.append_alert(severity, message, source)

    def get_alerts_recent(self, limit: int = 50) -> list[dict[str, Any]]:
        return self._store.fetch_alerts_recent(limit)

    def get_telemetry_series(
        self,
        *,
        start: datetime,
        end: datetime,
        max_points: int = 200,
    ) -> list[dict[str, Any]]:
        """Downsampled time series from SQLite for charts (e.g. CYD / web)."""
        df = self._store.query_range(start, end)
        if df.empty:
            return []
        cap = max(10, min(2000, max_points))
        metrics = ("air_temperature", "humidity", "ec", "ph", "water_temperature",
                   "case_temperature", "light_level", "vpd", "vpd_air", "leaf_temperature_c",
                   "tds_ppm", "level_liters", "level_percent",
                   "dht1_temperature", "dht1_humidity", "dht2_temperature", "dht2_humidity",
                   "dht3_temperature", "dht3_humidity")
        out = []
        for ts_idx, row in df.iterrows():
            extras = parse_extras(row.get("extras_json"))
            point = {"ts": ts_idx.isoformat(), "received_at_utc": extras.get("received_at_utc"),
                     "source": extras.get("ingest_source", "legacy_unknown")}
            for key in metrics:
                value = row.get(key) if key in STORE_COLUMNS else extras.get(key)
                if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
                    point[key] = float(value)
            if "vpd" in point:
                point["vpd_source"] = extras.get("vpd_source", "historical_unspecified")
            elif "vpd" not in extras and "air_temperature" in point and "humidity" in point:
                point["vpd"] = calculate_vpd(point["air_temperature"], point["humidity"])
                point["vpd_source"] = "server_estimate_leaf_minus_2c"
            low, high = extras.get("vpd_target_min_kpa"), extras.get("vpd_target_max_kpa")
            if (point["source"] == "sensor_esp32_authenticated"
                    and point.get("vpd_source") in ("verified_infrared_leaf", "leaf_air_minus_2c")
                    and "vpd" in point and not extras.get("calibration_active")
                    and isinstance(low, (int, float)) and isinstance(high, (int, float))
                    and math.isfinite(low) and math.isfinite(high) and 0 <= low <= high <= 10):
                point["vpd_target_samples"] = 1
                point["vpd_target_hits"] = int(low <= point["vpd"] <= high)
            else:
                point["vpd_target_samples"] = point["vpd_target_hits"] = 0
            if isinstance(extras.get("observed_relays"), dict):
                point["observed_relays"] = extras["observed_relays"]
            out.append(point)
        if len(out) > cap:
            # Time-ordered buckets; retain the latest valid value and extrema for each metric.
            buckets = []
            for i in range(cap):
                rows = out[i * len(out) // cap:(i + 1) * len(out) // cap]
                point = dict(rows[-1])
                point["sample_count"] = len(rows)
                point["vpd_target_samples"] = sum(r["vpd_target_samples"] for r in rows)
                point["vpd_target_hits"] = sum(r["vpd_target_hits"] for r in rows)
                sources = {r["source"] for r in rows}
                point["source"] = next(iter(sources)) if len(sources) == 1 else "mixed"
                point["bucket_start"] = rows[0]["ts"]
                point["ranges"] = {}
                for key in metrics:
                    samples = [r[key] for r in rows if key in r]
                    if samples:
                        point["ranges"][key] = {"min": min(samples), "max": max(samples), "count": len(samples)}
                buckets.append(point)
            return buckets
        return out

    def generate_mock_data(self) -> None:
        if not self._explicit_db:
            raise RuntimeError("Mock data requires an explicit isolated database")
        end_time = datetime.now()
        start_time = end_time - timedelta(days=7)
        date_range = pd.date_range(start=start_time, end=end_time, freq="5min")

        mock_data = pd.DataFrame(
            {
                "timestamp": date_range,
                "air_temperature": [round(random.uniform(20, 30), 1) for _ in range(len(date_range))],
                "water_temperature": [round(random.uniform(18, 28), 1) for _ in range(len(date_range))],
                "case_temperature": [round(random.uniform(22, 32), 1) for _ in range(len(date_range))],
                "humidity": [round(random.uniform(40, 70)) for _ in range(len(date_range))],
                "light_level": [round(random.uniform(0, 2000)) for _ in range(len(date_range))],
                "ec": [round(random.uniform(0.5, 3.0), 2) for _ in range(len(date_range))],
                "ph": [round(random.uniform(5.5, 7.5), 2) for _ in range(len(date_range))],
                "circulation_vent": [random.choice([True, False]) for _ in range(len(date_range))],
                "exhaust_vent": [random.choice([True, False]) for _ in range(len(date_range))],
                "heater": [random.choice([True, False]) for _ in range(len(date_range))],
                "pump": [random.choice([True, False]) for _ in range(len(date_range))],
            }
        )
        mock_data.set_index("timestamp", inplace=True)
        self._store.bulk_load_dataframe(mock_data)

    def export_to_csv(self, start_time: datetime, end_time: datetime, file_path: str) -> None:
        """Export telemetry data to CSV file or buffer."""
        df = self.get_historical_data(start_time, end_time)
        if df.empty:
            raise ValueError("No data available for the specified time range")
        import io
        if hasattr(file_path, 'write'):
            file_path.write(df.to_csv(index=True))
        else:
            df.to_csv(file_path, index=True)

    def export_to_json(self, start_time: datetime, end_time: datetime, file_path: str) -> None:
        """Export telemetry data to JSON file."""
        df = self.get_historical_data(start_time, end_time)
        if df.empty:
            raise ValueError("No data available for the specified time range")
        df.reset_index(inplace=True)
        df['timestamp'] = df['timestamp'].apply(lambda x: x.isoformat() if hasattr(x, 'isoformat') else str(x))
        df.to_json(file_path, orient='records', indent=2)
