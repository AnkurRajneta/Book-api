from fastapi import FastAPI, Depends
from fastapi.openapi.utils import get_openapi
from app.config.database import Base, engine
from app.models import *
from app.controller.books_controller import router as book_router
from app.controller.review_controller import router as review_router
from app.controller.user_controller import router as user_router
from app.controller.auth_controller import router as auth_router
from app.middlewares.auth_middleware import get_current_user

async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app = FastAPI(
    title="Book API",
    version="1.0.0"
)

# Routers
app.include_router(book_router, prefix="/api/v1/book", tags=["Book"])
app.include_router(review_router, prefix="/api/v1/review", tags=["Review"])
app.include_router(user_router, prefix="/api/v1/user", tags=["User"])
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])  # <-- fixed typo (vi -> v1)

@app.get("/")
def root():
    return {"message": "Welcome to Book API"}  # fixed typo: Blog API -> Book API

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        routes=app.routes,
    )

    # Define Bearer token auth scheme
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    # Apply security globally
    openapi_schema["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
