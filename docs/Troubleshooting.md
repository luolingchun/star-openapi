# Troubleshooting

Common setup and behavior issues, with the checks that usually resolve them.

## The documentation UI is blank

`star-openapi` does not bundle a UI by default. Install at least one UI plugin:

```bash
pip install -U 'star-openapi[swagger]'
```

Or install all supported UIs:

```bash
pip install -U 'star-openapi[swagger,redoc,rapidoc,rapipdf,scalar,elements]'
```

See [UI Templates](Usage/UI_Templates.md) for the available plugins.

If `doc_ui=False` was passed to `OpenAPI`, `APIRouter`, or an endpoint, documentation generation is intentionally disabled for that scope. See [Configuration Precedence](Usage/Configuration_Precedence.md).

## `/openapi/openapi.json` is missing

Check the following:

- `doc_ui` is not `False` on the application.
- `doc_prefix` or `doc_url` was not changed; the defaults are `doc_prefix="/openapi"` and `doc_url="/openapi.json"`, so the full path is `/openapi/openapi.json`.
- The endpoint or its router was not declared with `doc_ui=False`.

## `star` cannot find the application

The default application target is `asgi:app`. Specify the module and attribute explicitly:

```bash
star run -a module:app
```

`--app` is the long form of `-a`. Add `--verbose` to print the import traceback when discovery fails. See [CLI](Usage/CLI.md).

## Validation errors return 422

This is the default. Customize `validation_error_status`, `validation_error_model`, and `validation_error_callback` on `OpenAPI`. See [Validation error](Usage/Specification.md#validation-error).

## An endpoint does not appear in the OpenAPI document

Check the following:

- `doc_ui=False` was not passed to the application, router, or endpoint.
- The router was registered with `app.register_api(router)`.
- Nested routers were registered with `register_api()` on the parent router before the parent was registered on the app.
- The expected path includes the router's `url_prefix`.

## Returning a dict or tuple does not work

Return a Starlette `Response` (for example `JSONResponse`) from an endpoint. A tuple of `(body, status_code)` is not a valid ASGI response.

## Form parsing fails

Form parsing needs the `python-multipart` package:

```bash
pip install python-multipart
```

## YAML export or SchemaGenerator fails

YAML output requires the optional `pyyaml` package:

```bash
pip install pyyaml
```

## Documentation examples fail after an upgrade

- Use Pydantic v2 methods: `model_dump()` and `model_dump_json()`.
- Register routers with `app.register_api(router)`, not the FastAPI-style `app.include_router(router)`.
- Compare the example with the signatures in [API Reference](Reference/OpenAPI.md) if it still fails.

## See also

- [Core Concepts](Core_Concepts.md)
- [Parameter Contract](Usage/Parameter_Contract.md)
- [Configuration Precedence](Usage/Configuration_Precedence.md)
