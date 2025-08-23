from app.repository.books_repository import BooksRepository
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.books_schema import *
from fastapi import HTTPException

class BooksService:
    def __init__(self, db: AsyncSession):
        self.repo = BooksRepository(db)

    async def create_books_service(self, payload:AddBooks):
        return await self.repo.adding_book_repository(payload)
    
    async def get_all_books_service(self):
        return await self.repo.get_all_books_repository()
    
    async def get_book_by_id_service(self, id:int):
        return await self.repo.get_book_by_id_repository(id)
    
    async def update_book_service(self,id:int,payload:UpdateBooks):
        return await self.repo.update_book_repository(id,payload)
    
    async def delete_book_service(self, id:int):
        return await self.repo.delete_book_repository(id)
    
