# OpenAPI

The main application class. It subclasses `starlette.applications.Starlette`, so the full Starlette API
(middleware, lifecycle hooks, static files, mounting, etc.) is available in addition to what is listed here.

```python
from star_openapi import OpenAPI

app = OpenAPI(info={"title": "My API", "version": "1.0.0"})
```

## Constructor

`OpenAPI(*, info=None, security_schemes=None, servers=None, external_docs=None, operation_id_callback=..., openapi_extensions=None, validation_error_status=422, validation_error_model=ValidationErrorModel, validation_error_callback=..., responses=None, doc_ui=True, doc_prefix="/openapi", doc_url="/openapi.json", **kwargs)`

| Parameter | Default | Description |
|---|---|---|
| `info` | `{"title": "OpenAPI", "version": "1.0.0"}` | API title/version as an `Info` model or dict. |
| `security_schemes` | `None` | Security scheme definitions as models or dicts. |
| `servers` | `None` | Server objects providing connectivity info. |
| `external_docs` | `None` | External documentation object. |
| `operation_id_callback` | `get_operation_id_for_path` | Custom operation ID generator; called with `name`, `path`, `method`. |
| `openapi_extensions` | `None` | Specification extensions merged into the JSON document (e.g. `x-*` keys). |
| `validation_error_status` | `422` | HTTP status for Pydantic validation failures. |
| `validation_error_model` | `ValidationErrorModel` | Model describing validation errors in the spec. |
| `validation_error_callback` | `make_validation_error_response` | Callable returning the error response. |
| `responses` | `None` | Global responses merged into every operation. |
| `doc_ui` | `True` | Enable OpenAPI documentation generation and UI routes. |
| `doc_prefix` | `"/openapi"` | URL prefix for the documentation UI. |
| `doc_url` | `"/openapi.json"` | URL of the JSON specification document. |
| `**kwargs` | — | Forwarded to `Starlette.__init__`. |

## Route decorators

`get`, `post`, `put`, `delete`, and `patch` share the same signature:

```python
@app.post(
    "/book",
    name=None,
    tags=None,
    summary=None,
    description=None,
    external_docs=None,
    operation_id=None,
    deprecated=None,
    security=None,
    servers=None,
    openapi_extensions=None,
    request_body=None,
    responses=None,
    doc_ui=True,
)
async def create_book(body: BookModel):
    ...
```

`GET` and `DELETE` do not accept `request_body`. All decorators return the original function unchanged and register a
wrapped endpoint with Starlette. The `summary` and `description` arguments override values extracted from the function
docstring. See [Route Operation](../Usage/Route_Operation.md) for each argument's meaning.

`websocket(rule, *, name=None)` registers a WebSocket endpoint:

```python
@app.websocket("/ws")
async def echo(websocket: WebSocket):
    await websocket.accept()
    ...
```

## Registering routers

`register_api(api: APIRouter) -> None` merges an `APIRouter`'s paths, schemas, tags, and routes into the application.

```python
api = APIRouter(url_prefix="/api")
app.register_api(api)
```

## Specification

| Member | Description |
|---|---|
| `api_doc` | Property returning the generated OpenAPI 3.1.0 dict; generated lazily on first access and cached. |
| `generate_spec_json()` | Build and cache `spec_json` from the collected paths and components. |
| `spec_json` | Cached specification dict. |

## Reference

::: star_openapi.OpenAPI
