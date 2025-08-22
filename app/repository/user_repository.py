from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user_model import UserModel
from app.schema.user_schema import *
from app.schema.review_schema import *
from app.schema.books_schema import AddBooks, GetBooks, UpdateBooks
from fastapi import HTTPException
from app.enums.enums import UserRoleEnum as Enum
from app.enums.enums import Different as differ
from app.repository.books_repository import BooksRepository
from app.repository.review_repository import ReviewRepository


class UserRepository:
    def __init__(self,db:AsyncSession):
        self.db = db
        self.repo = BooksRepository(db)
        self.review = ReviewRepository(db)


    async def create_user_repository(self, payload:UserCreateSchema):
        user = UserModel(username = payload.username,
                         email = payload.email,
                         password = payload.password,
                         role = payload.role)
        
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
    
    async def get_all_users_repository(self):
        stmt = select(UserModel)
        result = await self.db.execute(stmt)
        return result.scalars().all()
    
    async def identifying_member_repository(self, role:str, action:str,payload:AddBooks, update_payload:UpdateBooks,id:int, create_review:ReviewSchema, update_review:UpdateSchema):
        stmt = select(UserModel)
        if role == (Enum.ADMIN.value in stmt):
            if action == differ.ADD:
                return await self.repo.adding_book_repository(payload)
            
            if action == differ.UPDATE:
                return await self.repo.update_book_repository(update_payload,id)
            
            if action == differ.DELETE:
                return await self.repo.delete_book_repository(id)
            
            if action == differ.GET:
                return await self.repo.get_all_books()
        
        elif role == Enum.USER.value in stmt:
            if action == differ.ADD:
                return await self.review.create_reviews_repository(create_review)
            
            if action == differ.UPDATE:
                return await self.review.update_review_repository(id, update_review)
            
            if action == differ.DELETE:
                return await self.review.delete_review_repository(id)


        
        
        
        