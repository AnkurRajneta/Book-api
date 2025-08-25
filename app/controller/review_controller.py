import stat

from h11 import Response
from app.constants.response_messages import ResponseMessages
from app.dependencies.handler_response import create_response
from app.middlewares.auth_middleware import get_current_user
from app.services.review_service import ReviewService
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.review_schema import *
from typing import List
from app.config.database import get_db

router = APIRouter()

@router.post("")
async def create_review_controller(payload:ReviewSchema, db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    if current_user["role"] == "User":
        service = ReviewService(db)
        result =  await service.create_review_service(payload)
        return create_response(
            data = result,
            message = ResponseMessages.Reviews.INSERT_REVIEWS,
            status_code=status.HTTP_200_OK
        )
    else:
        raise HTTPException(status_code=404, detail="Invalid User")


@router.put("/{id}", response_model=NormalSchema)
async def update_all_review_controller(id:int,payload:UpdateSchema, db: AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    if current_user["role"] == "User":
        service = ReviewService(db)
        result =  await service.update_review_service(id, payload)
        return create_response(
            data = result,
            message = ResponseMessages.Reviews.UPDATED_REVIEWS,
            status_code=status.HTTP_200_OK
        )
    else:
        raise HTTPException(status_code=404, detail="Invalid User")


@router.delete("/{id}")
async def delete_all_review_controller(id:int, db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    if current_user["role"] == "User":
        service = ReviewService(db)
        result =  await service.delete_review_service(id)
        return create_response(
            data = result,
            message = ResponseMessages.Reviews.DELETED_REVIEWS,
            status_code = status.HTTP_200_OK
        )
    else:
        raise HTTPException(status_code=404, detail = "Invalid User")