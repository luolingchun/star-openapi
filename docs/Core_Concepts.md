# Core Concepts

This page defines the main building blocks of `star-openapi`. Read it before customizing request parsing, response validation, or documentation generation.

## Building blocks

| Concept | Implementation | Responsibility |
|---|---|---|
| OpenAPI application | `OpenAPI` | A `Starlette` subclass that owns routes, the OpenAPI document, documentation UI, and the `star` CLI. |
| API router | `APIRouter` | A `Router` subclass that defines routes and collects their OpenAPI metadata; supports nested `url_prefix`. |
| Route | `APIRoute` / `APIWebSocketRoute` | A `Route` / `WebSocketRoute` subclass that also stores `origin_path` for prefix merging. |
| Endpoint | async wrapper from `create_endpoint()` | The ASGI callable Starlette invokes; validates request data, then calls the user function. |
| Operation | OpenAPI `Operation` | The documented form of one endpoint: summary, parameters, responses, security, tags, and extensions. |
| Schema | Pydantic JSON Schema | The generated structure used for request and response models in the OpenAPI document. |
| Plugin | entry point in `star_openapi.plugins` | Adds a documentation UI without coupling the core library to a specific UI package. |

`OpenAPI` and `APIRouter` expose the same route decorators (`get`, `post`, `put`, `delete`, `patch`, `websocket`). Use `OpenAPI` for the application and `APIRouter` to group routes; register a router on the app with `register_api()`.

## Request lifecycle

1. Starlette matches the URL rule and calls the generated endpoint.
2. `create_endpoint()` calls `_validate_request()`, which validates each reserved parameter name with Pydantic.
3. If the function signature contains `request`, the Starlette `Request` is injected.
4. The user function receives validated model instances as keyword arguments.
5. An async function is awaited; a sync function is called directly. The return value must be a Starlette `Response` (or a value Starlette can turn into one).
6. A `ValidationError` is handled by the registered exception handler, returning 422 by default.

See [Parameter Contract](Usage/Parameter_Contract.md) for reserved parameter names and validation details.

## Documentation lifecycle

1. Route decorators register the real ASGI route and write metadata into `paths`, `tags`, and `components_schemas` at the same time.
2. `APIRouter.register_api()` merges a nested router's metadata, prefixing its paths.
3. `OpenAPI.register_api()` merges router metadata into the application and mounts the routes.
4. `api_doc` builds the OpenAPI 3.1.0 document lazily via `generate_spec_json()` and caches it in `spec_json`.
5. The document is served at `/openapi/openapi.json` by default; documentation UIs read from it.

## Scope hierarchy

Options can be set at application, router, and endpoint level:

```text
endpoint
    > APIRouter
        > OpenAPI application
```

Not every option uses the same merge strategy, and some options only exist at one level. See [Configuration Precedence](Usage/Configuration_Precedence.md) for the exact rules.

## Source of truth

- Runtime behavior is defined by the source code and tests.
- Public API surface is defined by `star_openapi/__init__.py`.
- Documentation describes supported public behavior.
- If documentation and tests disagree, tests reflect the current implementation.

## See also

- [Quickstart](Quickstart.md)
- [Parameter Contract](Usage/Parameter_Contract.md)
- [Configuration Precedence](Usage/Configuration_Precedence.md)
- [Troubleshooting](Troubleshooting.md)
