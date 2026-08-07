from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.book_schema import BookCreateSchema, BookResponseSchema
from services import book_service

router = APIRouter()


@router.post(
    "/api/v1/books",
    response_model=BookResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def create_book_endpoint(book_in: BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(db=db, book_in=book_in)
