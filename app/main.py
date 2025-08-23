from fastapi import FastAPI, Depends
from fastapi.openapi.utils import get_openapi
from app.config.database import Base, engine
from app.models import *
from app.controller.books_controller import router as book_router
from app.controller.review_controller import router as review_router
from app.controller.user_controller import router as user_router

async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app = FastAPI(
    title="Book API",
    version="1.0.0"
)   


app.include_router(book_router, prefix="/api/v1/book", tags=["Book"])
app.include_router(review_router, prefix="/api/v1/review", tags=["Review"])
app.include_router(user_router, prefix="/api/v1/user", tags=["User"])