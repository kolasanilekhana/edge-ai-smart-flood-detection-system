import json
import pandas as pd
from flood_edge.lora import make_alert_message

def test_alert_message_is_compact_json():
    msg = make_alert_message(pd.Timestamp("2026-01-01T00:00:00Z"), 0.82, "HIGH_RISK")
    decoded = json.loads(msg.decode("utf-8"))
    assert decoded["risk"] == 0.82
    assert decoded["alert"] == "HIGH_RISK"
