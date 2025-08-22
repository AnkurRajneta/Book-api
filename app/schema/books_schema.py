from pydantic import BaseModel
from typing import Optional

class AddBooks(BaseModel):
    id:int
    title:str
    author:str
    genre:str
    published_year:int
    available:bool
    
    class Config:
        from_attributes = True

class UpdateBooks(BaseModel):
    id: int
    title:Optional[str]
    author:Optional[str]
    genre:Optional[str]
    published_year:Optional[int]
    available:Optional[bool]

class GetBooks(BaseModel):
    id:int
    title:str
    author:str
    genre:str
    published_year:int
    available:bool

    class Config:
        from_attributes = True



    