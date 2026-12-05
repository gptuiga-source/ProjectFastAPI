from fastapi import APIRouter, Depends, HTTPException
from schemas import BookCreate, BookResponse
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import Book


router = APIRouter(
    prefix="/Book",
    tags=['Book']
)


@router.post('/create/', response_model=BookResponse)
def create_user(new_book: BookCreate, db: Session = Depends(get_db)):
    is_title = db.scalar(select(Book).where(new_book.title == Book.title))

    if is_title:
        raise HTTPException(status_code=400, detail='Книга с таким названием уже существует')

    book = Book(**new_book.model_dump())

    db.add(book)
    db.commit()
    db.refresh(book)

    return book


