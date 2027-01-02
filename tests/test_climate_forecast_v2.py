import math
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
import json

import numpy as np
import pandas as pd

from data_manager import DataManager
from telemetry_payload import normalize_ingest_payload
from ml_controller import MLController, prepare_data, FEATURES, TARGETS


class HistoryTests(unittest.TestCase):
    def test_partial_water_and_firmware_vpd(self):
        dm = DataManager(":memory:")
        stamp = datetime.now().replace(microsecond=0)
        dm.add_data_point({"timestamp": stamp, "water_temperature": 21., "ph": 6.2, "ec": 1.4})
        dm.add_data_point({"timestamp": stamp+timedelta(seconds=1), "air_temperature": 25.,
                           "humidity": 60., "vpd": .82, "vpd_air": 1.27,
                           "vpd_source": "verified_infrared_leaf"})
        points = dm.get_telemetry_series(start=stamp-timedelta(seconds=1), end=stamp+timedelta(seconds=3))
        self.assertEqual(len(points), 2)
        self.assertEqual(points[0]["ph"], 6.2)
        self.assertNotIn("air_temperature", points[0])
        self.assertEqual(points[1]["vpd"], .82)
        self.assertEqual(points[1]["vpd_air"], 1.27)
        self.assertEqual(points[1]["vpd_source"], "verified_infrared_leaf")

    def test_downsampling_preserves_extrema(self):
        dm = DataManager(":memory:")
        stamp = datetime.now().replace(microsecond=0)
        for i in range(50):
            dm.add_data_point({"timestamp": stamp + timedelta(seconds=i), "water_temperature": 40. if i == 2 else 20.})
        points = dm.get_telemetry_series(start=stamp, end=stamp+timedelta(minutes=1), max_points=10)
        self.assertEqual(len(points), 10)
        self.assertEqual(max(p["ranges"]["water_temperature"]["max"] for p in points), 40.)

    def test_target_band_counts_exclude_legacy(self):
        dm = DataManager(":memory:")
        stamp = datetime.now().replace(microsecond=0)
        for i in range(25):
            dm.add_data_point({"timestamp": stamp+timedelta(seconds=i), "vpd": .7 if i % 2 == 0 else 1.1,
                "vpd_source": "leaf_air_minus_2c", "vpd_target_min_kpa": .4, "vpd_target_max_kpa": .8,
                "ingest_source": "sensor_esp32_authenticated" if i < 20 else "legacy_unknown"})
        points = dm.get_telemetry_series(start=stamp, end=stamp+timedelta(minutes=1), max_points=10)
        self.assertEqual(sum(p["vpd_target_samples"] for p in points), 20)
        self.assertEqual(sum(p["vpd_target_hits"] for p in points), 10)

    def test_invalid_sensor_and_relay(self):
        data = normalize_ingest_payload({"ph": float("nan"), "ec": float("inf"),
            "humidity": True, "relays": {"heater": "false", "water_pump": False}})
        self.assertIsNone(data["ph"])
        self.assertIsNone(data["ec"])
        self.assertIsNone(data["humidity"])
        self.assertIsNone(data["heater"])
        self.assertIs(data["pump"], False)


class ForecastTests(unittest.TestCase):
    @staticmethod
    def observations(n=3000):
        index = pd.date_range("2026-12-01", periods=n, freq="min")
        phase = np.arange(n) % 120
        heat = phase < 60
        temp = 20 + np.where(heat, phase, 120-phase) * .1
        humidity = 70 - np.where(heat, phase, 120-phase) * .2
        extras = [json.dumps({"ingest_source": "sensor_esp32_authenticated",
            "air_valid_sensor_count": 2, "device_info": {"actuator_controller": "esp32_c3_online"},
            "observed_relays": {"heater": bool(h), "circulation_vent": True, "exhaust_vent": not bool(h)}})
            for h in heat]
        return pd.DataFrame({"air_temperature": temp, "humidity": humidity, "extras_json": extras}, index=index)

    def test_unknown_provenance_excluded(self):
        data = self.observations(20)
        data["extras_json"] = "{}"
        with self.assertRaises(ValueError):
            prepare_data(data)

    def test_horizon_temporal_validation_and_reload(self):
        data = self.observations()
        X, y = prepare_data(data)
        self.assertEqual(list(X.columns), FEATURES)
        self.assertEqual(list(y.columns), TARGETS)
        self.assertAlmostEqual(y.iloc[0]["air_temperature"], data.iloc[5]["air_temperature"])
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"model.joblib"
            ml = MLController(path)
            ml.train(X, y)
            self.assertTrue(ml.validation["beats_persistence"])
            ml.save_model()
            loaded = MLController(path)
            self.assertTrue(loaded.is_trained)
            pred = loaded.forecast({"air_temperature": 22., "humidity": 66., "heater": True,
                                    "exhaust_vent": False, "circulation_vent": True})
            self.assertTrue(pred["advisory_only"])
            self.assertEqual(pred["horizon_minutes"], 5)
            self.assertGreater(pred["air_temperature"], 22.)
            with self.assertRaises(ValueError):
                loaded.forecast({"air_temperature": 22., "humidity": 66.})

    def test_missing_data_gap_not_interpolated(self):
        data = self.observations(20)
        data = data.drop(data.index[5])
        X, _ = prepare_data(data)
        self.assertNotIn(data.index[0], X.index)


if __name__ == "__main__":
    unittest.main()
