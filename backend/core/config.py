from pathlib import Path
from typing import List

from pydantic import Field
from pydantic import field_validator
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parent.parent / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        enable_decoding=False,
    )

    API_PREFIX: str = Field(default="/api", validation_alias="API_KEY")
    DEBUG: bool = False

    DATABASE_URL: str

    ALLOWED_ORIGINS: List[str] = Field(default_factory=list)

    GOOGLE_API_KEY: str


    @field_validator("ALLOWED_ORIGINS", mode="before")
    @classmethod
    def parse_allowed_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

settings = Settings()