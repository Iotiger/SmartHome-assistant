from __future__ import annotations

import asyncio
from typing import Callable, Optional
import paho.mqtt.client as mqtt

from app.config import settings


class MQTTClient:
    def __init__(self) -> None:
        self._client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self._connected = asyncio.Event()

        def on_connect(client, userdata, flags, reason_code, properties=None):
            if reason_code == 0:
                self._connected.set()

        self._client.on_connect = on_connect

    def connect(self) -> None:
        url = settings.mqtt_broker_url.replace("mqtt://", "")
        host, _, port = url.partition(":")
        self._client.connect(host, int(port or 1883))
        self._client.loop_start()

    async def wait_connected(self) -> None:
        await self._connected.wait()

    def publish(self, topic: str, payload: str, qos: int = 0, retain: bool = False) -> None:
        self._client.publish(topic, payload, qos=qos, retain=retain)


mqtt_client = MQTTClient()



# tweak 14 at 2025-09-25 10:24:30

