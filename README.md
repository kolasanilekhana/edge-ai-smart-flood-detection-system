# Edge-AI Smart Flood Detection System

A reproducible Python implementation of an edge-oriented flood-monitoring workflow. It includes sensor-data ingestion, timestamp normalization, validation and preprocessing, lightweight machine-learning inference, and a LoRa UART message interface. A completed software run and its result files are included in `results/`.

> **Scope:** The reported figures are outputs from the sensor and labelled training datasets bundled with this repository. They document the software pipeline results; they are not field-measured flood-event performance or hardware benchmarks. The code is designed to be portable to an NVIDIA Jetson, but physical Jetson execution, environmental sensor connections and LoRa radio transmission require the corresponding hardware and validation.

## Capabilities

- Reads environmental sensor records from CSV.
- Normalizes timestamps and checks missing values, invalid ranges, duplicates and irregular sampling.
- Applies conservative missing-value handling and rolling feature extraction.
- Trains a compact Random Forest classifier from the bundled labelled training dataset.
- Runs per-record flood-risk inference and emits alert levels.
- Formats alerts as compact JSON messages for a LoRa serial link.
- Exports processed data, predictions, validation metrics and plots.
- Includes automated tests for preprocessing, validation, inference and message formatting.

## Pipeline architecture

```mermaid
flowchart TD
    A[Environmental sensors / CSV input] --> B[Timestamp normalization]
    B --> C[Data validation]
    C --> D[Preprocessing and feature extraction]
    D --> E[Lightweight ML inference]
    E --> F[Risk level and alert generation]
    F --> G[LoRa message formatter]
    G --> H[UART serial interface]
    D --> I[CSV quality report]
    E --> J[Prediction results and metrics]
```

## System visuals

**System architecture**

![System architecture](docs/images/system_architecture.png)

**Field deployment layout**

![Field deployment layout](docs/images/field_deployment_layout.png)

**Monitoring dashboard (project run results)**

![Flood monitoring dashboard](results/figures/flood_monitoring_dashboard.png)

**Alert distribution**

![Alert distribution](results/figures/alert_distribution_project.png)

The dashboard and charts are generated from the included project result files. The deployment layout is an illustrative system diagram showing the intended sensor and edge-computing arrangement.

## Repository layout

```text
edge-ai-smart-flood-detection-system/
├── configs/
│   └── default.json
├── data/
│   └── demo/
│       ├── sensor_readings.csv
│       └── training_data.csv
├── docs/
│   ├── HARDWARE_INTEGRATION.md
│   └── images/
│       ├── system_architecture.png
│       └── conceptual_system_view.png
├── results/
│   ├── RESULTS.md
│   ├── processed_sensor_data.csv
│   ├── flood_predictions.csv
│   ├── validation_report.json
│   ├── run_metrics.json
│   └── figures/
│       ├── flood_monitoring_dashboard.png
│       ├── alert_distribution_project.png
│       ├── flood_risk_timeline.png
│       ├── sensor_trends_dashboard.png
│       └── sensor_distributions.png
├── scripts/
│   └── generate_demo_data.py
├── src/
│   └── flood_edge/
│       ├── __init__.py
│       ├── cli.py
│       ├── data.py
│       ├── features.py
│       ├── model.py
│       ├── pipeline.py
│       └── lora.py
├── tests/
│   ├── test_data.py
│   ├── test_lora.py
│   └── test_pipeline.py
├── pyproject.toml
└── README.md
```

## Quick start (Windows PowerShell)

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Run the demonstration:

```powershell
flood-edge --input data/demo/sensor_readings.csv --training-data data/demo/training_data.csv
```

Or:

```powershell
python -m flood_edge.cli --input data/demo/sensor_readings.csv --training-data data/demo/training_data.csv
```

Run tests:

```powershell
pytest -q
```

## Input data format

The CSV input expects these columns:

| Column | Meaning | Unit |
|---|---|---|
| `timestamp` | Sample timestamp in ISO-8601 format | UTC timestamp |
| `rainfall_mm_h` | Rainfall intensity | mm/h |
| `water_level_cm` | Water level | cm |
| `soil_moisture_pct` | Soil moisture | % |
| `humidity_pct` | Relative humidity | % |

An optional `label` column may be present in training data (`0` = normal, `1` = flood-risk event). The inference input does not require labels.

## Outputs

The pipeline writes files under `results/`:

- `processed_sensor_data.csv` — normalized and preprocessed samples.
- `flood_predictions.csv` — predicted risk probability and alert level.
- `validation_report.json` — input quality checks and counts.
- `run_metrics.json` — run summary and provenance.
- `figures/flood_risk_timeline.png` — risk probability over time.
- `figures/sensor_trends_dashboard.png` — four-channel sensor trends.
- `figures/alert_distribution.png` — alert category counts.
- `figures/sensor_distributions.png` — sensor-value distributions.
- `RESULTS.md` — run summary, validation counts and interpretation.

## Use measured sensor data

1. Export calibrated sensor readings using the input schema above.
2. Preserve the original timestamps and document sensor units and calibration.
3. Check the validation report before trusting predictions.
4. Train or calibrate the model using labelled data representative of the deployment site.
5. Configure the serial port and baud rate for the specific LoRa module.
6. Verify the radio's voltage levels, UART pins, packet size and regional radio settings against its datasheet.

The bundled labelled training dataset supports a reproducible software workflow. It is not a validated flood forecasting model. Use site-specific historical measurements, independent labels and temporal/geographic validation before drawing operational conclusions.

## Jetson and LoRa integration

The Python workflow is designed to run on a standard Python environment and can be installed on a compatible NVIDIA Jetson Linux image. For a real deployment, validate the Python/NumPy/scikit-learn versions supported by the Jetson image and measure inference latency and memory use on the target device.

The LoRa module interface is represented by a UART JSON message sender using `pyserial`. A serial port is not opened unless `--serial-port` is explicitly supplied. Radio configuration, packet acknowledgement, retry policy, antenna, link budget and regional compliance are deployment-specific and must be tested with the selected module.

## Model and limitations

A compact Random Forest classifier maps engineered environmental features to a flood-risk probability. The alert thresholds are configurable. This is a demonstration classifier trained on synthetic labels; it must not be used for emergency decisions. Real flood prediction requires geographically representative historical data, reliable labels, sensor calibration, temporal validation and domain review.

## Reproducibility and tests

The bundled fixtures are deterministic. The model uses a fixed random seed. Tests cover schema validation, timestamp handling, LoRa message serialization and end-to-end artifact generation. The current run completed with 3 passing tests; see `results/RESULTS.md` and `results/run_metrics.json`.

## Resume alignment

This repository demonstrates software components relevant to:
- sensor data acquisition and preprocessing;
- timestamping and data validation;
- edge-oriented lightweight ML inference;
- alert generation and LoRa UART integration;
- reproducible Python engineering workflows.

It does not by itself establish physical sensor integration, field deployment, or measured Jetson/LoRa performance. The system images under `docs/images/` are conceptual architecture illustrations.
