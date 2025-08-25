from pydantic import BaseModel, EmailStr
from typing import Optional

from app.enums.enums import UserRoleEnum


class AuthSchema(BaseModel):
    username:str
    password:str

class RegisterSchema(BaseModel):
    username:Optional[str]
    password:Optional[str]
    email:Optional[EmailStr]
    role:UserRoleEnum


class RegisterOut(BaseModel):
    id:int
    username:str
    class Config:
        from_attributes = True
