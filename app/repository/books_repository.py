from operator import or_
from fastapi import HTTPException
from sqlalchemy import select,func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.book_model import BookModel
from app.models.review_model import ReviewModel
from app.schema.books_schema import *  # noqa: F403


class BooksRepository:
    def __init__(self, db: AsyncSession):
        self.db = db


    async def get_book_by_search(self,payload:BookSearch):
        stmt = select(BookModel).options(selectinload(BookModel.reviews).selectinload(ReviewModel.user))
        if payload.search:
            search_term = f"%{payload.search.lower()}%"

            stmt = stmt.where(
                or_(
                    func.lower(BookModel.title).like(search_term),
                    func.lower(BookModel.author).like(search_term)
                    
                )
            )

            result = await self.db.execute(stmt)
            value = result.scalars().first()
            return value

    async def adding_book_repository(self, payload: AddBooks):
        new_book = BookModel(
            title=payload.title,
            author=payload.author,
            genre=payload.genre,
            published_year=payload.published_year,
            available=payload.available,
        )
        self.db.add(new_book)
        await self.db.commit()
        await self.db.refresh(new_book)
        return new_book

    async def update_book_repository(self, id: int, payload: UpdateBooks):
        stmt = select(BookModel).where(BookModel.id == id)
        result = await self.db.execute(stmt)
        updated_result = result.unique().scalars().first()

        if not updated_result:
            raise HTTPException(status_code=404, detail="Book not found")

        updated_result.title = payload.title
        updated_result.author = payload.author
        updated_result.genre = payload.genre
        updated_result.published_year = payload.published_year
        updated_result.available = payload.available

        await self.db.commit()
        await self.db.refresh(updated_result)
        return updated_result

    async def get_book_by_id_repository(self, id: int):
        stmt = (
            select(BookModel)
            .where(BookModel.id == id)
            .options(selectinload(BookModel.reviews).selectinload(ReviewModel.user))
        )
        result = await self.db.execute(stmt)
        return result.unique().scalars().first()

    async def get_all_books_repository(self,skip:int=1, limit:int = 2):
        stmt = select(BookModel).offset(skip).limit(limit).options(selectinload(BookModel.reviews).selectinload(ReviewModel.user))
        result = await self.db.execute(stmt)
        return result.unique().scalars().all()

    async def delete_book_repository(self, id: int):
        stmt = select(BookModel).where(BookModel.id == id)
        result = await self.db.execute(stmt)
        deleted_item = result.scalars().first()

        if not deleted_item:
            raise HTTPException(status_code=404, detail="Book not found")

        await self.db.delete(deleted_item)
        await self.db.commit()
        return {"message": "Deleted successfully"}
