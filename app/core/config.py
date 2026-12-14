from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "AI Receptionist Brain"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    GROQ_API_KEY: str
    GROQ_MODEL: str
    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
