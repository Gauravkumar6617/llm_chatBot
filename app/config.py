from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # Use these to match your .env file keys
    GROQ_KEY: str  # Rename from ANTHROPIC_KEY if needed
    BASE_URL: str = "https://api.groq.com/openai/v1"
    MODEL_NAME: str = "llama-3.3-70b-versatile"
    MAX_TOKEN: int = 1000
    APP_NAME: str = "LLM ChatBot"

    # This allows Pydantic to ignore extra variables in your .env
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()

