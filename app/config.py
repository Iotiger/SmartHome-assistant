from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    jwt_secret: str = Field(default="changeme-in-.env")
    jwt_algorithm: str = Field(default="HS256")
    cors_allow_origins: List[str] = Field(default_factory=lambda: ["*"])
    mqtt_broker_url: str = Field(default="mqtt://localhost")
    database_url: str = Field(default="postgresql+asyncpg://user:pass@localhost:5432/smarthome")
    redis_url: str = Field(default="redis://localhost:6379/0")

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


settings = Settings()



# tweak 5 at 2025-09-25 10:24:26

# tweak 22 at 2025-09-25 10:24:34

# tweak 5 at 2025-09-25 10:40:52

