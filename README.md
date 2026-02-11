# Smart Library Management System (LUCT)

This project is a **Smart Library desktop application** for **Limkokwing University Central Library**.

It is built with:
- **Python (OOP)** for backend logic
- **PostgreSQL** for persistent data storage
- **PyQt5** for the desktop GUI
- **psycopg2** for real-time database connectivity

## Features

The system manages:
- Authors
- Books
- Members
- Book Clubs
- Loans (issue/return + overdue refresh)

## Project Structure

- `main.py` — app entry point
- `library/config.py` — database configuration from environment variables
- `library/db.py` — psycopg2 database access layer and schema bootstrap
- `library/models.py` — OOP data models
- `library/service.py` — business logic for all modules
- `library/gui.py` — PyQt5 user interface
- `sql/schema.sql` — PostgreSQL schema

## Setup

### 1) Install dependencies

```bash
pip install -r requirements.txt
```

### 2) Create PostgreSQL database

```sql
CREATE DATABASE luct_library;
```

### 3) Configure environment variables

Create a `.env` file in the project root:

```env
DB_NAME=luct_library
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### 4) Run application

```bash
python main.py
```

On first run, the app bootstraps database tables using `sql/schema.sql`.

## Notes

- `books.available_copies` is decremented on loan issue and incremented on return.
- Loan status automatically updates to `OVERDUE` when the due date has passed.
