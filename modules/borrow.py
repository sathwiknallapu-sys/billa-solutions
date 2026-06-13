import sqlite3
from datetime import datetime, timedelta

DB_PATH = "database/library.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def issue_book(member_id, book_id):

    conn = get_connection()
    cursor = conn.cursor()

    issue_date = datetime.now().date()

    due_date = issue_date + timedelta(days=14)

    cursor.execute("""
    INSERT INTO borrow_records
    (
        member_id,
        book_id,
        issue_date,
        due_date,
        status
    )
    VALUES(?,?,?,?,?)
    """,
    (
        member_id,
        book_id,
        issue_date,
        due_date,
        "Borrowed"
    ))

    cursor.execute("""
    UPDATE books
    SET available = available - 1
    WHERE book_id = ?
    """, (book_id,))

    conn.commit()
    conn.close()


def return_book(record_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE borrow_records
    SET return_date=?,
        status='Returned'
    WHERE record_id=?
    """,
    (
        datetime.now().date(),
        record_id
    ))

    conn.commit()
    conn.close()


def get_borrowed_books():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM borrow_records
    """)

    data = cursor.fetchall()

    conn.close()

    return data