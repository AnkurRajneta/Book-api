from pydantic import BaseModel
from typing import List, Optional
from .review_schema import GetSchema

class AddBooks(BaseModel):
    
    title:str
    author:str
    genre:str
    published_year:int
    available:bool
    
    class Config:
        from_attributes = True

class UpdateBooks(BaseModel):
    
    title:Optional[str]
    author:Optional[str]
    genre:Optional[str]
    published_year:Optional[int]
    available:Optional[bool]
    
    class Config: 
        from_attributes = True

class GetBooks(BaseModel):
    id:int
    title:str
    author:str
    genre:str
    published_year:int
    available:bool
    reviews: Optional[List[GetSchema]] = None

    class Config:
        from_attributes = True

class GetCombinedBook(BaseModel):
    id:int
    title:str
    author:str
    genre:str
    published_year:int
    available:bool

    class Config:
        from_attributes = True

class BookSearch(BaseModel):
    search: Optional[str] = None
    class Config:
        from_attributes = True


    