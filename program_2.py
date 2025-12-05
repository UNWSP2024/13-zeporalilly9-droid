# Program #2
# Author: Zepora Lilly
# Date 12/5/2025

import sqlite3

conn = sqlite3.connect("cities.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM cities")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
