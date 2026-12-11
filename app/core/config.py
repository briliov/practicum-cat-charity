"""Application configuration module."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""

    app_title: str = 'Благотворительный фонд'
    app_description: str = 'Сервис для поддержки'
    database_url: str = 'sqlite+aiosqlite:///./fastapi.db'

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


# Global settings instance used across the application
settings = Settings()
