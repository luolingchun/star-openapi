# Parameter Contract

`star-openapi` uses reserved function parameter names to decide where request data comes from. These names are part of the public contract and should not be renamed.

## Reserved parameter names

| Name | Source | Expected annotation |
|---|---|---|
| `header` | `request.headers` | `pydantic.BaseModel` subclass |
| `cookie` | `request.cookies` | `pydantic.BaseModel` subclass |
| `path` | `request.path_params` | `pydantic.BaseModel` subclass |
| `query` | `request.query_params` | `pydantic.BaseModel` subclass |
| `form` | `await request.form()` | `pydantic.BaseModel` subclass |
| `body` | JSON request body | `pydantic.BaseModel` subclass |
| `request` | the Starlette `Request` | `starlette.requests.Request` |

An endpoint may declare any subset of these names. They are matched by name in the function signature; the annotation on `header`, `cookie`, `path`, `query`, `form`, and `body` must be a Pydantic model class, not a plain `dict` or another type.

```python
from pydantic import BaseModel
from starlette.responses import JSONResponse

from star_openapi import OpenAPI


class BookPath(BaseModel):
    id: int


class BookQuery(BaseModel):
    keyword: str | None = None


app = OpenAPI(info={"title": "Book API", "version": "1.0.0"})


@app.get("/book/{id}")
async def get_book(path: BookPath, query: BookQuery):
    return JSONResponse({"id": path.id, "keyword": query.keyword})
```

## Type requirements

- Annotations for the six data sources must be `pydantic.BaseModel` subclasses.
- Optional fields are supported with `X | None`.
- `list` fields under `query` and `form` are read with `getlist()`, so repeated keys are collected.
- Under `form`, non-string values are parsed as JSON when possible; `UploadFile` fields come from `request.form()`.
- `body` is parsed from the JSON request body; raw JSON bytes are also accepted.

## Aliases and `populate_by_name`

Field aliases are honored. When `populate_by_name` is enabled, both the alias and the field name are accepted.

```python
from pydantic import BaseModel, ConfigDict, Field


class BookQuery(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    page_size: int = Field(alias="pageSize")
```

For headers, matching is case-insensitive because HTTP header names are lowercased before lookup. Aliases containing a hyphen (for example `x-request-id`) are supported.

## Path parameters

Path parameters are validated from `request.path_params`. Declare the matching fields on the `path` model; there is no need to also list them as endpoint arguments.

```python
class BookPath(BaseModel):
    id: int


@app.get("/book/{id}")
async def get_book(path: BookPath):
    return {"id": path.id}
```

## Accessing the raw request

Add a parameter named `request` to receive the Starlette `Request` alongside the validated models:

```python
from starlette.requests import Request


@app.get("/whoami")
async def whoami(request: Request):
    return {"client": request.client.host if request.client else None}
```

## Validation errors

Validation failures raise Pydantic's `ValidationError`, which is handled by a registered exception handler and returns HTTP 422 by default. Customize `validation_error_status`, `validation_error_model`, and `validation_error_callback` on `OpenAPI`; see [Validation error](Specification.md#validation-error).

## See also

- [Core Concepts](../Core_Concepts.md)
- [Request.md](Request.md)
- [Response.md](Response.md)
