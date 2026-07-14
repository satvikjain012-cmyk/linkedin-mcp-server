"""Application Configuration"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings from environment variables"""

    # LinkedIn OAuth
    linkedin_client_id: str
    linkedin_client_secret: str
    linkedin_redirect_uri: str = "http://localhost:8000/auth/callback"

    # Anthropic LLM
    anthropic_api_key: str
    anthropic_model: str = "claude-3-opus-20240229"

    # Database
    database_url: str = "sqlite:///./linkedin_mcp.db"  # Default to SQLite for dev

    # Server
    server_host: str = "0.0.0.0"
    server_port: int = 8000
    debug: bool = True

    # JWT
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Content Generation
    max_competitors_per_analysis: int = 5
    post_analysis_depth: str = "detailed"  # detailed, medium, brief

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
