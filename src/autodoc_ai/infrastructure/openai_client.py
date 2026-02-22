"""
OpenAI LLM client implementation for autodoc-ai.
Handles API calls to OpenAI, following clean architecture.
"""
from typing import Any, Dict
import openai
from ..domain.interfaces import LLMClient

class OpenAILLMClient(LLMClient):
    """LLM client for OpenAI API."""
    def __init__(self, api_key: str) -> None:
        self.api_key = api_key
        openai.api_key = api_key

    def add_comments(self, source_code: str) -> str:
        prompt = (
            "You are a senior Python engineer. Add professional, production-level comments to the following code. "
            "Do not change the code logic.\n\n" + source_code
        )
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are a Python commenting assistant."},
                      {"role": "user", "content": prompt}],
            max_tokens=2048,
            temperature=0.3
        )
        return response.choices[0].message.content.strip()

    def generate_documentation(self, source_code: str) -> Dict[str, Any]:
        prompt = (
            "Generate structured technical documentation in Markdown for the following Python code. "
            "Include: Title, Overview, Business Context, Technical Breakdown, Function Definitions, Example Usage, Dependencies, Edge Cases, Limitations. "
            "Format for Confluence.\n\n" + source_code
        )
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are a Python documentation assistant."},
                      {"role": "user", "content": prompt}],
            max_tokens=4096,
            temperature=0.3
        )
        markdown = response.choices[0].message.content.strip()
        return {"markdown": markdown, "metadata": {"title": "Generated Documentation"}}
