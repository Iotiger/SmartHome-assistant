from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any, Dict, Optional

from app.devices.base import device_registry


router = APIRouter(prefix="/devices", tags=["devices"])


class CommandRequest(BaseModel):
    command: str
    params: Optional[Dict[str, Any]] = None


@router.get("")
async def list_devices() -> dict:
    return {"devices": device_registry.list_ids()}


@router.get("/{device_id}")
async def get_device_state(device_id: str) -> dict:
    adapter = device_registry.get(device_id)
    if not adapter:
        raise HTTPException(status_code=404, detail="Device not found")
    return await adapter.get_state()


@router.post("/{device_id}/execute")
async def execute_command(device_id: str, payload: CommandRequest) -> dict:
    adapter = device_registry.get(device_id)
    if not adapter:
        raise HTTPException(status_code=404, detail="Device not found")
    return await adapter.execute(payload.command, payload.params)



# tweak 8 at 2025-09-25 10:24:27

# tweak 25 at 2025-09-25 10:24:35

# tweak 8 at 2025-09-25 10:40:53

