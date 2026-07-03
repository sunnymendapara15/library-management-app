from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel


class UserRole(str, Enum):
    admin = "admin"
    member = "member"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    role: UserRole = Field(default=UserRole.member)
    borrow_records: List["BorrowRecord"] = Relationship(back_populates="user")


class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    author: str
    description: Optional[str] = None
    total_copies: int = Field(default=1, ge=1)
    available_copies: int = Field(default=1, ge=0)
    published_year: Optional[int] = None
    borrow_records: List["BorrowRecord"] = Relationship(back_populates="book")


class BorrowStatus(str, Enum):
    borrowed = "borrowed"
    returned = "returned"


class BorrowRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id")
    user_id: int = Field(foreign_key="user.id")
    borrow_date: datetime = Field(default_factory=datetime.utcnow)
    return_date: Optional[datetime] = None
    status: BorrowStatus = Field(default=BorrowStatus.borrowed)
    book: Optional[Book] = Relationship(back_populates="borrow_records")
    user: Optional[User] = Relationship(back_populates="borrow_records")
