from functools import wraps

from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.testclient import TestClient

from star_openapi import OpenAPI

app = OpenAPI()
client = TestClient(app)


class BookModel(BaseModel):
    name: str


def role_required(name: str):
    """Decorator factory: the wrapper explicitly receives request."""

    def decorator(func):
        @wraps(func)
        async def wrapper(request, *args, **kwargs):
            return await func(request=request, **kwargs)

        return wrapper

    return decorator


@app.get("/book", summary="get books")
@role_required(name="get book list")
async def get_book(request: Request, query: BookModel):
    return JSONResponse({"path": request.url.path, "name": query.name})


def test_decorated_endpoint():
    response = client.get("/book", params={"name": "book"})
    assert response.status_code == 200
    assert response.json() == {"path": "/book", "name": "book"}
