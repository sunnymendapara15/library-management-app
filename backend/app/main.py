from datetime import datetime
from typing import List

from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, select, selectinload

from .database import engine, get_session, init_db
from .models import Book, BorrowRecord, BorrowStatus, User, UserRole
from .schemas import BookCreate, BookRead, BookUpdate, BorrowCreate, BorrowRead

app = FastAPI(title="Library Management API", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    with Session(engine) as session:
        sample_book = session.exec(select(Book)).first()
        if not sample_book:
            seed_books = [
                {
                    "title": "Clean Code",
                    "author": "Robert C. Martin",
                    "description": "A handbook of agile software craftsmanship.",
                    "total_copies": 3,
                    "available_copies": 3,
                    "published_year": 2008,
                },
                {
                    "title": "The Pragmatic Programmer",
                    "author": "Andrew Hunt and David Thomas",
                    "description": "Tips for pragmatic development across the team.",
                    "total_copies": 2,
                    "available_copies": 2,
                    "published_year": 1999,
                },
                {
                    "title": "Designing Data-Intensive Applications",
                    "author": "Martin Kleppmann",
                    "description": "Patterns for scalable data systems.",
                    "total_copies": 1,
                    "available_copies": 1,
                    "published_year": 2017,
                },
            ]
            for book_data in seed_books:
                session.add(Book(**book_data))
            session.add(User(username="librarian", role=UserRole.admin))
            session.commit()


def build_borrow_read(record: BorrowRecord, session: Session) -> BorrowRead:
    user = record.user or session.get(User, record.user_id)
    return BorrowRead(
        id=record.id,
        book_id=record.book_id,
        user_id=record.user_id,
        borrow_date=record.borrow_date,
        return_date=record.return_date,
        status=record.status,
        username=user.username,
    )


@app.get("/books/", response_model=List[BookRead])
def list_books(*, session: Session = Depends(get_session)) -> List[Book]:
    return session.exec(select(Book)).all()


@app.post("/books/", response_model=BookRead)
def create_book(*, session: Session = Depends(get_session), payload: BookCreate) -> Book:
    book = Book(**payload.dict())
    book.available_copies = payload.total_copies
    return _save_and_refresh(session, book)


@app.put("/books/{book_id}", response_model=BookRead)
def update_book(
    *,
    book_id: int,
    payload: BookUpdate,
    session: Session = Depends(get_session),
) -> Book:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if payload.total_copies is not None:
        delta = payload.total_copies - book.total_copies
        book.available_copies = max(book.available_copies + delta, 0)
        book.total_copies = payload.total_copies
    for attr in ("title", "author", "description", "published_year"):
        value = getattr(payload, attr)
        if value is not None:
            setattr(book, attr, value)
    return _save_and_refresh(session, book)


@app.delete("/books/{book_id}")
def delete_book(*, book_id: int, session: Session = Depends(get_session)) -> dict:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book)
    session.commit()
    return {"message": "Book removed"}


@app.post("/books/{book_id}/borrow", response_model=BorrowRead)
def borrow_book(*, book_id: int, payload: BorrowCreate, session: Session = Depends(get_session)) -> BorrowRead:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.available_copies < 1:
        raise HTTPException(status_code=400, detail="No copies available for borrowing")
    user = session.exec(select(User).where(User.username == payload.username)).first()
    if not user:
        user = User(username=payload.username, role=payload.user_role)
        session.add(user)
        session.commit()
        session.refresh(user)
    book.available_copies -= 1
    record = BorrowRecord(book_id=book.id, user_id=user.id)
    session.add(book)
    session.add(record)
    session.commit()
    session.refresh(record)
    return build_borrow_read(record, session=session)


@app.post("/borrow-records/{record_id}/return", response_model=BorrowRead)
def return_book(*, record_id: int, session: Session = Depends(get_session)) -> BorrowRead:
    record = session.get(BorrowRecord, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Borrow record not found")
    if record.status == BorrowStatus.returned:
        raise HTTPException(status_code=400, detail="Book already returned")
    book = session.get(Book, record.book_id)
    record.status = BorrowStatus.returned
    record.return_date = datetime.utcnow()
    book.available_copies += 1
    session.add(book)
    session.add(record)
    session.commit()
    session.refresh(record)
    return build_borrow_read(record, session=session)


@app.get("/borrow-records", response_model=List[BorrowRead])
def list_borrow_records(*, session: Session = Depends(get_session)) -> List[BorrowRead]:
    records = session.exec(
        select(BorrowRecord).options(selectinload(BorrowRecord.user))
    ).all()
    return [build_borrow_read(rec, session=session) for rec in records]


def _save_and_refresh(session: Session, model: Book) -> Book:
    session.add(model)
    session.commit()
    session.refresh(model)
    return model
