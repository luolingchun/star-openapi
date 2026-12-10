# Models

This page lists the Pydantic models that back the generated OpenAPI 3.1.0 document, plus a few helpers used by the
framework. Most of them are direct mappings of the standard
[OpenAPI 3.1.0 objects](https://spec.openapis.org/oas/v3.1.0); each `::: ` block below renders the model's fields and
docstrings. The tables here give a static, at-a-glance index of what exists and where each model is used.

All models can be imported from `star_openapi.models`; the most commonly used ones are also re-exported from
`star_openapi` (e.g. `Info`, `Server`, `Tag`, `RequestBody`, `UploadFile`).

## Document root and metadata

| Model | Purpose |
|---|---|
| `OpenAPISpec` | Root object of the generated document; holds `info`, `paths`, `components`, `servers`, `security`, and tags. |
| `Info` | API metadata (`title`, `version`, `description`, `contact`, `license`). Passed to `OpenAPI(info=...)`. |
| `Contact` | Contact information inside `Info`. |
| `License` | License information inside `Info`. |
| `ExternalDocumentation` | Link to external docs; used by `OpenAPI`, operations, and tags. |
| `Tag` | Operation grouping metadata (`name`, `description`). |
| `Server` | A server URL with optional variables and description; used by `OpenAPI` and operations. |
| `ServerVariable` | A replaceable variable within a `Server` URL. |

## Paths and operations

| Model | Purpose |
|---|---|
| `Paths` | Mapping of path strings to `PathItem` objects. |
| `PathItem` | The operations (`get`, `post`, ...) available at one path. |
| `Operation` | A single API operation: parameters, request body, responses, security, tags. |
| `Parameter` | A path/query/header/cookie parameter definition. |
| `ParameterInType` | Enum of allowed parameter locations (`path`, `query`, `header`, `cookie`). |
| `StyleValues` | Enum of OpenAPI parameter serialization styles. |
| `Header` | A response header definition. |
| `RequestBody` | A request body with content/media-type schemas; also used via `request_body=` on routes. |
| `MediaType` | Schema and example for one content type inside a request body or response. |
| `Response` | A single response (description, headers, content, links). |
| `Responses` | Mapping of status codes to `Response` objects. |
| `Callback` | Callback operations keyed by expression. |
| `Link` | A design-time link from a response to another operation. |
| `Example` | An inline example value with optional summary/description. |
| `Encoding` | Serialization details for a media type's properties. |

## Schemas and components

| Model | Purpose |
|---|---|
| `Schema` | A JSON Schema / OpenAPI schema object describing a data type. |
| `Components` | Reusable schemas, responses, parameters, examples, request bodies, security schemes, etc. |
| `Reference` | A `$ref` pointer to a component or external document. |
| `Discriminator` | Polymorphic deserialization hint used with `oneOf`/`anyOf`. |
| `XML` | XML representation metadata for a schema. |

## Security

| Model | Purpose |
|---|---|
| `SecurityScheme` | Definition of a security scheme (http, apiKey, oauth2, openIdConnect, mutualTLS). |
| `SecurityRequirement` | Mapping of scheme names to required scopes; combined into `security=`. |
| `OAuthFlow` | Configuration for one OAuth 2.0 flow. |
| `OAuthFlows` | The set of supported OAuth 2.0 flows for a scheme. |
| `OAuthConfig` | Swagger UI's `oauth2` client configuration (`clientId`, `clientSecret`, etc.). |

## Framework helpers

| Model | Purpose |
|---|---|
| `UploadFile` | An uploaded file from a form field; exposes `filename`, `content_type`, and `read()`. |
| `ValidationErrorModel` | Default shape of a Pydantic validation error response; override with `validation_error_model=`. |

## Detailed definitions

::: star_openapi.models.OpenAPISpec

::: star_openapi.models.OAuthConfig

::: star_openapi.models.Callback

::: star_openapi.models.Components

::: star_openapi.models.Contact

::: star_openapi.models.Discriminator

::: star_openapi.models.Encoding

::: star_openapi.models.Example

::: star_openapi.models.ExternalDocumentation

::: star_openapi.models.UploadFile

::: star_openapi.models.Header

::: star_openapi.models.Info

::: star_openapi.models.License

::: star_openapi.models.Link

::: star_openapi.models.MediaType

::: star_openapi.models.OAuthFlow

::: star_openapi.models.OAuthFlows

::: star_openapi.models.Operation

::: star_openapi.models.Parameter

::: star_openapi.models.ParameterInType

::: star_openapi.models.PathItem

::: star_openapi.models.Paths

::: star_openapi.models.Reference

::: star_openapi.models.RequestBody

::: star_openapi.models.Response

::: star_openapi.models.Responses

::: star_openapi.models.Schema

::: star_openapi.models.SecurityRequirement

::: star_openapi.models.SecurityScheme

::: star_openapi.models.Server

::: star_openapi.models.ServerVariable

::: star_openapi.models.StyleValues

::: star_openapi.models.Tag

::: star_openapi.models.ValidationErrorModel

::: star_openapi.models.XML
