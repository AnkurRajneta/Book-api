from pydantic import BaseModel
from typing import Optional

class ReviewSchema(BaseModel):
      comment: str
      book_id:int
      user_id:int

class UpdateSchema(BaseModel):
      comment: Optional[str]
      book_id:Optional[int]
      user_id:Optional[int]
      
      class Config:
            from_attributes = True

class UserReviewResponse(BaseModel):
      id:int
      username:str

class GetSchema(BaseModel):
      id:int
      comment:str
      user:UserReviewResponse

class NormalSchema(BaseModel):
      id:Optional[int]
      comment:Optional[str]
      book_id:Optional[int]
      user_id:Optional[int]

