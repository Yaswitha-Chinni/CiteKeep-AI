from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    cors_origins: str = "http://localhost:3000"
    database_url: str = ""
    supabase_url: str = ""
    supabase_service_role_key: str = ""
    groq_api_key: str = ""
    hindsight_api_key: str = ""
    hindsight_base_url: str = ""
    hindsight_directory_bank: str = "directory_rules"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
