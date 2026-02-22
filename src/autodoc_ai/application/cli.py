"""
CLI entry point for autodoc-ai.
Handles argument parsing and application orchestration.
"""
import argparse
from ..config.config import Config, ConfigError
from ..infrastructure.openai_client import OpenAILLMClient
from ..infrastructure.confluence_publisher import ConfluencePublisher
from ..services.documentation_service import DocumentationService

def main() -> None:
    parser = argparse.ArgumentParser(description="autodoc-ai: Generate and publish documentation with AI.")
    parser.add_argument("source", help="Path to the source code file")
    args = parser.parse_args()

    try:
        config = Config()
    except ConfigError as e:
        print(f"Configuration error: {e}")
        return

    with open(args.source, "r", encoding="utf-8") as f:
        source_code = f.read()

    # Use MockLLMClient for local testing
    from ..infrastructure.mock_llm_client import MockLLMClient
    llm_client = MockLLMClient()
    publisher = ConfluencePublisher(
        base_url=config.get("CONFLUENCE_BASE_URL"),
        username=config.get("CONFLUENCE_USERNAME"),
        api_token=config.get("CONFLUENCE_API_TOKEN"),
        space_key=config.get("CONFLUENCE_SPACE_KEY")
    )
    service = DocumentationService(llm_client, publisher)

    doc_data = service.process_source(source_code)
    markdown = doc_data.get("markdown", "")
    metadata = doc_data.get("metadata", {})
    # Always set the correct space key
    metadata["space_key"] = config.get("CONFLUENCE_SPACE_KEY")
    service.publish_documentation(markdown, metadata)

if __name__ == "__main__":
    main()
