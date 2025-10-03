from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend import crud, database

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/")
def read_books(db: Session = Depends(database.get_db)):
    return crud.get_books(db)

@router.get("/{book_id}")
def read_book(book_id: int, db: Session = Depends(database.get_db)):
    return crud.get_book(db, book_id)

@router.post("/")
def create_book(title: str, author: str, year: int, genre: str, db: Session = Depends(database.get_db)):
    return crud.create_book(db, title, author, year, genre)

@router.put("/{book_id}")
def update_book(book_id: int, title: str, author: str, year: int, genre: str, db: Session = Depends(database.get_db)):
    return crud.update_book(db, book_id, title, author, year, genre)

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(database.get_db)):
    return crud.delete_book(db, book_id)
