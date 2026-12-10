# APIRouter

Groups related endpoints and applies shared metadata (URL prefix, tags, security, responses). It subclasses
`starlette.routing.Router`. Register it on an `OpenAPI` app — or on another `APIRouter` for nesting — with
`register_api()`.

```python
from star_openapi import APIRouter

api = APIRouter(url_prefix="/api")


@api.get("/book")
async def get_book():
    ...


app.register_api(api)
```

## Constructor

`APIRouter(*, url_prefix="", tags=None, security=None, operation_id_callback=..., responses=None, doc_ui=True, **kwargs)`

| Parameter | Default | Description |
|---|---|---|
| `url_prefix` | `""` | Prefix prepended to every route path in this router, both in ASGI routing and in the spec. |
| `tags` | `None` | Tags applied to every operation in this router. |
| `security` | `None` | Security requirements applied to every operation. |
| `operation_id_callback` | `get_operation_id_for_path` | Custom operation ID generator; called with `url_prefix`, `name`, `path`, `method`. |
| `responses` | `None` | Responses merged into every operation in this router. |
| `doc_ui` | `True` | Generate OpenAPI metadata for this router; set `False` to skip documentation. |
| `**kwargs` | — | Forwarded to `starlette.routing.Router.__init__`. |

## Route decorators

`get`, `post`, `put`, `delete`, and `patch` share the same signature as the `OpenAPI` decorators (see
[OpenAPI](OpenAPI.md#route-decorators)):

```python
@api.post(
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

`websocket(rule, *, name=None)` registers a WebSocket endpoint.

## Registering routers

`register_api(api: APIRouter) -> None` registers another router on this one. Paths and metadata are prefixed by this
router's `url_prefix`, so nesting composes naturally:

```python
api = APIRouter(url_prefix="/api/book")
english = APIRouter()
chinese = APIRouter()

api.register_api(english)
api.register_api(chinese)
app.register_api(api)
```

!!! note

    Register nested routers on the parent first, then register only the parent on the app. A child that is also
    registered directly on the app would expose its endpoints at two different paths (e.g. `/api/book/english` and
    `/english`).

## Reference

::: star_openapi.APIRouter
