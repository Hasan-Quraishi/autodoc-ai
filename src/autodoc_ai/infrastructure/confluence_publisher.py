"""
Confluence publisher implementation for autodoc-ai.
Handles publishing Markdown documentation to Confluence via REST API.
"""
from typing import Any, Dict
import requests
from ..domain.interfaces import DocumentationPublisher

class ConfluencePublisher(DocumentationPublisher):
    """Publishes documentation to Confluence via REST API."""
    def __init__(self, base_url: str, username: str, api_token: str, space_key: str) -> None:
        self.base_url = base_url
        self.username = username
        self.api_token = api_token
        self.space_key = space_key

    def publish(self, markdown: str, metadata: Dict[str, Any]) -> None:
        url = f"{self.base_url}/rest/api/content"
        headers = {
            "Content-Type": "application/json"
        }
        auth = (self.username, self.api_token)
        data = {
            "type": "page",
            "title": metadata.get("title", "autodoc-ai Documentation"),
            "space": {"key": metadata.get("space_key", self.space_key)},
            "body": {
                "storage": {
                    "value": markdown,
                    "representation": "storage"
                }
            }
        }
        response = requests.post(url, json=data, headers=headers, auth=auth)
        if not response.ok:
            print("Confluence API Debug Info:")
            print(f"URL: {url}")
            print(f"Status Code: {response.status_code}")
            print(f"Response Text: {response.text}")
            print(f"Request Data: {data}")
            raise Exception(f"Confluence publish failed: {response.status_code} {response.text}")
        try:
            print(f"Documentation published to Confluence: {response.json().get('id')}")
        except Exception:
            print("Documentation published, but could not parse response JSON.")
