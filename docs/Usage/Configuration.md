star-openapi provides configuration keys for customizing the API documentation UIs.

!!! important

    These keys are read by the optional **UI plugins**, not by the `star-openapi` core. A key only takes effect when its
    corresponding plugin is installed, for example `pip install -U star-openapi[swagger]`. See
    [UI Templates](UI_Templates.md) for the full list of plugins.

Configuration is stored on `app.config`, which is a `dict` (a `Config` instance). Set keys before the first request:

```python
from star_openapi import OpenAPI

app = OpenAPI(info={"title": "My API", "version": "1.0.0"})
app.config["SWAGGER_CONFIG"] = {"docExpansion": "none"}
```

Each UI plugin reads only its own keys, listed below.

## Swagger (plugin: `star-openapi-swagger`)

### SWAGGER_HTML_STRING

Override the HTML template used by Swagger UI. The default `swagger_html_string` lives in the plugin source code
(`star_openapi_swagger/templates.py`).

### SWAGGER_CONFIG

Change the default behavior of Swagger UI.

```python
app.config["SWAGGER_CONFIG"] = {
    "docExpansion": "none",
    "validatorUrl": "https://www.b.com",
}
```

[More configuration options for Swagger UI](https://github.com/swagger-api/swagger-ui/blob/master/docs/usage/configuration.md).

### OAUTH_CONFIG

Configure OAuth 2.0 authorization for Swagger UI.

```python
app.config["OAUTH_CONFIG"] = {"clientId": "xxx", "clientSecret": "xxx"}
```

[More configuration options for Swagger UI OAuth 2.0](https://github.com/swagger-api/swagger-ui/blob/master/docs/usage/oauth2.md).

## Redoc (plugin: `star-openapi-redoc`)

### REDOC_HTML_STRING

Override the HTML template used by Redoc. The default lives in the plugin source code.

### REDOC_CONFIG

Change the default behavior of Redoc UI.

[More configuration options for Redoc UI](https://github.com/Redocly/redoc/blob/main/docs/config.md).

## RapiDoc (plugin: `star-openapi-rapidoc`)

### RAPIDOC_HTML_STRING

Override the HTML template used by RapiDoc. The default lives in the plugin source code.

### RAPIDOC_CONFIG

Change the default behavior of RapiDoc UI.

[More configuration options for RapiDoc UI](https://rapidocweb.com/examples.html).

## RapiPdf (plugin: `star-openapi-rapipdf`)

### RAPIPDF_HTML_STRING

Override the HTML template used by RapiPdf. The default lives in the plugin source code.

### RAPIPDF_CONFIG

Change the default behavior of RapiPdf UI.

[RapiPdf documentation](https://mrin9.github.io/RapiPdf/).

## Scalar (plugin: `star-openapi-scalar`)

### SCALAR_HTML_STRING

Override the HTML template used by Scalar. The default lives in the plugin source code.

### SCALAR_CONFIG

Change the default behavior of Scalar UI.

[More configuration options for Scalar UI](https://github.com/scalar/scalar/blob/main/documentation/configuration.md).

## Elements (plugin: `star-openapi-elements`)

### ELEMENTS_HTML_STRING

Override the HTML template used by Elements. The default lives in the plugin source code.

### ELEMENTS_CONFIG

Change the default behavior of Elements UI.

[More configuration options for Elements UI](https://github.com/stoplightio/elements/blob/main/docs/getting-started/elements/elements-options.md).
