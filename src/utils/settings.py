from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from typing import List


class Settings(BaseSettings):
    # Meta
    env: str = "development"
    debug: bool = True
    port: int = 8000

    # OpenAI / LLM
    openai_api_key: str
    openai_model: str = "gpt-4.1"

    # Tavily Search
    tavily_api_key: str

    # Vector DB
    vector_db_type: str = "chroma"  # chroma | pinecone | weaviate | qdrant
    vector_db_url: str = "http://localhost:8001"
    vector_db_api_key: str | None = None

    # Redis / Broker
    redis_url: str = "redis://localhost:6379/0"

    # LangSmith (optional)
    langsmith_api_key: str | None = None
    langsmith_project: str = "ai-paralegal"

    # Security
    secret_key: str = "super-secret-key"
    allowed_hosts: List[str] = ["localhost", "127.0.0.1"]

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    """Cached settings loader."""
    return Settings()


# Quick manual test
if __name__ == "__main__":
    settings = get_settings()
    print("Environment:", settings.env)
    print("Debug mode:", settings.debug)
    print("OpenAI model:", settings.openai_model)
    print("Vector DB:", settings.vector_db_type)
