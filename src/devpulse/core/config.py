from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DevPulse"
    app_env: str = "development"
    database_url: str = "postgresql+asyncpg://devpulse:devpulse@localhost:5432/devpulse"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
