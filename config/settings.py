import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings



load_dotenv()

class Settings(BaseSettings):
    MONGO_DB_URI: str = os.getenv("MONGO_DB_URI")
    MONGO_DB_NAME: str = os.getenv("MONGO_DB_NAME")
    OLLAMA_URL: str = os.getenv("OLLAMA_URL")
    OLLAMA_MODELS: str = os.getenv("OLLAMA_TOKEN")
    # OLLAMA_USERNAME: str = os.getenv("OLLAMA_USERNAME")
    # OLLAMA_PASSWORD: str = os.getenv("OLLAMA_PASSWORD")
    # OLLAMA_HOST: str = os.getenv("OLLAMA_HOST")
    # OLLAMA_PORT: int = os.getenv("OLLAMA_PORT")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"