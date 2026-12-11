# Model Config

Pydantic models support [Model Config](https://docs.pydantic.dev/latest/usage/model_config/) options. `star-openapi` reads one of them when generating schemas.

## `by_alias`

Field aliases are used by default in the generated OpenAPI schema. Set `by_alias=False` on a model to emit field names instead, which is useful when a response model declares aliases but the serialized output uses field names.

```python
from pydantic import BaseModel, ConfigDict, Field


class MessageResponse(BaseModel):
    model_config = ConfigDict(by_alias=False)

    message: str = Field(..., description="The message")
    metadata: dict[str, str] = Field(alias="metadata_")
```

`star-openapi` reads this option in `get_model_schema()` when parsing both request models and `responses`. With `by_alias=False`, the schema uses `metadata` rather than `metadata_`.

## `populate_by_name`

For request parsing, `populate_by_name=True` accepts both the alias and the field name. See [Aliases and populate_by_name](Parameter_Contract.md#aliases-and-populate_by_name).
