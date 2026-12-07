import sqlite3
from pathlib import Path

DB = Path(__file__).with_name("library.db")

class Library:
    def __init__(self, db_path=DB):
        self.db_path = str(db_path)
        self.create_tables()

    def connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def create_tables(self):
        with self.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS books(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    copies INTEGER NOT NULL CHECK(copies >= 0)
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS issues(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL REFERENCES books(id),
                    student_name TEXT NOT NULL,
                    issue_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    returned INTEGER NOT NULL DEFAULT 0 CHECK(returned IN (0,1))
                )
            """)

    def add_book(self, title, author, copies):
        with self.connect() as conn:
            cur = conn.execute(
                "INSERT INTO books(title, author, copies) VALUES(?, ?, ?)",
                (title, author, copies),
            )
            return cur.lastrowid

    def issue_book(self, book_id, student_name):
        with self.connect() as conn:
            conn.execute("BEGIN")
            book = conn.execute(
                "SELECT copies, title FROM books WHERE id = ?", (book_id,)
            ).fetchone()
            if book is None:
                raise ValueError("Book not found")
            if book["copies"] == 0:
                print(f"Not available: {book['title']}")
                return None
            conn.execute(
                "UPDATE books SET copies = copies - 1 WHERE id = ?", (book_id,)
            )
            cur = conn.execute(
                "INSERT INTO issues(book_id, student_name) VALUES(?, ?)",
                (book_id, student_name),
            )
            issue_id = cur.lastrowid
            print("Issue ID:", issue_id)
            return issue_id

    def return_book(self, issue_id):
        with self.connect() as conn:
            conn.execute("BEGIN")
            issue = conn.execute(
                "SELECT book_id, returned FROM issues WHERE id = ?", (issue_id,)
            ).fetchone()
            if issue is None or issue["returned"] == 1:
                print("Invalid or already returned issue")
                return False
            conn.execute("UPDATE issues SET returned = 1 WHERE id = ?", (issue_id,))
            conn.execute(
                "UPDATE books SET copies = copies + 1 WHERE id = ?",
                (issue["book_id"],),
            )
            return True

    def report(self):
        with self.connect() as conn:
            books = conn.execute(
                "SELECT title, copies FROM books ORDER BY id"
            ).fetchall()
            active = conn.execute("""
                SELECT b.title, i.student_name
                FROM issues AS i JOIN books AS b ON b.id = i.book_id
                WHERE i.returned = 0
                ORDER BY i.id
            """).fetchall()
        return {
            "books": [dict(row) for row in books],
            "active_issues": [dict(row) for row in active],
        }
