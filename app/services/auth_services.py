from datetime import timedelta
from email import message
from fastapi import HTTPException
from app.repository.user_repository import UserRepository
from app.schema.auth_schema import *
from sqlalchemy.ext.asyncio import AsyncSession

from app.utils import utils 


class AuthService:
    def __init__(self,db:AsyncSession):
        self.repo = UserRepository(db)

    async def auth_service(self,username:str, password:str):
        if not username or not password:
            return HTTPException(
                status_code=404,
                message="Please enter both username and password"
            )
        user = await self.repo.get_user_by_username_repository(username)
        if not user:
            return HTTPException(
                status_code=404,
                message="User Not Found"
            )
        if not password==user.password:
            return HTTPException(
                status_code=401,
                message="Password is incorrect"
            )
        
        token_data={
            'id':user.id,
            "user_name":user.username,
            "role":user.role
        }
        
        token=utils.create_jwt(data=token_data,expires_delta=timedelta(minutes=30))
        return {
            "status_code":200,
            "error":None,
            "message":"Logged in successfully",
            "data":{
                "access_token":token
            }
        }
    
    async def register_auth(self, payload:RegisterSchema):
        new_user = await self.repo.create_user_repository(payload)
        return new_user
