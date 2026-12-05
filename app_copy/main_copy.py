from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app_copy.db.session import engine
from app_copy.models.base import Base
from app_copy.api.routers.category import router
from app_copy.core.config import Settings

settings = Settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("СТАРТУЕМ!!!")
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=False,
    allow_origins=settings.cors_origins.split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)