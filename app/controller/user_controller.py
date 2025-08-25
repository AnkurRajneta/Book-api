from app.constants.response_messages import ResponseMessages
from app.dependencies.handler_response import create_response
from app.services.user_services import UserService
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.user_schema import *
from app.schema.books_schema import *
# from app.schema.review_schema import *
from app.config.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List


router = APIRouter()




@router.post("")
async def create_user_controller(payload:UserCreateSchema, db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    result =  await service.create_user_service(payload)
    return result

@router.get("")
async def get_all_user_controller(db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    result =  await service.get_all_user_service()
    return result

@router.get("/{id}", response_model=UserOutputSchema)
async def get_user_by_id_controller(id:int, db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    result = await service.get_user_by_id_service(id)
    return result

@router.put("/update/{id}")
async def update_user_by_id_controller(id:int, payload:UserUpdateSchema, db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    result =  await service.update_user_by_id_service(id, payload)
    return result

@router.delete("/delete/{id}")
async def delete_user_by_id_controller(id:int, db:AsyncSession = Depends(get_db)):
    service = UserService(db)
    result = await service.delete_user_by_id_service(id)
    return result

