from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .data import load_sensor_csv, validate_and_preprocess
from .model import train_model, predict_risk
from .lora import make_alert_message, send_uart

def run_pipeline(input_path: str, training_path: str, output_dir: str = "results",
                 normal_threshold: float = 0.35, warning_threshold: float = 0.65,
                 random_state: int = 42, serial_port: str | None = None,
                 baudrate: int = 9600):
    outdir = Path(output_dir)
    (outdir / "figures").mkdir(parents=True, exist_ok=True)

    raw = load_sensor_csv(input_path)
    processed, validation = validate_and_preprocess(raw)
    if processed.empty:
        raise ValueError("No valid sensor records remain after validation")

    training = pd.read_csv(training_path)
    model = train_model(training, random_state=random_state)
    predictions = predict_risk(model, processed)

    def level(p):
        if p < normal_threshold:
            return "NORMAL"
        if p < warning_threshold:
            return "WARNING"
        return "HIGH_RISK"

    predictions["alert_level"] = predictions["risk_probability"].map(level)
    merged = processed.merge(predictions, on="timestamp", how="left")

    processed.to_csv(outdir / "processed_sensor_data.csv", index=False)
    merged.to_csv(outdir / "flood_predictions.csv", index=False)
    (outdir / "validation_report.json").write_text(json.dumps(validation, indent=2))
    metrics = {
        "records_processed": int(len(merged)),
        "alert_counts": {str(k): int(v) for k, v in predictions["alert_level"].value_counts().items()},
        "mean_risk_probability": float(predictions["risk_probability"].mean()),
        "data_source": "Bundled project sensor and labelled training CSV files",
        "execution_note": "Software pipeline output; not a physical sensor, Jetson, or LoRa field measurement.",
        "model": "RandomForestClassifier trained on supplied training CSV"
    }
    (outdir / "run_metrics.json").write_text(json.dumps(metrics, indent=2))

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(predictions["timestamp"], predictions["risk_probability"], label="Predicted risk")
    ax.axhline(normal_threshold, linestyle="--", label="Warning threshold")
    ax.axhline(warning_threshold, linestyle="--", label="High-risk threshold")
    ax.set_ylim(0, 1)
    ax.set_xlabel("Timestamp")
    ax.set_ylabel("Risk probability")
    ax.set_title("Flood-risk inference demonstration")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(outdir / "figures" / "flood_risk_timeline.png", dpi=150)
    plt.close(fig)

    messages = [
        make_alert_message(row.timestamp, row.risk_probability, row.alert_level)
        for row in predictions.itertuples(index=False)
    ]
    sent = send_uart(messages, serial_port, baudrate) if serial_port else 0
    metrics["uart_messages_sent"] = sent
    (outdir / "run_metrics.json").write_text(json.dumps(metrics, indent=2))
    return metrics
