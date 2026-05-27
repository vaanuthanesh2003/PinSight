from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.analytics import router as analytics_router
from app.api.auth import router as auth_router
from app.api.boards import router as boards_router
from app.api.events import router as events_router
from app.api.health import router as health_router
from app.api.pin_saves import router as pin_saves_router
from app.api.pins import router as pins_router
from app.api.recommendations import router as recommendations_router
from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="PinSight API - A Pinterest-inspired backend, analytics, and recommendation platform.",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


upload_path = Path(settings.upload_dir)
upload_path.mkdir(parents=True, exist_ok=True)

app.mount(
    "/uploads",
    StaticFiles(directory=settings.upload_dir),
    name="uploads",
)


app.include_router(
    health_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    auth_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    boards_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    pins_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    pin_saves_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    events_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    analytics_router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    recommendations_router,
    prefix=settings.api_v1_prefix,
)


@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Welcome to PinSight API",
        "docs": "/docs",
    }