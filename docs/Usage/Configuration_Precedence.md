# Configuration Precedence

`star-openapi` supports options at application, router, and endpoint level. The merge rule depends on the option: some values are overwritten, some are concatenated, and some only exist at one level.

## General rule

```text
endpoint
    > APIRouter
        > OpenAPI application
```

An explicit endpoint value usually wins, but the details vary. The matrix below reflects the current implementation.

## Option matrix

| Option | Application (`OpenAPI`) | Router (`APIRouter`) | Endpoint decorator | Merge behavior |
|---|---|---|---|---|
| `responses` | `responses=` | `responses=` | `responses=` | Dicts are merged; endpoint keys win over router keys. App-level responses apply only to routes registered directly on the app, not to routes collected from an `APIRouter`. |
| `tags` | no | `tags=` | `tags=` | Endpoint tags and router tags are combined and deduplicated by name. No application-level tags option. |
| `security` | `security_schemes=` (defines schemes only) | `security=` | `security=` | Endpoint and router security lists are concatenated (endpoint first). `security_schemes` only defines schemes; apply them with `security=`. |
| `doc_ui` | `doc_ui=` | `doc_ui=` | `doc_ui=` | `False` at any level disables documentation for that scope: app disables the whole UI, router skips that group, endpoint excludes that operation. |
| `operation_id` | `operation_id_callback=` | `operation_id_callback=` | `operation_id=` | An explicit endpoint `operation_id` wins; otherwise the callback generates one. The callback receives `url_prefix` only for `APIRouter`. |
| `servers` | `servers=` | no | `servers=` | Application servers go to the spec top level; endpoint servers go on the operation. |
| `external_docs` | `external_docs=` | no | `external_docs=` | Set at app level for the whole API or on a single operation. |
| `openapi_extensions` | `openapi_extensions=` | no | `openapi_extensions=` | App-level extensions are written to the top-level spec; endpoint extensions live on the operation. |
| `validation_error_status` / `_model` / `_callback` | constructor arguments | no | no | Application level only. |
| `doc_prefix` / `doc_url` | constructor arguments | no | no | Application level only. |

## Example

```python
from pydantic import BaseModel
from starlette.responses import JSONResponse

from star_openapi import APIRouter, OpenAPI, Tag


class NotFound(BaseModel):
    message: str


app = OpenAPI(info={"title": "Book API", "version": "1.0.0"}, responses={404: None})
api = APIRouter(url_prefix="/api", tags=[Tag(name="book")], responses={401: NotFound})


@app.get("/health")
async def health():
    return JSONResponse({"status": "ok"})


@api.get("/book", responses={403: NotFound})
async def get_books():
    return JSONResponse({"books": []})


app.register_api(api)
```

In this example:

- `/health` has `404` (from the app) and `422` (the automatic validation error response).
- `/api/book` has `401` (from the router) and `403` (from the endpoint) — it does **not** inherit the app-level `404`.
- `/book` is tagged `book` from the router; endpoint tags would be merged with it.

## `doc_ui`

`doc_ui=False` disables documentation collection for the scope where it is set:

- On `OpenAPI`, no documentation UI or spec route is mounted at all.
- On `APIRouter`, operations in that router are not collected into the document.
- On an endpoint, that operation is excluded from the generated document.

The route itself still works in all three cases; only the generated document changes. See [doc_ui](Specification.md#doc_ui).

## `validation_error_*`

Response validation errors are configured only on the application: `validation_error_status`, `validation_error_model`, and `validation_error_callback`. See [Validation error](Specification.md#validation-error).

## See also

- [Core Concepts](../Core_Concepts.md)
- [Route_Operation.md](Route_Operation.md)
- [Specification.md](Specification.md)
