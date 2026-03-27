## GitHub API Test Framework

A concise, maintainable Python-based test automation framework for exercising the GitHub REST API (focused on Gists in this repository). The project uses Pytest, a small API client layer, and structured logging to make tests reliable, observable, and easy to extend.

## Table of contents

- About
- Key features
- Tech stack
- Project layout
- Prerequisites
- Quickstart
- Configuration
- Running tests and reports
- Troubleshooting and tips
- UML class diagram
- Contributing

## About

This repository contains a minimal, production-minded pattern for API testing. It separates concerns into:

- api clients (HTTP request logic and domain endpoints)
- test suites (pytest-based assertions and flows)
- shared utilities (logging, configuration)

The intent is to keep test code readable and resilient while providing a starting point for extending to more endpoints or services.

## Key features

- Clear API client abstraction (in `api_clients/`).
- Pytest fixtures for isolated setup/teardown (`conftest.py`).
- Structured logging via a local `logger` utility.
- HTML reporting support via `pytest-html`.

## Tech stack

- Python 3.10+ (project expects a modern Python runtime)
- pytest (+ pytest-html for optional reports)
- requests for HTTP interactions
- loguru for structured logging
- python-dotenv for environment configuration

## Project layout

Top-level files and directories (relevant):

```
api_clients/          # base_client.py, gist_client.py
tests/                # test_gists.py (test scenarios)
utils/                # logger.py
config.py             # env keys and constants
conftest.py           # fixtures (session/test scopes)
requirements.txt
pytest.ini
```

## Prerequisites

- Python 3.10 or newer installed
- A GitHub Personal Access Token (PAT) with the appropriate Gist permissions if you run tests that create/delete gists

## Quickstart

1. Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Add a `.env` file at the project root (see Configuration below).

3. Run the test suite:

```bash
pytest -s -v
```

4. Generate an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

## Configuration

Create a `.env` file in the repository root. Do not commit secrets to source control.

Example `.env` (do not store real tokens in git):

```
# .env
GITHUB_TOKEN=your_personal_access_token_here
API_BASE_URL=https://api.github.com
```

The project reads configuration from `config.py` and `python-dotenv` during test runtime.

## Running tests and common commands

- Run all tests: `pytest -v`
- Run tests with output captured to console (useful for debugging): `pytest -s`
- Run tests matching a marker (if markers are defined, e.g., `smoke`): `pytest -m smoke -v`
- Generate an HTML report: `pytest --html=report.html --self-contained-html`

If a test requires network access and you want to avoid side effects, run it against a mock/stubbed endpoint or use recorded responses.

## Troubleshooting and tips

- If tests fail due to authentication, confirm your `GITHUB_TOKEN` and token scopes.
- Use `-k` to run a subset of tests by name: `pytest -k gist -q`.
- For verbose HTTP logs, ensure `loguru` is configured to show request/response details in `utils/logger.py`.

## UML class diagram (Mermaid)

The diagram below shows the principal relationships between the API client layer, utilities, and tests. Paste the Mermaid block into a renderer that supports Mermaid (GitHub, Mermaid Live Editor, VS Code extensions) to view a graphical diagram.

```mermaid
classDiagram
	class BaseClient {
		- session: requests.Session
		- base_url: str
		+ request(method, path, **kwargs)
	}

	class GistClient {
		+ create_gist(payload)
		+ get_gist(gist_id)
		+ delete_gist(gist_id)
	}

	class Logger {
		+ configure(level)
	}

	class Config {
		+ load_env()
	}

	class Tests {
		+ test_gists()
	}

	BaseClient <|-- GistClient
	Logger --> BaseClient
	Config --> BaseClient
	Tests --> GistClient
```

Notes on the diagram:
- `BaseClient` encapsulates HTTP session management, retry/backoff (if implemented), and standardized request/response tracing.
- `GistClient` implements domain endpoints by calling `BaseClient.request(...)`.
- `Logger` is a shared utility used by clients and tests for consistent observability.

## Contributing and next steps

- If you extend this repository, add unit tests for new client methods and update `pytest.ini` and documentation when adding markers.
- Consider adding CI (GitHub Actions) to run tests on each PR and to publish `report.html` as an artifact.
- Possible improvements: expand client coverage (more GitHub endpoints), add contract tests against OpenAPI, and introduce recorded response fixtures (VCR) for deterministic CI runs.

---

If you'd like, I can also:

- produce a PlantUML or PNG export of the UML diagram
- add a small CONTRIBUTING.md and a GitHub Actions workflow to run the tests on PRs

