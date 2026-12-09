import pandas as pd

BASE_FEATURES = [
    "rainfall_mm_h", "water_level_cm",
    "soil_moisture_pct", "humidity_pct"
]

def build_features(df: pd.DataFrame, window: int = 3) -> pd.DataFrame:
    out = df.copy()
    for col in BASE_FEATURES:
        out[f"{col}_delta"] = out[col].diff().fillna(0.0)
        out[f"{col}_mean"] = out[col].rolling(window, min_periods=1).mean()
    return out
