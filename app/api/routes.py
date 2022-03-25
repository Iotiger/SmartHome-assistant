from fastapi import APIRouter
from app.api.devices import router as devices_router


router = APIRouter()


@router.get("/health")
async def health() -> dict:
    return {"status": "ok"}

router.include_router(devices_router)


