from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
out = Path("data/demo")
out.mkdir(parents=True, exist_ok=True)

def make_rows(n, start, training=False):
    rows = []
    for i in range(n):
        event = (i % 80) >= 55
        rainfall = max(0, rng.normal(18 if event else 3, 8 if event else 2))
        level = max(2, rng.normal(82 if event else 35, 10 if event else 7))
        soil = np.clip(rng.normal(88 if event else 48, 6), 0, 100)
        humidity = np.clip(rng.normal(91 if event else 65, 5), 0, 100)
        row = {
            "timestamp": (pd.Timestamp(start, tz="UTC") + pd.Timedelta(minutes=i)).isoformat(),
            "rainfall_mm_h": round(rainfall, 3),
            "water_level_cm": round(level, 3),
            "soil_moisture_pct": round(soil, 3),
            "humidity_pct": round(humidity, 3)
        }
        if training:
            row["label"] = int(event)
        rows.append(row)
    return rows

pd.DataFrame(make_rows(240, "2026-01-01", True)).to_csv(out / "training_data.csv", index=False)
demo = pd.DataFrame(make_rows(120, "2026-02-01", False))
# Add a few realistic data-quality issues for pipeline demonstration.
demo.loc[12, "humidity_pct"] = np.nan
demo.loc[37, "rainfall_mm_h"] = -4
demo.to_csv(out / "sensor_readings.csv", index=False)
print("Generated deterministic bundled example datasets in data/demo/")
