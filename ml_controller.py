"""Versioned, advisory-only five-minute climate forecasting.

Predict observed future temperature and RH; never infer actuator commands or
nutrient setpoints from correlations. Only authenticated ESP ingest is eligible.
"""
import math
import os
import tempfile
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data_manager import parse_extras
from vpd_calculator import calculate_vpd, calculate_target_humidity, get_vpd_range

FEATURES = ["air_temperature", "humidity", "heater", "circulation_vent", "exhaust_vent"]
TARGETS = ["air_temperature", "humidity"]
HORIZON_MINUTES = 5
MIN_SAMPLES = 100
MIN_SPAN = pd.Timedelta(hours=24)


def prepare_data(historical_data):
    """Align one-minute observations to a measured target exactly five minutes later."""
    rows = []
    for stamp, raw in historical_data.iterrows():
        extras = parse_extras(raw.get("extras_json"))
        if extras.get("ingest_source") != "sensor_esp32_authenticated":
            continue
        if extras.get("calibration_active") or not extras.get("air_valid_sensor_count"):
            continue
        relays = extras.get("observed_relays", {})
        if not isinstance(relays, dict) or not all(isinstance(relays.get(k), bool) for k in FEATURES[2:]):
            continue
        device = extras.get("device_info", {})
        if not isinstance(device, dict) or device.get("actuator_controller") != "esp32_c3_online":
            continue
        rows.append({"timestamp": stamp, **{k: raw.get(k) for k in TARGETS},
                     **{k: int(relays[k]) for k in FEATURES[2:]}})
    if not rows:
        raise ValueError("No eligible authenticated climate observations")
    data = pd.DataFrame(rows).set_index("timestamp").sort_index()
    data.index = pd.to_datetime(data.index, errors="coerce")
    data = data[data.index.notna()].dropna()
    data = data[np.isfinite(data[FEATURES]).all(axis=1)]
    data = data[data.air_temperature.between(-5, 60) & data.humidity.between(0, 100)]
    if data.empty:
        raise ValueError("No valid climate observations")
    # Use last observation per minute, no interpolation across outages.
    data = data.groupby(data.index.floor("min")).last()
    future = data[TARGETS].copy()
    future.index -= pd.Timedelta(minutes=HORIZON_MINUTES)
    aligned = data.join(future.add_suffix("_future"), how="inner")
    X = aligned[FEATURES]
    y = aligned[[k + "_future" for k in TARGETS]].rename(columns=lambda k: k.removesuffix("_future"))
    return X, y


