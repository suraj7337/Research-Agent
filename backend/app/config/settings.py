from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    GEMINI_API_KEY : Optional[str] = None
    GEMINI_MODEL : str ="gemini-2.5-flash"

    AZURE_OPENAI_API_ENDPOINT : Optional[str] = None
    AZURE_OPENAI_API_VERSION : str = "2025-01-01-preview"
    AZURE_API_KEY : Optional[str] = None
    AZURE_OPENAI_MODEL : str = "gpt-4.1"
    DATABASE_NAME : str = None
    TABLE_NAME : str = None

    LOG_LEVEL: str = "INFO"
    # print("BASE_dir : ", BASE_DIR)

    model_config = SettingsConfigDict(
        env_file = BASE_DIR / ".env",
        extra = "ignore"
    )

settings = Settings()