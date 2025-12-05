# Program #1
# Author: Zepora Lilly
# Date: 12/5/2025
# page 796 in text book

import sqlite3

# Connect to the SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect("cities.db")
cursor = conn.cursor()

# Create the Cities table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cities (
    CityID INTEGER PRIMARY KEY,
    CityName Text,
    Population REAL
)
""")

# Insert sample data (optional):
cursor.executemany("""
INSERT INTO Cities (CityName, Population) VALUES (?, ?)
""", [
    ("New York", 8419600),
    ("Minneapolis", 429606.0),
    ("Chicago", 2716000)
])

conn.commit()
conn.close()