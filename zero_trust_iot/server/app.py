# server/app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json, os

app = FastAPI(title="Zero-Trust IoT (simple prototype)")

# path to devices/devices.json relative to this file
DEVICES_FILE = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "devices", "devices.json"))

# Load registered devices (list of dicts)
try:
    with open(DEVICES_FILE, "r") as f:
        registered_devices = json.load(f)
except FileNotFoundError:
    registered_devices = []
    # If file missing, server will still start but will return "Device not registered" for any device

class DeviceRequest(BaseModel):
    device_id: str
    message_rate: float
    request_type: str = "access_check"   # optional, default provided

@app.get("/")
def root():
    return {"message": "Zero Trust IoT API is running!"}

@app.post("/check")
def check_device(data: DeviceRequest):
    device_id = data.device_id
    message_rate = data.message_rate

    # verify registration
    device = next((d for d in registered_devices if d.get("device_id") == device_id), None)
    if device is None:
        raise HTTPException(status_code=404, detail="Device not registered")

    # Very simple anomaly rule: if message_rate > 5 treat as anomalous (demo only)
    if message_rate > 5:
        return {
            "device_id": device_id,
            "access": "denied",
            "reason": "Anomalous behavior detected",
            "message_rate": message_rate
        }

    # otherwise grant
    return {
        "device_id": device_id,
        "access": "granted",
        "message_rate": message_rate
    }
