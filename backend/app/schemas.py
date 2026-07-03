from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from .models import BorrowStatus, UserRole


class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    total_copies: int = Field(default=1, ge=1)
    published_year: Optional[int] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    description: Optional[str] = None
    total_copies: Optional[int] = Field(None, ge=1)
    published_year: Optional[int] = None


class BookRead(BookBase):
    id: int
    available_copies: int

    class Config:
        orm_mode = True


class BorrowCreate(BaseModel):
    username: str
    user_role: Optional[UserRole] = UserRole.member


class BorrowRead(BaseModel):
    id: int
    book_id: int
    user_id: int
    borrow_date: datetime
    return_date: Optional[datetime] = None
    status: BorrowStatus
    username: str

    class Config:
        orm_mode = True
