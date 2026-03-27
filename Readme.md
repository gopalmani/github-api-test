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

## Future scope — Autonomous QA Agents

This repository is a good starting point for evolving into an agent-driven QA pipeline. Below is a practical, implementation-focused description of the agentic vision, the expected workflow, required components, success metrics, and a recommended phased roadmap.

### Vision

Enable an LLM-driven orchestration layer that can autonomously ingest product and API contracts, generate targeted test matrices, synthesize pytest-compatible code using the existing `api_clients` abstractions, execute tests in an isolated sandbox, perform automated debugging/self-correction cycles, and open a pull request for a minimal human review before merging.

### Agentic workflow (high level)

1. Context ingestion
	- Parse PR descriptions, product requirements (PRDs), technical requirements (TRDs), OpenAPI/Swagger specs, and any available examples.
2. Test strategy generation
	- From ingested artifacts, produce a prioritized test matrix that lists critical paths, edge-cases, and non-functional checks (rate limits, error handling).
3. Code synthesis
	- Generate pytest functions and helper fixtures that rely on `api_clients` for HTTP interactions, and follow repository conventions (naming, markers, fixtures scope).
4. Self-testing & auto-correction loop
	- Execute generated tests in a sandboxed environment. On failures, analyze traces, modify the generated test or helper code, and re-run until tests either pass or hit a failure policy.
5. Human-in-the-loop review
	- Create a draft pull request with the generated tests, a summary of the changes, evidence (test run logs and HTML report), and recommended reviewer actions.

### Implementation components

- Ingestor: connectors to repositories, OpenAPI specs, and product documentation parsers.
- Orchestrator: an LLM controller that decides what to generate and in what order (may use tools such as LangChain or a custom orchestrator).
- Test generator: translates test matrices into pytest code and fixtures using templates that follow repo patterns.
- Sandbox executor: ephemeral environment (container or short-lived VM) that runs tests with isolated credentials and resource limits.
- Oracle & analyzer: compares expected vs actual behavior, classifies failures (flaky, bug, environment), and proposes code fixes when failures are identified as framework/test issues.
- CI integrator: publishes results, stores artifacts (HTML reports), and opens PRs with the diffs and suggested commit message.
- Observability & audit: centralized logs, traces, and an immutable audit trail for all generated actions and secrets access.

### Security, data handling, and governance

- Secrets: use short-lived credentials and credential brokering. Never embed long-lived tokens inside generated commits.
- Scope-limited tokens: generated tests that require GitHub access should use tokens with minimum scopes and be provisioned only inside the sandbox executor.
- Auditing: every agent action (generate, run, modify, open PR) must be logged and associated with a human approver when required.
- Safety policy: define a kill-switch policy (e.g., do not auto-merge tests that create/destroy production resources).

### Success criteria and metrics

- Coverage velocity: time from PR creation to first validated test merge.
- PR quality: percent of agent-generated PRs that require only minor edits from reviewers.
- Stability: pass rate for generated tests in CI over time.
- Mean time to repair (MTTR) for generated-test failures attributed to framework issues.

### Roadmap (suggested phases)

- Phase 0 — Discovery & safety (weeks 0–2)
  - Define policies, minimum token scopes, and which endpoints are safe to exercise.
  - Create ingestion connectors for OpenAPI and PR metadata.
- Phase 1 — Test generation (weeks 2–6)
  - Implement a test generator that produces well-formed pytest files using `api_clients`.
  - Validate generated tests locally and in a sandbox with read-only telemetry.
- Phase 2 — Self-correction & sandboxing (weeks 6–12)
  - Add automated failure classification and simple repair strategies (fix timeouts, adjust retries).
  - Harden sandbox provisioning and secrets handling.
- Phase 3 — CI integration & human workflow (weeks 12+)
  - Automatically open draft PRs with generated tests and attach HTML reports.
  - Add reviewer tooling and dashboards to track agent performance and audit logs.

### Risks and mitigations

- False positives/negative tests: prefer read-only checks and recorded responses (VCR) for CI; flag destructive tests for manual approval.
- Token leakage: implement ephemeral tokens and ensure they never land in VCS; scrub logs before archiving.
- Overtrust in LLM outputs: enforce a human review gate for high-risk changes and maintain a rollback process.

### Practical next steps (what I can do for you)

- Add a detailed design doc (MD) describing the orchestrator interfaces and sandbox spec.
- Create a small prototype that generates one pytest file from an OpenAPI snippet and runs it in a disposable environment.
- Produce a PlantUML or PNG diagram of the agentic workflow for inclusion in the repo.

Below is a compact Mermaid flowchart showing the agentic flow. Paste the block into a Mermaid renderer to visualize it.

```mermaid
flowchart LR
	 PR[Repository / PR / OpenAPI spec] -->|ingest| Ingestor[Ingestor]
	 Ingestor --> Orchestrator[LLM Orchestrator]
	 Orchestrator --> Generator[Test Generator]
	 Generator --> Sandbox[Sandbox Executor]
	 Sandbox --> Analyzer[Oracle & Analyzer]
	 Analyzer -->|passes| Reporter[CI Reporter]
	 Analyzer -->|fails| Orchestrator
	 Reporter --> PR
	 Reporter --> Human[Human Reviewer]
	 Human -->|approve| PR
```

---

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

