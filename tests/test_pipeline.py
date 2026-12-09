from pathlib import Path
from flood_edge.pipeline import run_pipeline

ROOT = Path(__file__).resolve().parents[1]

def test_end_to_end_pipeline(tmp_path):
    metrics = run_pipeline(
        str(ROOT / "data/demo/sensor_readings.csv"),
        str(ROOT / "data/demo/training_data.csv"),
        str(tmp_path)
    )
    assert metrics["records_processed"] > 0
    assert (tmp_path / "flood_predictions.csv").exists()
    assert (tmp_path / "validation_report.json").exists()
    assert (tmp_path / "figures/flood_risk_timeline.png").exists()
