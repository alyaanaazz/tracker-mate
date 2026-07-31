import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN", "")
    DEFAULT_GITHUB_USERNAME: str = os.getenv("DEFAULT_GITHUB_USERNAME", "alyaanaazz")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./trackmate.db")

settings = Settings()