class MLController:
    MODEL_VERSION = 2

    def __init__(self, model_path=None):
        self.model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
        self.model_path = Path(model_path or os.environ.get("GROW_CLIMATE_MODEL", Path(__file__).parent / "data/climate_forecast_v2.joblib"))
        self.is_trained = False
        self.validation = {}
        if self.model_path.is_file():
            try:
                self.load_model(self.model_path)
            except Exception:
                # The legacy model is not compatible. Remain untrained.
                self.is_trained = False

    def train(self, X, y):
        if list(X.columns) != FEATURES or list(y.columns) != TARGETS or not X.index.equals(y.index):
            raise ValueError("Invalid feature or target schema")
        if len(X) < MIN_SAMPLES or not X.index.is_monotonic_increasing or X.index[-1]-X.index[0] < MIN_SPAN:
            raise ValueError("Need at least 100 valid pairs spanning 24 hours")
        split = int(len(X) * .8)
        cutoff = X.index[split]
        train = X.index + pd.Timedelta(minutes=HORIZON_MINUTES) < cutoff
        test = X.index >= cutoff
        if train.sum() < 60 or test.sum() < 20:
            raise ValueError("Insufficient independent training/test observations")
        candidate = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
        candidate.fit(X.loc[train], y.loc[train])
        prediction = candidate.predict(X.loc[test])
        truth = y.loc[test].to_numpy()
        baseline = X.loc[test, TARGETS].to_numpy()
        mae = np.abs(prediction-truth).mean(axis=0)
        baseline_mae = np.abs(baseline-truth).mean(axis=0)
        score = float(candidate.score(X.loc[test], y.loc[test]))
        if not np.isfinite(score) or not np.isfinite(mae).all():
            raise ValueError("Invalid validation metrics")
        validation = {"horizon_minutes": HORIZON_MINUTES, "train_samples": int(train.sum()),
                      "test_samples": int(test.sum()), "test_start": cutoff.isoformat(),
                      "mae": dict(zip(TARGETS, map(float, mae))),
                      "persistence_mae": dict(zip(TARGETS, map(float, baseline_mae))),
                      "r_squared": score,
                      "beats_persistence": bool((mae <= baseline_mae).all() and (mae < baseline_mae).any())}
        if not validation["beats_persistence"]:
            raise ValueError("Forecast does not outperform persistence on chronological holdout")
        self.model, self.validation, self.is_trained = candidate, validation, True
        return score

    def predict(self, X):
        if not self.is_trained or list(X.columns) != FEATURES:
            raise ValueError("Validated model and matching features required")
        return self.model.predict(X)

    def forecast(self, current_readings):
        if not self.is_trained:
            raise ValueError("Model not trained and validated")
        values = {}
        for key in TARGETS:
            value = current_readings.get(key)
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
                raise ValueError(f"Missing valid {key}")
            values[key] = value
        if not -5 <= values["air_temperature"] <= 60 or not 0 <= values["humidity"] <= 100:
            raise ValueError("Climate input outside sensor range")
        relays = current_readings.get("observed_relays", current_readings.get("relays", current_readings))
        if not isinstance(relays, dict):
            raise ValueError("Actual relay observations required")
        for key in FEATURES[2:]:
            if not isinstance(relays.get(key), bool):
                raise ValueError(f"Missing actual relay observation: {key}")
            values[key] = int(relays[key])
        temp, humidity = map(float, self.predict(pd.DataFrame([values], columns=FEATURES))[0])
        if not -5 <= temp <= 60 or not 0 <= humidity <= 100:
            raise ValueError("Forecast outside physical range")
        return {"horizon_minutes": HORIZON_MINUTES, "air_temperature": round(temp, 2),
                "humidity": round(humidity, 2), "vpd": calculate_vpd(temp, humidity),
                "vpd_source": "forecast_leaf_minus_2c", "advisory_only": True}

    def predict_optimal_vpd_conditions(self, current_readings, growth_stage="early_grow"):
        # Deterministic reference, not a learned optimal setpoint.
        low, high, _, _ = get_vpd_range(growth_stage)
        temp = current_readings.get("air_temperature")
        if not isinstance(temp, (int, float)) or not math.isfinite(temp):
            raise ValueError("Valid air temperature required")
        humidity = calculate_target_humidity(temp, growth_stage)
        return {"suggested_temperature": temp, "suggested_humidity": humidity,
                "predicted_vpd": calculate_vpd(temp, humidity), "target_vpd_range": (low, high),
                "vpd_optimal": (low+high)/2, "growth_stage": growth_stage,
                "source": "configured_vpd_reference", "advisory_only": True}

    def predict_optimal_grow_conditions(self, current_readings, growth_stage="early_grow"):
        # No EC/pH recommendations can be learned from climate history.
        return self.predict_optimal_vpd_conditions(current_readings, growth_stage)

    def detect_anomalies(self, current_readings, threshold=2.0):
        ranges = {"air_temperature": (18, 35), "humidity": (40, 80),
                  "water_temperature": (15, 30), "ec": (.5, 3.5), "ph": (5.5, 7.5)}
        out = []
        for key, (low, high) in ranges.items():
            value = current_readings.get(key)
            if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
                if not low <= value <= high:
                    out.append(f"{key}: {value} out of range [{low}-{high}]")
        return out

    def save_model(self, filename=None):
        if not self.is_trained or not self.validation.get("beats_persistence"):
            raise ValueError("Only validated models may be saved")
        path = Path(filename or self.model_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            tmp = Path(handle.name)
        try:
            joblib.dump({"version": self.MODEL_VERSION, "features": FEATURES, "targets": TARGETS,
                         "model": self.model, "validation": self.validation}, tmp)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)

    def load_model(self, filename):
        artifact = joblib.load(filename)
        if (not isinstance(artifact, dict) or artifact.get("version") != self.MODEL_VERSION
                or artifact.get("features") != FEATURES or artifact.get("targets") != TARGETS
                or not artifact.get("validation", {}).get("beats_persistence")):
            raise ValueError("Incompatible or unvalidated climate model")
        self.model, self.validation = artifact["model"], artifact["validation"]
        self.is_trained = True
