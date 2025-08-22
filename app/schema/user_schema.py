from pydantic import BaseModel,EmailStr
from app.enums.enums import UserRoleEnum

class UserCreateSchema(BaseModel):
    
    username:str
    email:EmailStr
    password:str
    role:UserRoleEnum

    class Config:
        from_attributes = True