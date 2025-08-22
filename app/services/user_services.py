from app.repository.user_repository import UserRepository
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.user_schema import *
from app.schema.books_schema import *
from app.schema.review_schema import *
from app.enums.enums import UserRoleEnum as Enum
from sqlalchemy import select
from app.models.user_model import UserModel


class UserService:
    def __init__(self, db:AsyncSession):
        self.repo = UserRepository(db)

       
    async def create_user_service(self, payload:UserCreateSchema):
        return await self.repo.create_user_repository(payload)
    

    async def identifying_member_service(self, role:str,action:str,payload:AddBooks, update_payload:UpdateBooks,id:int, create_review:ReviewSchema, update_review:UpdateSchema):
        return self.repo.identifying_member_repository(role, action, payload,update_payload,create_review, update_review,id )

