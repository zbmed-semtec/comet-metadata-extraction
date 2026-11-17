"""
Configuration settings
"""
from pathlib import Path

from pydantic import AliasChoices, Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict
from typing import Annotated, Optional

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_SCHEMAS_PATH = str(BASE_DIR / "schemas")

class Settings(BaseSettings):
    """Application settings"""

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        case_sensitive=False,
        extra="ignore",
    )
      

    # Scehma settings
    comet_schemas_path: str = DEFAULT_SCHEMAS_PATH

    # Source settings
    # Comma separated list of sources to exclude, e.g. COMET_SOURCE_BLACKLIST="github,gitlab"
    comet_source_blacklist: Annotated[list[str], NoDecode] = Field(default_factory=list)

    @field_validator("comet_source_blacklist", mode="before")
    @classmethod
    def parse_source_blacklist(cls, value: object) -> list[str]:
        """Accept a comma separated string (or a list) and return a cleaned list of sources."""
        if value is None:
            return []
        if isinstance(value, str):
            value = value.split(",")
        return [str(item).strip() for item in value if str(item).strip()]
    
    # API settings
    api_title: str = "Metadata Extractor API"
    api_version: str = "1.0.0"
    api_description: str = "Extract metadata from code repositories (GitHub)"
    
    # CORS settings
    cors_origins: list[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = ["*"]
    cors_allow_headers: list[str] = ["*"]
    
    # LLM settings
    llm_enabled: bool = Field(
        default=False,
        validation_alias=AliasChoices("COMET_LLM_ENABLED", "LLM_EXTRACTION_ENABLED", "llm_enabled"),
    )
    llm_provider: str = Field(
        default="ollama",
        validation_alias=AliasChoices("COMET_LLM_PROVIDER", "LLM_EXTRACTION_PROVIDER", "llm_provider"),
    )
    llm_model: str = Field(
        default="qwen2.5:7b",
        validation_alias=AliasChoices("COMET_LLM_MODEL", "LLM_EXTRACTION_MODEL", "llm_model"),
    )
    llm_base_url: str = Field(
        default="http://localhost:11435",
        validation_alias=AliasChoices(
            "COMET_LLM_BASE_URL",
            "LLM_EXTRACTION_BASE_URL",
            "OLLAMA_HOST",
            "llm_base_url",
        ),
    )

    # decorator for the base url if the user passes raw host strings "127.0.0.1:11435"
    @field_validator("llm_base_url", mode="before")
    @classmethod
    def normalize_llm_base_url(cls, value: object) -> str:
        """Accept a conventional Ollama host value as an HTTP base URL."""
        if value is None or not str(value).strip():
            return "http://localhost:11434"

        base_url = str(value).strip().rstrip("/")
        if "://" not in base_url:
            base_url = f"http://{base_url}"
        return base_url
    
    # Logging
    log_level: str = "INFO"


settings = Settings()