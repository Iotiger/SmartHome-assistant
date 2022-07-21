from __future__ import annotations

from typing import Dict, Any, Optional

from app.devices.base import DeviceAdapter, device_registry


class DemoLightAdapter:
    def __init__(self, device_id: str = "light.demo") -> None:
        self._device_id = device_id
        self._is_on = False
        self._brightness = 50

    def get_id(self) -> str:
        return self._device_id

    async def get_state(self) -> Dict[str, Any]:
        return {"id": self._device_id, "type": "light", "on": self._is_on, "brightness": self._brightness}

    async def execute(self, command: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        params = params or {}
        if command == "turn_on":
            self._is_on = True
        elif command == "turn_off":
            self._is_on = False
        elif command == "set_brightness":
            value = int(params.get("value", 50))
            self._brightness = max(0, min(100, value))
        else:
            return {"ok": False, "error": "unknown_command"}
        return {"ok": True, "state": await self.get_state()}


demo_light = DemoLightAdapter()
device_registry.register(demo_light)



# tweak 16 at 2025-09-25 10:24:31
