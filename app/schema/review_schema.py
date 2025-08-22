from pydantic import BaseModel
from typing import Optional
class ReviewSchema(BaseModel):
      comment: str

class UpdateSchema(BaseModel):
      comment: Optional[str]
      class Config:
            from_attributes = True