from app.services.user_services import UserService
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.user_schema import *
from app.schema.books_schema import *
from app.schema.review_schema import *
from app.config.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List


router = APIRouter()

@router.post("")
async def create_user_controller(payload:UserCreateSchema, db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.create_user_service(payload)


@router.post("/{role}")
async def identifier_user_controller(role:str,action:str,payload:AddBooks, update_payload:UpdateBooks,id:int, create_review:ReviewSchema, update_review:UpdateSchema, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.identifying_member_service(role,action, payload,update_payload,create_review, update_review,id)
