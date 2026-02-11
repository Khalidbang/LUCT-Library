from dataclasses import dataclass
from datetime import date


@dataclass
class Author:
    full_name: str
    bio: str = ""


@dataclass
class Book:
    title: str
    isbn: str
    published_year: int
    total_copies: int
    author_id: int


@dataclass
class Member:
    full_name: str
    email: str
    phone: str = ""


@dataclass
class BookClub:
    club_name: str
    description: str = ""
    meeting_day: str = ""


@dataclass
class Loan:
    book_id: int
    member_id: int
    due_date: date
