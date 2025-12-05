# Program #3
# Author: Zepora Lilly
# Date: 12/5/2025
# page 796 in text book

import sqlite3

conn = sqlite3.connect("phonebook.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS phonebook(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT
)
""")

cursor.executemany("""
INSERT INTO phonebook (name, phone, email) 
VALUES (?, ?, ?)
""", [
    ("Selah Lily", "555-5687","selah@example.com"),
    ("Zepora Daniels", "555-1234","zepora@example.com"),
    ("Samuel Fish", "555-8765","samuel@example.com")
])

conn.commit()
conn.close()