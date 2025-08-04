import os
from pydantic import BaseSettings

class AppConfig(BaseSettings):
    DEBUG: bool = False
    API_KEY: str = ""
    MODEL_PATH: str = "models/model.bin"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

_config = AppConfig()

def get_config() -> AppConfig:
    return _config
