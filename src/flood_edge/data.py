from __future__ import annotations
import pandas as pd

REQUIRED_COLUMNS = [
    "timestamp", "rainfall_mm_h", "water_level_cm",
    "soil_moisture_pct", "humidity_pct"
]
RANGES = {
    "rainfall_mm_h": (0.0, 500.0),
    "water_level_cm": (0.0, 2000.0),
    "soil_moisture_pct": (0.0, 100.0),
    "humidity_pct": (0.0, 100.0),
}

def load_sensor_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df[REQUIRED_COLUMNS].copy()

def validate_and_preprocess(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    data = df.copy()
    data["timestamp"] = pd.to_datetime(data["timestamp"], utc=True, errors="coerce")
    invalid_timestamps = int(data["timestamp"].isna().sum())
    data = data.dropna(subset=["timestamp"]).sort_values("timestamp")
    duplicate_timestamps = int(data["timestamp"].duplicated().sum())
    data = data.drop_duplicates(subset=["timestamp"], keep="last")

    range_violations = {}
    for col, (lo, hi) in RANGES.items():
        data[col] = pd.to_numeric(data[col], errors="coerce")
        bad = data[col].notna() & ~data[col].between(lo, hi)
        range_violations[col] = int(bad.sum())
        data.loc[bad, col] = float("nan")

    missing_before_fill = {c: int(data[c].isna().sum()) for c in RANGES}
    data[list(RANGES)] = data[list(RANGES)].interpolate(limit_direction="both")
    data[list(RANGES)] = data[list(RANGES)].ffill().bfill()
    data = data.dropna(subset=list(RANGES))
    intervals = data["timestamp"].diff().dt.total_seconds().dropna()
    report = {
        "input_rows": int(len(df)),
        "output_rows": int(len(data)),
        "invalid_timestamps": invalid_timestamps,
        "duplicate_timestamps_removed": duplicate_timestamps,
        "range_violations": range_violations,
        "missing_values_before_fill": missing_before_fill,
        "median_sampling_interval_s": float(intervals.median()) if len(intervals) else None,
        "nonpositive_intervals": int((intervals <= 0).sum()),
    }
    return data.reset_index(drop=True), report
