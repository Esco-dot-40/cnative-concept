"""ClassicNative FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import os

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

# Serve React app (in production)
web_dist = Path(__file__).parent.parent.parent / "web" / "dist"
if web_dist.exists():
    app.mount("/assets", StaticFiles(directory=str(web_dist / "assets")), name="assets")
    
    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        """Serve React SPA for all non-API routes."""
        # If path starts with api/, media/, or is a static asset, let it through
        if full_path.startswith(("api/", "media/", "assets/")):
            return {"error": "Not found"}, 404
            
        # Serve index.html for all other routes (SPA routing)
        index_file = web_dist / "index.html"
        if index_file.exists():
            return FileResponse(index_file)
        return {"error": "Frontend not built"}, 404


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "environment": "development" if settings.DEBUG else "production"
    }
