"""Application configuration."""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Kick Streaming
    KICK_CHANNEL: str = "classicnative"
    KICK_CLIENT_ID: str = ""
    KICK_CLIENT_SECRET: str = ""
    
    # Site
    SITE_DOMAIN: str = "classicnative.com"
    SITE_URL: str = "https://classicnative.com"
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173", "https://classicnative.com"]
    
    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./classicnative.db"
    
    # Security
    SECRET_KEY: str = ""
    SESSION_LIFETIME_HOURS: int = 72
    CSRF_SECRET: str = ""
    
    # Media
    MEDIA_PATH: str = "./media"
    MAX_UPLOAD_SIZE_MB: int = 10
    
    # Analytics
    ANALYTICS_RETENTION_DAYS: int = 90
    
    # Development
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Parse ALLOWED_ORIGINS if it's a string
        if isinstance(self.ALLOWED_ORIGINS, str):
            self.ALLOWED_ORIGINS = [
                origin.strip() 
                for origin in self.ALLOWED_ORIGINS.split(",")
            ]


settings = Settings()
