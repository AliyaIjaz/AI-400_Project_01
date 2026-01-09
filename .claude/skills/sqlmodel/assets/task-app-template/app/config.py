"""Application configuration."""

from pydantic_settings import BaseSettings
from typing import Dict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database settings
    database_url: str = "sqlite:///./database.db"
    db_echo: bool = False

    # API settings
    api_title: str = "Task Management API"
    api_version: str = "1.0.0"
    api_description: str = "A simple task management CRUD API built with FastAPI and SQLModel"

    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        case_sensitive = False

    @property
    def db_connect_args(self) -> Dict:
        """Get database connection arguments based on database type."""
        if self.database_url.startswith("sqlite"):
            return {"check_same_thread": False}
        return {}


# Create settings instance
settings = Settings()
