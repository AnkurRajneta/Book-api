from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.review_model import ReviewModel
from app.models.user_model import UserModel
from app.schema.user_schema import *
from app.schema.books_schema import AddBooks, GetBooks, UpdateBooks
from fastapi import HTTPException
from app.enums.enums import UserRoleEnum as Enum
from sqlalchemy.orm import selectinload



class UserRepository:
    def __init__(self,db:AsyncSession):
        self.db = db



    async def create_user_repository(self, payload:UserCreateSchema):
        try:
            user = UserModel(username = payload.username,
                            email = payload.email,
                            password = payload.password,
                            role = payload.role)
            
            
            
            self.db.add(user)
            await self.db.commit()
            await self.db.refresh(user)
            return user
        except Exception as e:
            raise HTTPException(f"error:{e}")
    

    async def get_user_by_username_repository(self,username:str):
        user = select(UserModel).where(UserModel.username ==username).options(selectinload(UserModel.reviews).selectinload(ReviewModel.book))
        result = await self.db.execute(user)
        return result.scalars().first()

    async def get_all_users_repository(self):
        stmt = select(UserModel).options(selectinload(UserModel.reviews).selectinload(ReviewModel.book))
        result = await self.db.execute(stmt)
        return result.scalars().all()
    
    async def get_user_by_id_repository(self, id:int):
        stmt = select(UserModel).where(UserModel.id == id).options(selectinload(UserModel.reviews).selectinload(ReviewModel.book))
        result = await self.db.execute(stmt)
        return result.scalars().first()
    
    async def update_user_by_id_repository(self, id:int, payload:UserUpdateSchema):
        stmt = select(UserModel).where(UserModel.id == id)
        result = await self.db.execute(stmt)
        updated_result = result.scalars().first()

        if not updated_result:
            raise HTTPException(status_code=404, detail="User Not Found")
        
        updated_result.username = payload.username
        updated_result.email = payload.email
        updated_result.password = payload.password
        updated_result.role = payload.role

        await self.db.commit()
        await self.db.refresh(updated_result)
        return updated_result
    
    async def delete_user_by_id_repository(self, id: int):
        stmt = select(UserModel).where(UserModel.id == id)
        result = await self.db.execute(stmt)
        deleted_item = result.scalars().first()

        if not deleted_item:
            raise HTTPException(status_code=404, detail="User not found")
        
        await self.db.delete(deleted_item)
        await self.db.commit()
        return {"message": "Deleted successfully"}
     
        