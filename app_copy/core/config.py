import os
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


class Settings:
    database_url: str = os.environ["DATABASE_URL_CATEGORIES"]
    cors_origins: str = os.environ["CORS_ORIGINS"]


@lru_cache
def get_settings():
    return Settings()
