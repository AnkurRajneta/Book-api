from app.repository.review_repository import ReviewRepository
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.review_schema import *

class ReviewService:

    def __init__(self, db: AsyncSession):
        self.repo = ReviewRepository(db)

    async def create_review_service(self, payload:ReviewSchema):
        return await self.repo.create_reviews_repository(payload)
    
    async def update_review_service(self, id: int, payload:UpdateSchema):
        return await self.repo.update_review_repository(id, payload)
    
    async def delete_review_service(self, id:int):
        return await self.repo.delete_review_repository(id)