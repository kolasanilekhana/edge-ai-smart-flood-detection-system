import json

def make_alert_message(timestamp, risk_probability: float, alert_level: str) -> bytes:
    payload = {
        "ts": timestamp.isoformat() if hasattr(timestamp, "isoformat") else str(timestamp),
        "risk": round(float(risk_probability), 4),
        "alert": str(alert_level)
    }
    return json.dumps(payload, separators=(",", ":")).encode("utf-8")

def send_uart(messages, port: str, baudrate: int = 9600):
    try:
        import serial
    except ImportError as exc:
        raise RuntimeError("Install optional serial dependency: pip install -e '.[serial]'") from exc
    sent = 0
    with serial.Serial(port, baudrate=baudrate, timeout=1) as connection:
        for message in messages:
            connection.write(message + b"\\n")
            sent += 1
    return sent
