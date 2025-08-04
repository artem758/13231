import os

class AppConfig:
    def __init__(self):
        self.API_KEY = os.getenv("LVREX_API_KEY", "default-key")
        self.MODEL_PATH = os.getenv("LVREX_MODEL_PATH", "./models/")
        self.DEBUG = os.getenv("LVREX_DEBUG", "false").lower() == "true"

    def dump(self):
        return {
            "api_key": self.API_KEY,
            "model_path": self.MODEL_PATH,
            "debug": self.DEBUG
        }

# Пример:
# cfg = AppConfig()
# print(cfg.dump())
