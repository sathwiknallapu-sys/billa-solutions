import sqlite3

DB_PATH = "database/library.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_book(title, author, category, quantity):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO books
    (title,author,category,quantity,available)
    VALUES(?,?,?,?,?)
    """,
    (
        title,
        author,
        category,
        quantity,
        quantity
    ))

    conn.commit()
    conn.close()


def get_books():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM books
    """)

    books = cursor.fetchall()

    conn.close()

    return books


def search_books(keyword):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM books
    WHERE title LIKE ?
       OR author LIKE ?
       OR category LIKE ?
    """,
    (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    ))

    result = cursor.fetchall()

    conn.close()

    return result