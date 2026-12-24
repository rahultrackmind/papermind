from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=REPO_ROOT / ".env", extra="ignore")

    #model server
    ollama_base_url: str = "http://localhost:11434"
    chat_model: str = "qwen3:8b"
    fast_model: str = "qwen3:1.7b"
    ollama_num_ctx: int = Field(default=8192, ge=512, le=131072)
    llm_timeout_s: float = Field(default=120, gt=0)
    llm_max_retries: int = Field(default=2, ge=0, le=5)
    reasoning:bool = False

    # infrastructure
    postgres_user: str = "papermind"
    postgres_password: SecretStr | None = None 
    postgres_db: str = "papermind"
    postgres_port: int = 5432
    qdrant_url: str = "http://localhost:6333"
    redis_url: str = "redis://localhost:6379/0"

    # observability
    langsmith_tracing:bool = False
    langsmith_api_key:SecretStr | None = None
    langsmith_agent_id:str = 'papermind-dev'
    langsmith_agent_environment: str = 'local'
    langsmith_endpoint: str | None = None

@lru_cache
def get_settings() -> Settings:
    return Settings()