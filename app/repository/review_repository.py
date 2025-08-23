from sqlalchemy.ext.asyncio import AsyncSession
from app.models.review_model import ReviewModel
from app.schema.review_schema import ReviewSchema,UpdateSchema
from sqlalchemy import select
from fastapi import HTTPException

class ReviewRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    

    async def create_reviews_repository(self, payload:ReviewSchema):
        new_review = ReviewModel(
            comment = payload.comment,
            book_id = payload.book_id,
            user_id = payload.user_id
        )

        self.db.add(new_review)
        await self.db.commit()
        await self.db.refresh(new_review)
        return new_review

    async def update_review_repository(self,id: int,payload:UpdateSchema):
        stmt = select(ReviewModel).where(ReviewModel.id == id)
        result = await self.db.execute(stmt)
        updated_result = result.scalars().first()

        if not updated_result:
            raise HTTPException(status_code=404, detail="Review not found")
        
        updated_result.comment = payload.comment
        updated_result.book_id = payload.book_id
        updated_result.user_id = payload.user_id

        await self.db.commit()
        await self.db.refresh(updated_result)
        return updated_result
    

    async def delete_review_repository(self, id: int):
        stmt = select(ReviewModel).where(ReviewModel.id == id)
        result = await self.db.execute(stmt)
        deleted_item = result.scalars().first()

        if not deleted_item:
         raise HTTPException(status_code=404, detail="Review not found")
        
        await self.db.delete(deleted_item)
        await self.db.commit()
        return {"message": "Deleted successfully"}

