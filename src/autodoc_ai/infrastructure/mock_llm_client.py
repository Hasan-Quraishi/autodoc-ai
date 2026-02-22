"""
Mock LLM client for testing autodoc-ai without OpenAI API.
"""
from typing import Any, Dict
from ..domain.interfaces import LLMClient

class MockLLMClient(LLMClient):
    """Mock LLM client that returns sample comments and documentation."""
    def add_comments(self, source_code: str) -> str:
        # Add simple comments to the code
        return f"""# This function checks if a year is a leap year\n{source_code}"""

    def generate_documentation(self, source_code: str) -> Dict[str, Any]:
        # Return sample documentation structure
        return {
            "markdown": "# Leap Year Function\n\n## Overview\nChecks if a given year is a leap year.\n\n## Function Definition\n```python\ndef is_leap_year(year: int) -> bool:\n    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)\n```\n\n## Example Usage\n```python\nfor y in [2000, 2001, 2004, 2100]:\n    print(f'{y}: {is_leap_year(y)}')\n```\n\n## Edge Cases\n- Years divisible by 100 but not 400 are not leap years.\n- Years divisible by 400 are leap years.\n\n## Limitations\n- Only works for integer year values.\n",
            "metadata": {"title": "Leap Year Function", "context": "Sample"}
        }
