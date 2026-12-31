
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Centralized GenCyberAI application settings."""

    APP_NAME: str = "GenCyberAI"
    APP_VERSION: str = "0.1.0"
    APP_ENV: str = "development"

    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000

    DATABASE_URL: str = (
        f"sqlite:///{PROJECT_ROOT / 'data' / 'gencyberai.db'}"
    )

    OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"
    OLLAMA_MODEL: str = "qwen2.5:7b-instruct"

    DOCKER_NETWORK_PREFIX: str = "gencyberai"
    LAB_MEMORY_LIMIT: str = "512m"

    REPORTS_DIR: Path = PROJECT_ROOT / "reports"
    LABS_DIR: Path = PROJECT_ROOT / "labs"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
