import sqlite3
import pandas as pd

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    maths INTEGER,
    science INTEGER,
    english INTEGER
)
""")

cursor.execute("DELETE FROM students")

students = [
    (1, "Arshad", 85, 90, 88),
    (2, "Ayaan", 78, 82, 80),
    (3, "Sara", 92, 95, 94)
]

cursor.executemany(
    "INSERT INTO students VALUES (?, ?, ?, ?, ?)", students
)

conn.commit()

df = pd.read_sql("SELECT * FROM students", conn)
print(df)

conn.close()
