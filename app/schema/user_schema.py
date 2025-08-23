from typing import Optional,List
from pydantic import BaseModel,EmailStr
from app.enums.enums import UserRoleEnum
from app.schema.review_schema import GetSchema
from app.schema.books_schema import GetCombinedBook

class UserCreateSchema(BaseModel):
    
    username:str
    email:EmailStr
    password:str
    role:UserRoleEnum


class UserUpdateSchema(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password:Optional[str] = None
    role:Optional[UserRoleEnum] = None

class UserOutputSchema(BaseModel):
    id:int
    username:str
    email:EmailStr
    password:str
    role:UserRoleEnum
    reviews:Optional[List[GetSchema]] = None
    
    class Config:
        from_attributes = True

class UserReviewSchema(UserCreateSchema):
    pass