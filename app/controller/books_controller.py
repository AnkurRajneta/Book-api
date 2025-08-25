from app.constants.response_messages import ResponseMessages
from app.dependencies.handler_response import create_response
from app.middlewares.auth_middleware import get_current_user
from app.services.books_services import BooksService
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.books_schema import *
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.config.database import get_db
from fastapi import Query
from app.config import *

router = APIRouter()

@router.post("/search",response_model=GetBooks)
async def get_book_by_search(payload:BookSearch, db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    return await service.get_book_by_search(payload)

@router.post("")
async def create_books_controller(payload:AddBooks, db:AsyncSession = Depends(get_db),
current_user = Depends(get_current_user)):
    if current_user["role"] == "Admin":
        service = BooksService(db)
        result =  await service.create_books_service(payload)
        return result
    else:
        raise HTTPException(status_code=404,detail="Invalid user")

@router.get("",response_model=List[GetBooks])
async def get_all_books_controller(skip:int = Query(1, ge = 0),limit: int = Query(2, le=20),db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    result =  await service.get_all_books_service()
    return result
@router.get("/books/{id}",response_model=GetBooks)
async def get_books_by_id_controller(id:int,db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    book =  await service.get_book_by_id_service(id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
@router.put("/books/update/{id}")
async def update_book_by_id_controller(id:int, payload:UpdateBooks, db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
     if current_user["role"] == "Admin":
        service = BooksService(db)
        result =  await service.update_book_service(id, payload)
        return result
     else:
        raise HTTPException(status_code=404,detail="Invalid user")

@router.delete("/{id}")
async def delete_blog_by_id_controller(id:int, db:AsyncSession = Depends(get_db),current_user = Depends(get_current_user)):
    if current_user["role"] == "Admin":
        service = BooksService(db)
        result =  await service.delete_book_service(id)
        return result
        
    else:
        raise HTTPException(status_code=404,detail="Invalid user")
