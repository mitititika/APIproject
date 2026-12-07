from contextlib import asynccontextmanager
from fastapi import FastAPI, Response, Request
from fastapi.middleware.cors import CORSMiddleware

from app_copy.api.routers.category import router
from app_copy.core.config import Settings

from time import perf_counter
from app_copy.core.logging import configure_logging
import logging


settings = Settings()
app = FastAPI()
configure_logging()

logger = logging.getLogger("app.middleware")
app.state.request_count = 0


@app.middleware("http")
async def log_request(request: Request, call_next) -> Response:
    started_at = perf_counter()
    
    try:
        response = await call_next(request)
    except Exception:
        duration_ms = (perf_counter() - started_at) * 1000
    
        logger.exception(
            "Request failed: %s %s completed_in=%.2fms",
            request.method,
            request.url.path,
            duration_ms,
        )
        raise
        
    duration_ms = (perf_counter() - started_at) * 1000

    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
        
    return response
    

@app.middleware("http")
async def count_requests(request: Request, call_next) -> Response:
    app.state.request_count += 1
    request_number = app.state.request_count

    response = await call_next(request)

    response.headers["X-Request-Number"] = str(request_number)

    return response

app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=False,
    allow_origins=settings.cors_origins.split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)