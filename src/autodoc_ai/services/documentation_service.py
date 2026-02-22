"""
AI and documentation generation services for autodoc-ai.
Implements business logic using injected domain interfaces.
"""
from typing import Any, Dict
from ..domain.interfaces import LLMClient, DocumentationPublisher

class DocumentationService:
    """Service for generating and publishing documentation using LLM and publisher."""
    def __init__(self, llm_client: LLMClient, publisher: DocumentationPublisher) -> None:
        self.llm_client = llm_client
        self.publisher = publisher

    def process_source(self, source_code: str) -> Dict[str, Any]:
        commented_code = self.llm_client.add_comments(source_code)
        doc_data = self.llm_client.generate_documentation(commented_code)
        return doc_data

    def publish_documentation(self, markdown: str, metadata: Dict[str, Any]) -> None:
        self.publisher.publish(markdown, metadata)
