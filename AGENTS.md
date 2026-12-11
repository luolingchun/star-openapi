# AGENTS.md

Collaboration conventions and development guidance for this project (star-openapi), intended for AI coding assistants and contributors. Before making changes, read `README.md`, `CONTRIBUTING.md`, and `pyproject.toml`.

## Overview

star-openapi is a lightweight async web API framework based on **Starlette**, similar in spirit to FastAPI. It uses **Pydantic v2** for request data validation and automatically generates interactive documentation conforming to the **OpenAPI 3.1.0** specification. The current version lives in `star_openapi/__version__.py` (currently `0.9.9`); the version is read dynamically by hatchling, so do not hardcode a version in `pyproject.toml`.

Key features: declarative route decorators, Pydantic validation of parameters/bodies/responses, pluggable documentation UIs (Swagger / Redoc / RapiDoc / RapiPdf / Scalar / Elements, all optional dependencies), WebSocket support, and a CLI launcher.

## Tech Stack and Environment

- Python `>=3.11`; CI covers 3.11 / 3.12 / 3.13 / 3.14.
- Runtime dependencies: starlette, pydantic, jinja2, uvicorn[standard], click.
- Optional dependencies: httpx (TestClient), python-multipart (forms), itsdangerous (sessions), pyyaml (SchemaGenerator), UI plugins `star-openapi-*`.
- Package management with **uv**; dependencies are locked in `uv.lock`; build backend is hatchling.
- Quality tools: ruff (lint + format), ty (type checking), pytest (tests).
- Documentation uses zensical + mkdocstrings[python], with sources in `docs/`.

## Common Commands

Run from the repository root (prefer `uv run` for a consistent environment):

```bash
uv sync                                    # Install dependencies (default-groups = all)
uv run pytest tests                        # Run tests; on Windows ensure PYTHONPATH=.
uv run ruff check star_openapi tests examples
uv run ruff format --check star_openapi tests examples
uv run ty check star_openapi
uv run zensical serve                      # Preview docs locally
uv run star run -a asgi:app                # Start dev server via CLI (wraps uvicorn)
```

CI (`.github/workflows/tests.yml`) runs on push/PR to main when `star_openapi/**` or `tests/**` changes, executing pytest, ruff check, ruff format --check, and ty check in order. Make sure all four pass locally before submitting.

## Git Workflow

**Never commit directly to `main`.** Every commit must land on a topic branch; `main` is updated only via pull request.

Before each commit, follow this order:

1. **Sync the remote `main` first**: `git fetch origin`, then make sure your local `main` matches it (`git switch main && git pull --ff-only origin main`).
2. **Create a topic branch from `main`**: `git switch -c <topic-branch>` (or rebase an existing branch onto the fresh `main` with `git rebase origin/main`).
3. **Commit on the branch**, then push the branch and open a PR. Do not commit on `main`.

```bash
git fetch origin
git switch main && git pull --ff-only origin main
git switch -c my-topic-branch
# ... make changes ...
git add -A && git commit -m "..."   # branch only, never main
```

If you are already on a topic branch and `origin/main` has moved, sync and rebase before committing:
`git fetch origin && git rebase origin/main`.

## Repository Layout

```text
star_openapi/
  __init__.py       Public API exports (OpenAPI, APIRouter, models)
  openapi.py        OpenAPI(Starlette) main app: route decorators, register_api, spec generation
  router.py         APIRouter(Router) and APIRoute/APIWebSocketRoute, supports nested url_prefix
  endpoint.py       create_endpoint / create_websocket_endpoint, wrap user functions
  request.py        _validate_request and header/cookie/path/query/form/body validation
  utils.py          spec parsing: operation, parameters, responses, tags, parse_rule, etc.
  models/           Pydantic models for OpenAPI 3.1.0 objects, one object per file
  templates.py      OpenAPI documentation HTML template string
  plugins.py        UI plugin base class (entry_points group: star_openapi.plugins)
  types.py          Type aliases: ParametersTuple, ResponseDict
  config.py         Config(dict), from_object loads uppercase settings
  cli.py            `star` command entry point (StarGroup + run subcommand)
tests/              One test_*.py per feature, plus config.py helpers
examples/           Runnable examples per feature
docs/               zensical documentation sources (markdown)
site/               Built documentation output, do not edit by hand
.github/workflows/  CI: tests / docs / publish / stale
```

## Architecture and Key Concepts

