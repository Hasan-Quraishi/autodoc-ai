"""
Configuration loader and validator for autodoc-ai.
Loads environment variables and validates required settings.
"""
from typing import Dict
import os
from dotenv import load_dotenv

class ConfigError(Exception):
    """Raised when required configuration is missing or invalid."""
    pass

class Config:
    """Loads and validates environment configuration for autodoc-ai."""
    REQUIRED_VARS = [
        "OPENAI_API_KEY",
        "CONFLUENCE_BASE_URL",
        "CONFLUENCE_API_TOKEN",
        "CONFLUENCE_USERNAME",
        "CONFLUENCE_SPACE_KEY"
    ]

    def __init__(self) -> None:
        load_dotenv()
        self.config = self._load_and_validate()

    def _load_and_validate(self) -> Dict[str, str]:
        config = {}
        for var in self.REQUIRED_VARS:
            value = os.getenv(var)
            if not value:
                raise ConfigError(f"Missing required environment variable: {var}")
            config[var] = value
        return config

    def get(self, key: str) -> str:
        return self.config[key]
