from __future__ import annotations

from typing import Protocol, Optional, Dict, Any


class DeviceAdapter(Protocol):
    def get_id(self) -> str: ...

    async def get_state(self) -> Dict[str, Any]: ...

    async def execute(self, command: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]: ...


class DeviceRegistry:
    def __init__(self) -> None:
        self._registry: Dict[str, DeviceAdapter] = {}

    def register(self, adapter: DeviceAdapter) -> None:
        self._registry[adapter.get_id()] = adapter

    def get(self, device_id: str) -> Optional[DeviceAdapter]:
        return self._registry.get(device_id)

    def list_ids(self) -> list[str]:
        return list(self._registry.keys())


device_registry = DeviceRegistry()



# tweak 12 at 2025-09-25 10:24:29