- **Two core classes**: `OpenAPI` extends `starlette.applications.Starlette`, and `APIRouter` extends `starlette.routing.Router`. Their interfaces are largely symmetric (get/post/put/delete/patch/websocket); the Router additionally layers on `url_prefix` and shared tags/security/responses.
- **Registration flow**: route decorators register the real ASGI route while simultaneously writing OpenAPI metadata into `self.paths` and `self.components_schemas`; `register_api()` merges that metadata into the main app, then mounts the routes. The spec is generated lazily by `api_doc` and cached in `spec_json`.
- **Parameter injection**: `utils.parse_parameters()` identifies models via **fixed parameter names** in the function's type annotations: `header`, `cookie`, `path`, `query`, `form`, `body` (see `types.ParametersTuple`). Adding a new request source requires coordinated changes in `utils.parse_parameters`, `request._validate_request`, and `endpoint.create_endpoint`. If the function signature includes `request`, the Starlette Request is injected.
- **Validation**: `request._validate_request()` validates each source with Pydantic; a failure raises `ValidationError`, handled by `validation_error_callback`, which returns 422 by default (customizable via `validation_error_status/model/callback`). `doc_ui=False` parses parameters only, without generating documentation metadata.
- **Docstring convention**: `utils.get_operation()` extracts the summary (first line) and description (remaining lines joined with `<br/>`) from the function docstring; explicitly passed summary/description take precedence.
- **UI plugins**: the documentation page discovers `star-openapi-*` plugins via `importlib.metadata.entry_points(group="star_openapi.plugins")` and registers documentation routes; no UI is bundled in core.

## Code Style Conventions

- line-length = 120; enabled ruff rules: I (import sorting), E4/E7/E9, F, Q (quotes), UP045; use `X | None` in type annotations instead of `Optional`; follow flake8-quotes for strings.
- `star_openapi/__init__.py` and `star_openapi/models/__init__.py` have per-file F401 ignores for intentional re-exports.
- When adding an OpenAPI model: create one file per spec object under `models/`, inheriting from `pydantic.BaseModel`; use aliases to preserve the spec's camelCase names; call `model_rebuild()` at the end of `models/__init__.py` for models with forward references; export it from both `models/__init__.py` and the package `__init__.py`.
- Public API changes must be reflected in the corresponding `docs/` pages and `README.md` examples; record behavior changes in `CHANGELOG.md`.

## Testing Conventions

- Tests use pytest with httpx's TestClient; one `tests/test_*.py` per feature.
- New features require tests covering both the happy path and validation failures; for spec-related changes, validate with `openapi-spec-validator` (see `tests/test_openapi.py`).
- Running locally requires `PYTHONPATH=.` (CI sets it via env), otherwise importing `star_openapi` fails.

## Documentation Writing Conventions

Documentation is written in English and lives in `docs/`; `docs/index.md`, `docs/Contributing.md`, and
`docs/Changelog.md` include the root files via snippets, so edit the root file, not the copy. `docs/llms.txt` lists
the published pages for LLM discovery and is copied verbatim to the site root by Zensical — update it when pages are
added or renamed.

- **Examples must be runnable.** Include all imports, define referenced models/variables, use real file names with
  `uvicorn.run(app)` or a matching import string, and return a valid Starlette `Response` (e.g. `JSONResponse`) rather
  than a bare tuple. Avoid `...` as a stand-in for the whole function body.
- **API names must match the source.** Check the actual signature in `star_openapi/` before documenting a parameter —
  e.g. routers are registered with `register_api()` (there is no `include_router()`), and the operation-ID callback
  takes `url_prefix` (not `bp_name`). When `OpenAPI` and `APIRouter` call a callback differently, state the difference.
- **State plugin dependencies.** Configuration keys such as `SWAGGER_CONFIG` are read by the optional UI plugins, not
  by the core. Always say which plugin is required and point to [UI Templates](docs/Usage/UI_Templates.md).
- **Keep terminology consistent.** The class is `APIRouter`; do not use the outdated "APIBlueprint" in prose or
  docstrings. Use "OpenAPI specification" for the document and "OpenAPI UI" for the rendered docs pages.
- **Don't rely on screenshots alone.** Images are not readable by assistive tools or LLMs; whenever a screenshot shows
  a behavior, describe the behavior in words next to it.
- **Keep the conceptual pages in sync with code.** `docs/Core_Concepts.md` (building blocks, request/document
  lifecycles), `docs/Usage/Parameter_Contract.md` (reserved parameter names), and
  `docs/Usage/Configuration_Precedence.md` describe behavior that spans several modules. Verify merge rules and
  lifecycles against the source with a small runtime script before editing them — do not copy wording from the
  sibling `flask-openapi` project, whose merge rules differ (e.g. app-level `responses` do not apply to routes
  collected from an `APIRouter` here). Register any new page in `zensical.toml` nav and in `docs/llms.txt`.
- **Verify before committing.** Parse Python code blocks (e.g. `ast.parse`) and run `uv run zensical build`; CI does not
  build the docs, so this check is manual.

## Notes

- Do not hand-edit `site/` (build output) or `uv.lock` (generated by uv); after changing dependencies, run `uv lock` instead of editing the lock file.
- Do not modify `.git/`, `.venv/`, or generated directories such as `__pycache__/` and `.pytest_cache/`.
- Maintain compatibility with Starlette `>=0.50` (including >1 releases); be mindful of version differences when touching routing/response code (see related fixes in CHANGELOG).
- Follow `CONTRIBUTING.md` for submissions: open an issue first, then fork and submit a PR; keep lint, format, type checks, and tests all green.
