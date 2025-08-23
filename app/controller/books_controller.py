from app.services.books_services import BooksService
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.books_schema import *
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.config.database import get_db

router = APIRouter()

@router.post("")
async def create_books_controller(payload:AddBooks, db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    return await service.create_books_service(payload)

@router.get("",response_model=List[GetBooks])
async def get_all_books_controller(db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    return await service.get_all_books_service()

@router.get("/books/{id}",response_model=GetBooks)
async def get_books_by_id_controller(id:int,db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    book =  await service.get_book_by_id_service(id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.put("/books/update/{id}")
async def update_blog_by_id_controller(id:int, payload:UpdateBooks, db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    return await service.update_book_service(id, payload)

@router.delete("/{id}")
async def delete_blog_by_id_controller(id:int, db:AsyncSession = Depends(get_db)):
    service = BooksService(db)
    return await service.delete_book_service(id)
    return True
