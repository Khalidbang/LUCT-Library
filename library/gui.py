from datetime import date

from PyQt5.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from library.models import Author, Book, BookClub, Loan, Member
from library.service import LibraryService


class SmartLibraryWindow(QMainWindow):
    def __init__(self, service: LibraryService):
        super().__init__()
        self.service = service
        self.setWindowTitle("Smart Library - Limkokwing University Central")
        self.resize(980, 720)

        tabs = QTabWidget()
        tabs.addTab(self._authors_tab(), "Authors")
        tabs.addTab(self._books_tab(), "Books")
        tabs.addTab(self._members_tab(), "Members")
        tabs.addTab(self._clubs_tab(), "Book Clubs")
        tabs.addTab(self._loans_tab(), "Loans")
        self.setCentralWidget(tabs)

    def _authors_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        form = QFormLayout()
        self.author_name = QLineEdit()
        self.author_bio = QLineEdit()
        form.addRow("Full name", self.author_name)
        form.addRow("Bio", self.author_bio)

        btn_add = QPushButton("Add Author")
        btn_add.clicked.connect(self.add_author)
        btn_refresh = QPushButton("Refresh")
        btn_refresh.clicked.connect(self.refresh_authors)

        self.authors_output = QTextEdit()
        self.authors_output.setReadOnly(True)

        layout.addLayout(form)
        row = QHBoxLayout()
        row.addWidget(btn_add)
        row.addWidget(btn_refresh)
        layout.addLayout(row)
        layout.addWidget(self.authors_output)
        self.refresh_authors()
        return tab

    def _books_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        form = QFormLayout()
        self.book_title = QLineEdit()
        self.book_isbn = QLineEdit()
        self.book_year = QSpinBox()
        self.book_year.setRange(1000, 3000)
        self.book_copies = QSpinBox()
        self.book_copies.setRange(1, 1000)
        self.book_author_id = QSpinBox()
        self.book_author_id.setRange(1, 100000)

        form.addRow("Title", self.book_title)
        form.addRow("ISBN", self.book_isbn)
        form.addRow("Published year", self.book_year)
        form.addRow("Total copies", self.book_copies)
        form.addRow("Author ID", self.book_author_id)

        btn_add = QPushButton("Add Book")
        btn_add.clicked.connect(self.add_book)
        btn_refresh = QPushButton("Refresh")
        btn_refresh.clicked.connect(self.refresh_books)

        self.books_output = QTextEdit()
        self.books_output.setReadOnly(True)

        layout.addLayout(form)
        row = QHBoxLayout()
        row.addWidget(btn_add)
        row.addWidget(btn_refresh)
        layout.addLayout(row)
        layout.addWidget(QLabel("Tip: Add an author first, then use the corresponding Author ID."))
        layout.addWidget(self.books_output)
        self.refresh_books()
        return tab

    def _members_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        form = QFormLayout()
        self.member_name = QLineEdit()
        self.member_email = QLineEdit()
        self.member_phone = QLineEdit()
        form.addRow("Full name", self.member_name)
        form.addRow("Email", self.member_email)
        form.addRow("Phone", self.member_phone)

        btn_add = QPushButton("Add Member")
        btn_add.clicked.connect(self.add_member)
        btn_refresh = QPushButton("Refresh")
        btn_refresh.clicked.connect(self.refresh_members)

        self.members_output = QTextEdit()
        self.members_output.setReadOnly(True)

        layout.addLayout(form)
        row = QHBoxLayout()
        row.addWidget(btn_add)
        row.addWidget(btn_refresh)
        layout.addLayout(row)
        layout.addWidget(self.members_output)
        self.refresh_members()
        return tab

    def _clubs_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)

        form = QFormLayout()
        self.club_name = QLineEdit()
        self.club_description = QLineEdit()
        self.club_day = QLineEdit()
        form.addRow("Club name", self.club_name)
        form.addRow("Description", self.club_description)
        form.addRow("Meeting day", self.club_day)

        membership_form = QFormLayout()
        self.membership_club_id = QSpinBox()
        self.membership_club_id.setRange(1, 100000)
        self.membership_member_id = QSpinBox()
        self.membership_member_id.setRange(1, 100000)
        membership_form.addRow("Club ID", self.membership_club_id)
        membership_form.addRow("Member ID", self.membership_member_id)

        btn_add_club = QPushButton("Add Book Club")
        btn_add_club.clicked.connect(self.add_club)
        btn_add_member = QPushButton("Add Member to Club")
        btn_add_member.clicked.connect(self.add_member_to_club)
        btn_refresh = QPushButton("Refresh")
        btn_refresh.clicked.connect(self.refresh_clubs)

        self.clubs_output = QTextEdit()
        self.clubs_output.setReadOnly(True)

        layout.addLayout(form)
        layout.addWidget(btn_add_club)
        layout.addLayout(membership_form)
        row = QHBoxLayout()
        row.addWidget(btn_add_member)
        row.addWidget(btn_refresh)
        layout.addLayout(row)
        layout.addWidget(self.clubs_output)
        self.refresh_clubs()
        return tab

    def _loans_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)

        issue_form = QFormLayout()
        self.loan_book_id = QSpinBox()
        self.loan_book_id.setRange(1, 100000)
        self.loan_member_id = QSpinBox()
        self.loan_member_id.setRange(1, 100000)
        self.loan_due_date = QLineEdit()
        self.loan_due_date.setText(date.today().isoformat())

        issue_form.addRow("Book ID", self.loan_book_id)
        issue_form.addRow("Member ID", self.loan_member_id)
        issue_form.addRow("Due date (YYYY-MM-DD)", self.loan_due_date)

        return_form = QFormLayout()
        self.return_loan_id = QSpinBox()
        self.return_loan_id.setRange(1, 100000)
        return_form.addRow("Loan ID", self.return_loan_id)

        btn_issue = QPushButton("Issue Loan")
        btn_issue.clicked.connect(self.issue_loan)
        btn_return = QPushButton("Return Loan")
        btn_return.clicked.connect(self.return_loan)
        btn_refresh = QPushButton("Refresh")
        btn_refresh.clicked.connect(self.refresh_loans)

        self.loans_output = QTextEdit()
        self.loans_output.setReadOnly(True)

        layout.addLayout(issue_form)
        layout.addWidget(btn_issue)
        layout.addLayout(return_form)
        row = QHBoxLayout()
        row.addWidget(btn_return)
        row.addWidget(btn_refresh)
        layout.addLayout(row)
        layout.addWidget(self.loans_output)
        self.refresh_loans()
        return tab

    def _with_error_dialog(self, callback):
        try:
            callback()
        except Exception as error:  # noqa: BLE001
            QMessageBox.critical(self, "Error", str(error))

    def add_author(self) -> None:
        self._with_error_dialog(
            lambda: self.service.add_author(Author(full_name=self.author_name.text(), bio=self.author_bio.text()))
        )
        self.refresh_authors()

    def refresh_authors(self) -> None:
        rows = self.service.list_authors()
        self.authors_output.setText("\n".join([f"#{r['author_id']} - {r['full_name']} | {r['bio']}" for r in rows]))

    def add_book(self) -> None:
        self._with_error_dialog(
            lambda: self.service.add_book(
                Book(
                    title=self.book_title.text(),
                    isbn=self.book_isbn.text(),
                    published_year=self.book_year.value(),
                    total_copies=self.book_copies.value(),
                    author_id=self.book_author_id.value(),
                )
            )
        )
        self.refresh_books()

    def refresh_books(self) -> None:
        rows = self.service.list_books()
        self.books_output.setText(
            "\n".join(
                [
                    f"#{r['book_id']} - {r['title']} ({r['isbn']}) Author: {r['author']}"
                    f" | Available {r['available_copies']}/{r['total_copies']}"
                    for r in rows
                ]
            )
        )

    def add_member(self) -> None:
        self._with_error_dialog(
            lambda: self.service.add_member(
                Member(full_name=self.member_name.text(), email=self.member_email.text(), phone=self.member_phone.text())
            )
        )
        self.refresh_members()

    def refresh_members(self) -> None:
        rows = self.service.list_members()
        self.members_output.setText("\n".join([f"#{r['member_id']} - {r['full_name']} | {r['email']}" for r in rows]))

    def add_club(self) -> None:
        self._with_error_dialog(
            lambda: self.service.add_book_club(
                BookClub(
                    club_name=self.club_name.text(),
                    description=self.club_description.text(),
                    meeting_day=self.club_day.text(),
                )
            )
        )
        self.refresh_clubs()

    def add_member_to_club(self) -> None:
        self._with_error_dialog(
            lambda: self.service.add_member_to_club(self.membership_club_id.value(), self.membership_member_id.value())
        )
        self.refresh_clubs()

    def refresh_clubs(self) -> None:
        clubs = self.service.list_book_clubs()
        members = self.service.list_club_memberships()
        club_text = [f"#{r['club_id']} - {r['club_name']} ({r['meeting_day']})" for r in clubs]
        membership_text = [f"{r['club_name']} -> {r['full_name']}" for r in members]
        self.clubs_output.setText(
            "Book Clubs:\n" + "\n".join(club_text) + "\n\nMembers:\n" + "\n".join(membership_text)
        )

    def issue_loan(self) -> None:
        def _issue():
            due_date = date.fromisoformat(self.loan_due_date.text().strip())
            self.service.issue_loan(
                Loan(book_id=self.loan_book_id.value(), member_id=self.loan_member_id.value(), due_date=due_date)
            )

        self._with_error_dialog(_issue)
        self.refresh_loans()

    def return_loan(self) -> None:
        self._with_error_dialog(lambda: self.service.return_loan(self.return_loan_id.value()))
        self.refresh_loans()

    def refresh_loans(self) -> None:
        self.service.refresh_overdue_loans()
        rows = self.service.list_loans()
        self.loans_output.setText(
            "\n".join(
                [
                    f"#{r['loan_id']} - {r['book']} | {r['member']} | due {r['due_date']} | status {r['status']}"
                    for r in rows
                ]
            )
        )


def run_app() -> None:
    service = LibraryService()
    service.bootstrap()

    app = QApplication([])
    window = SmartLibraryWindow(service)
    window.show()
    app.exec_()
