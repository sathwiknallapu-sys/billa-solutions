import sqlite3

DB_PATH = "database/library.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_member(name, email, phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO members(name,email,phone)
    VALUES(?,?,?)
    """, (
        name,
        email,
        phone
    ))

    conn.commit()
    conn.close()


def get_members():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM members
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_member(member_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM members
    WHERE member_id=?
    """, (member_id,))

    member = cursor.fetchone()

    conn.close()

    return member


def delete_member(member_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM members
    WHERE member_id=?
    """, (member_id,))

    conn.commit()
    conn.close()