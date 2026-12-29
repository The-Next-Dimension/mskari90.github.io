from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "The Next Dimension Studios"
    environment: str = "development"
    debug: bool = False
    openai_api_key: str = ""
    openai_model: str = "gpt-6"
    nexus_api_key: str = ""
    nexus_db_path: str = "nexus_tasks.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
