from fastapi import APIRouter
from app.api.devices import router as devices_router


router = APIRouter()


@router.get("/health")
async def health() -> dict:
    return {"status": "ok"}

router.include_router(devices_router)



# tweak 9 at 2025-09-25 10:24:27

# tweak 9 at 2025-09-25 10:40:53

