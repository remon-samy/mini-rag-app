from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Mini RAG Application" 
    APP_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
def get_settings():
    return Settings()