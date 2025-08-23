from app.services.review_service import ReviewService
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.review_schema import *
from typing import List
from app.config.database import get_db

router = APIRouter()

@router.post("")
async def create_review_controller(payload:ReviewSchema, db:AsyncSession = Depends(get_db)):
    service = ReviewService(db)
    return await service.create_review_service(payload)


@router.put("/{id}", response_model=NormalSchema)
async def update_all_review_controller(id:int,payload:UpdateSchema, db: AsyncSession = Depends(get_db)):
    service = ReviewService(db)
    return await service.update_review_service(id, payload)


@router.delete("/{id}")
async def delete_all_review_controller(id:int, db:AsyncSession = Depends(get_db)):
    service = ReviewService(db)
    return await service.delete_review_service(id)