"""
Domain models and interfaces for autodoc-ai.
Defines abstract base classes for LLM and documentation generation.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict

class LLMClient(ABC):
    """Abstract base class for LLM clients."""
    @abstractmethod
    def add_comments(self, source_code: str) -> str:
        pass

    @abstractmethod
    def generate_documentation(self, source_code: str) -> Dict[str, Any]:
        pass

class DocumentationPublisher(ABC):
    """Abstract base class for documentation publishers."""
    @abstractmethod
    def publish(self, markdown: str, metadata: Dict[str, Any]) -> None:
        pass
