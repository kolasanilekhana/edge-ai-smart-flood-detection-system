import pandas as pd
from flood_edge.data import validate_and_preprocess

def test_validation_removes_duplicate_and_fills_missing():
    df = pd.DataFrame({
        "timestamp": ["2026-01-01T00:00:00Z", "2026-01-01T00:01:00Z", "2026-01-01T00:01:00Z"],
        "rainfall_mm_h": [1.0, None, 2.0],
        "water_level_cm": [10, 11, 11],
        "soil_moisture_pct": [40, 41, 41],
        "humidity_pct": [60, 61, 61],
    })
    clean, report = validate_and_preprocess(df)
    assert len(clean) == 2
    assert clean["rainfall_mm_h"].isna().sum() == 0
    assert report["duplicate_timestamps_removed"] == 1
