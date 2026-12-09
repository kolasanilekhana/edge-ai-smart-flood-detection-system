import argparse
import json
from .pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(description="Edge-oriented flood-risk demo pipeline")
    parser.add_argument("--input", required=True, help="Sensor readings CSV")
    parser.add_argument("--training-data", required=True, help="Labelled training CSV")
    parser.add_argument("--output-dir", default="results")
    parser.add_argument("--normal-threshold", type=float, default=0.35)
    parser.add_argument("--warning-threshold", type=float, default=0.65)
    parser.add_argument("--random-state", type=int, default=42)
    parser.add_argument("--serial-port", default=None, help="Optional LoRa UART port, e.g. COM5")
    parser.add_argument("--baudrate", type=int, default=9600)
    args = parser.parse_args()
    metrics = run_pipeline(
        args.input, args.training_data, args.output_dir,
        args.normal_threshold, args.warning_threshold,
        args.random_state, args.serial_port, args.baudrate
    )
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
