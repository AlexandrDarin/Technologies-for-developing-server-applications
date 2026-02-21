from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import Optional

class Settings(BaseSettings):
    """Настройки приложения"""
    app_name: str = "Todo API (Практическая работа №2)"
    debug: bool = True
    environment: str = "development"
    version: str = "1.0.0"
    database_url: Optional[str] = None
    
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()