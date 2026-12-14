
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="backend/.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "CloudOps AI"
    app_env: str = "development"
    debug: bool = True

    database_url: str

    ai_provider: str = "none"
    ai_api_key: str | None = None


settings = Settings()
