# Production-Ready Python CLI: autodoc-ai

## Overview

autodoc-ai is a scalable, production-grade Python CLI tool that reads source code, uses an LLM to add professional comments, generates structured technical documentation, and publishes it to Confluence. It is designed with clean architecture principles for maintainability, extensibility, and security.

## Architecture

- **Application Layer**: CLI entry point and orchestration logic
- **Service Layer**: Business logic for AI processing, documentation generation, and publishing
- **Infrastructure Layer**: Integrations (OpenAI API, Confluence REST API)
- **Domain Layer**: Data models and interfaces (no external dependencies)
- **Config Layer**: Environment configuration and validation
- **Utils**: Shared utilities

## Folder Structure

```
src/autodoc_ai/
	config/
	domain/
	services/
	infrastructure/
	application/
	utils/
```

## Security & Configuration

- Uses `python-dotenv` for environment variables
- All credentials/secrets loaded from `.env` (never hardcoded)
- Explicit errors for missing configuration

## Coding Standards

- Type hints everywhere
- PEP8 compliance
- Docstrings for public methods
- Dependency injection
- No global state
- Testable, modular, extensible

## Documentation Output

- Markdown (Confluence-compatible)
- Includes: Title, Overview, Business Context, Technical Breakdown, Function Definitions, Example Usage, Dependencies, Edge Cases, Limitations

## Extensibility

- Designed for future support of multiple LLMs, languages, git hooks, JIRA, versioning, logging, async, and retries

## Usage

1. Configure your `.env` file with required credentials
2. Run the CLI to generate and publish documentation

---

> For implementation, start by creating abstractions in the `domain` layer, then build out services, infrastructure, and the CLI entry point. Follow clean architecture and separation of concerns throughout.
