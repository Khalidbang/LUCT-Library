from datetime import date

from library.db import Database
from library.models import Author, Book, BookClub, Loan, Member


class LibraryService:
    def __init__(self, db: Database | None = None) -> None:
        self.db = db or Database()

    def bootstrap(self) -> None:
        self.db.initialize_schema()

    def add_author(self, author: Author) -> None:
        self.db.execute(
            "INSERT INTO authors (full_name, bio) VALUES (%s, %s)",
            (author.full_name, author.bio),
        )

    def list_authors(self) -> list[dict]:
        return self.db.fetch_all("SELECT * FROM authors ORDER BY full_name")

    def add_book(self, book: Book) -> None:
        self.db.execute(
            """
            INSERT INTO books (title, isbn, published_year, total_copies, available_copies, author_id)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (book.title, book.isbn, book.published_year, book.total_copies, book.total_copies, book.author_id),
        )

    def list_books(self) -> list[dict]:
        return self.db.fetch_all(
            """
            SELECT b.book_id, b.title, b.isbn, b.published_year, b.total_copies, b.available_copies,
                   a.full_name AS author
            FROM books b
            JOIN authors a ON a.author_id = b.author_id
            ORDER BY b.title
            """
        )

    def add_member(self, member: Member) -> None:
        self.db.execute(
            "INSERT INTO members (full_name, email, phone) VALUES (%s, %s, %s)",
            (member.full_name, member.email, member.phone),
        )

    def list_members(self) -> list[dict]:
        return self.db.fetch_all("SELECT * FROM members ORDER BY full_name")

    def add_book_club(self, club: BookClub) -> None:
        self.db.execute(
            "INSERT INTO book_clubs (club_name, description, meeting_day) VALUES (%s, %s, %s)",
            (club.club_name, club.description, club.meeting_day),
        )

    def list_book_clubs(self) -> list[dict]:
        return self.db.fetch_all("SELECT * FROM book_clubs ORDER BY club_name")

    def add_member_to_club(self, club_id: int, member_id: int) -> None:
        self.db.execute(
            "INSERT INTO club_memberships (club_id, member_id) VALUES (%s, %s) ON CONFLICT DO NOTHING",
            (club_id, member_id),
        )

    def list_club_memberships(self) -> list[dict]:
        return self.db.fetch_all(
            """
            SELECT cm.membership_id, bc.club_name, m.full_name
            FROM club_memberships cm
            JOIN book_clubs bc ON bc.club_id = cm.club_id
            JOIN members m ON m.member_id = cm.member_id
            ORDER BY bc.club_name, m.full_name
            """
        )

    def issue_loan(self, loan: Loan) -> None:
        book = self.db.fetch_one("SELECT available_copies FROM books WHERE book_id = %s", (loan.book_id,))
        if not book:
            raise ValueError("Book not found.")
        if book["available_copies"] <= 0:
            raise ValueError("No available copies for this book.")

        self.db.execute(
            "INSERT INTO loans (book_id, member_id, due_date) VALUES (%s, %s, %s)",
            (loan.book_id, loan.member_id, loan.due_date),
        )
        self.db.execute(
            "UPDATE books SET available_copies = available_copies - 1 WHERE book_id = %s",
            (loan.book_id,),
        )

    def return_loan(self, loan_id: int) -> None:
        loan = self.db.fetch_one("SELECT book_id FROM loans WHERE loan_id = %s AND status = 'ONGOING'", (loan_id,))
        if not loan:
            raise ValueError("Ongoing loan not found.")

        self.db.execute(
            "UPDATE loans SET status = 'RETURNED', return_date = CURRENT_DATE WHERE loan_id = %s",
            (loan_id,),
        )
        self.db.execute(
            "UPDATE books SET available_copies = available_copies + 1 WHERE book_id = %s",
            (loan["book_id"],),
        )

    def refresh_overdue_loans(self) -> None:
        self.db.execute(
            """
            UPDATE loans
            SET status = 'OVERDUE'
            WHERE status = 'ONGOING' AND due_date < %s
            """,
            (date.today(),),
        )

    def list_loans(self) -> list[dict]:
        return self.db.fetch_all(
            """
            SELECT l.loan_id, b.title AS book, m.full_name AS member, l.loan_date, l.due_date, l.return_date, l.status
            FROM loans l
            JOIN books b ON b.book_id = l.book_id
            JOIN members m ON m.member_id = l.member_id
            ORDER BY l.loan_date DESC
            """
        )
