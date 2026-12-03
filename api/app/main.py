"""ClassicNative FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .core.config import settings
from .routers import public, admin_auth

app = FastAPI(
    title="ClassicNative API",
    description="Personal website API for ClassicNative",
    version="1.0.0",
    docs_url="/api/docs" if settings.DEBUG else None,
    redoc_url="/api/redoc" if settings.DEBUG else None,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(public.router, prefix="/api/public", tags=["public"])
app.include_router(admin_auth.router, prefix="/api/admin/auth", tags=["admin-auth"])

# Media files
media_path = Path(settings.MEDIA_PATH)
if media_path.exists():
    app.mount("/media", StaticFiles(directory=str(media_path)), name="media")


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "environment": "development" if settings.DEBUG else "production"
    }
