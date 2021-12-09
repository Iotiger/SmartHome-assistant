from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.routes import router as api_router


def create_app() -> FastAPI:
    app = FastAPI(title="Smart Home Assistant", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router)
    return app


app = create_app()



# tweak 6 at 2025-09-25 10:24:26

# tweak 23 at 2025-09-25 10:24:34

# tweak 6 at 2025-09-25 10:40:52

