import sqlite3

conn = sqlite3.connect("database/library.db")
cursor = conn.cursor()

books = [
    ("Python Basics","John Smith","Programming",10,10),
    ("Machine Learning","Andrew Ng","AI",5,5),
    ("Deep Learning","Ian Goodfellow","AI",4,4),
    ("Database Systems","Elmasri","Database",6,6),
    ("Data Structures","Mark Allen","Computer Science",8,8),
    ("Operating Systems","Galvin","Computer Science",5,5),
    ("Computer Networks","Tanenbaum","Networking",7,7),
    ("Artificial Intelligence","Russell","AI",4,4),
    ("Java Programming","James Gosling","Programming",9,9),
    ("C Programming","Dennis Ritchie","Programming",10,10)
]

members = [
    ("Rahul","rahul@gmail.com","9999999991"),
    ("Priya","priya@gmail.com","9999999992"),
    ("Arjun","arjun@gmail.com","9999999993"),
    ("Sneha","sneha@gmail.com","9999999994"),
    ("Kiran","kiran@gmail.com","9999999995")
]

cursor.executemany("""
INSERT INTO books
(title,author,category,quantity,available)
VALUES(?,?,?,?,?)
""", books)

cursor.executemany("""
INSERT INTO members
(name,email,phone)
VALUES(?,?,?)
""", members)

conn.commit()

print("Sample Data Inserted Successfully")

conn.close()