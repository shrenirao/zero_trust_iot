# devices/device_simulator.py
import requests
import time
import random

URL = "http://127.0.0.1:8000/check"

devices = [
    {"device_id": "sensor_1", "normal_rate": 3},
    {"device_id": "sensor_2", "normal_rate": 2.5},
]

for i in range(20):
    for dev in devices:
        # 80% normal, 20% abnormal spike
        if random.random() < 0.8:
            rate = dev["normal_rate"] + random.uniform(-0.5, 0.5)
        else:
            rate = random.uniform(10, 20)  # abnormal spike

        payload = {
            "device_id": dev["device_id"],
            "message_rate": round(rate, 3),
            "request_type": "access_check"
        }

        try:
            r = requests.post(URL, json=payload, timeout=5)
            print(r.status_code, r.text)
        except Exception as e:
            print("Error contacting server:", e)

    time.sleep(2)
