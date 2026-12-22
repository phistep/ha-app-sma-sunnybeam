# /// script
# dependencies = [
#     "paho-mqtt>=2.0.0",
#     "sma-sunnybeam>=1.0.0",
# ]
#
# [tool.uv.sources]
# sma-sunnybeam = { git = "https://github.com/phistep/sma-sunnybeam.git" }
# ///

import json
import logging
import os
import time

import paho.mqtt.client as mqtt
from sma_sunnybeam import SMASunnyBeam

logging.basicConfig(level=os.getenv("SMA_LOG_LEVEL", "INFO").upper())
logger = logging.getLogger("sunnybeam")

INTERVAL = float(os.getenv("SMA_INTERVAL", "60.0"))
PREFIX = "sma/sunnybeam"
DISCOVERY = "homeassistant"

DEVICE = {
    "identifiers": ["sma_sunnybeam"],
    "name": "SMA Sunny Beam",
    "manufacturer": "SMA Technologie AG",
    "model": "Sunny Beam",
}

SENSORS = {
    "power_ac": {
        "name": "Power",
        "unit": "W",
        "device_class": "power",
        "state_class": "measurement",
    },
    "energy_today": {
        "name": "Energy Today",
        "unit": "kWh",
        "device_class": "energy",
        "state_class": "total_increasing",
    },
    "energy_total": {
        "name": "Total Energy",
        "unit": "kWh",
        "device_class": "energy",
        "state_class": "total_increasing",
    },
}


def publish_discovery(client):
    for key, sensor in SENSORS.items():
        config = {
            "name": sensor["name"],
            "unique_id": f"sma_sunnybeam_{key}",
            "state_topic": f"{PREFIX}/{key}",
            "availability_topic": f"{PREFIX}/availability",
            "unit_of_measurement": sensor["unit"],
            "device_class": sensor["device_class"],
            "state_class": sensor["state_class"],
            "device": DEVICE,
        }

        topic = f"{DISCOVERY}/sensor/sma_sunnybeam/{key}/config"

        client.publish(
            topic,
            json.dumps(config),
            retain=True,
        )


def main():
    host = os.environ["MQTT_HOST"]
    port = int(os.environ.get("MQTT_PORT", 1883))
    username = os.environ.get("MQTT_USERNAME")
    password = os.environ.get("MQTT_PASSWORD")

    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="sma-sunnybeam",
    )

    if username:
        client.username_pw_set(username, password)

    client.will_set(
        f"{PREFIX}/availability",
        "offline",
        retain=True,
    )

    client.connect(host, port, 60)
    client.loop_start()

    publish_discovery(client)

    client.publish(
        f"{PREFIX}/availability",
        "online",
        retain=True,
    )

    sma_sunnybeam = SMASunnyBeam()

    while True:
        try:
            data = sma_sunnybeam.read()

            for key, value in data.items():
                client.publish(
                    f"{PREFIX}/{key}",
                    str(value),
                    retain=True,
                )

            logger.info("Measurements published: %s", data)

        except Exception:
            logger.exception("Sunny Beam read failed")

        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
