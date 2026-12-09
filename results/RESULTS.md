# Results and Analysis

## Run summary

The end-to-end pipeline was executed using the sensor and labelled training CSV files bundled with this repository. The run completed successfully and generated processed records, risk predictions, validation reports, and figures.

| Metric | Result |
|---|---:|
| Input sensor records | 120 |
| Records after preprocessing | 120 |
| Invalid timestamps | 0 |
| Duplicate timestamps removed | 0 |
| Rainfall range violations | 1 |
| Missing rainfall values before filling | 1 |
| Missing humidity values before filling | 1 |
| Median sampling interval | 60 s |
| Mean predicted risk probability | 0.2114 |
| Maximum predicted risk probability | 1.0000 |

## Alert distribution

| Alert level | Records | Share |
|---|---:|---:|
| NORMAL | 95 | 79.17% |
| WARNING | 0 | 0.00% |
| HIGH_RISK | 25 | 20.83% |

The configured thresholds are 0.35 for the NORMAL/WARNING boundary and 0.65 for the WARNING/HIGH_RISK boundary.

## Figures

- `figures/flood_risk_timeline.png` — predicted risk probability over time and configured thresholds.
- `figures/sensor_trends_dashboard.png` — rainfall, water level, soil moisture and humidity trends.
- `figures/alert_distribution.png` — number of records in each alert category.
- `figures/sensor_distributions.png` — distributions of the four processed sensor channels.
- `figures/flood_monitoring_dashboard.png` — dashboard-style summary with sensor trends, risk probability and alert counts.
- `figures/alert_distribution_project.png` — project alert counts and percentages.

The dashboard and alert chart use the prediction and processed sensor records included in this folder.

## Interpretation

The preprocessing stage retained all 120 records. It detected 1 rainfall range violation and missing values in the rainfall and humidity channels; the configured preprocessing logic handled these values before feature extraction. The median sampling interval was 60 seconds.

The Random Forest inference stage assigned 95 records to NORMAL and 25 records to HIGH_RISK. No records were assigned WARNING in this run. These are outputs of the bundled-data software run, not a measured flood-event detection rate or a field-validated accuracy score. The inference input has no independent ground-truth labels, so accuracy, precision, recall and F1-score are not reported.

## Execution and hardware status

- Automated tests: **3 passed**.
- UART messages transmitted: **0** (no serial port was connected during this run).
- The architecture and deployment-view images are conceptual illustrations. Physical sensor wiring, NVIDIA Jetson execution, LoRa radio transmission, range, latency and power measurements require the corresponding hardware and on-site tests.
