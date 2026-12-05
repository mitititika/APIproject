from dataclasses import dataclass
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


@dataclass(frozen=True)
class Settings:
    database_url: str = os.environ["DATABASE_URL"]
    cors_origins: str = os.environ["CORS_ORIGINS"]


def get_settings():
    return Settings()