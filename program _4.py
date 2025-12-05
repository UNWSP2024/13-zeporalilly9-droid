# Program #
# Author: Zepora Lilly
# Date: 12/5/2025

import sqlite3
def read_phonebook():
    conn = sqlite3.connect("phonebook.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM phonebook")
    for row in cursor.fetchall():
        print(row)
    conn.close()

def update_phonebook(id, new_phone):
    conn = sqlite3.connect("phonebook.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE phonebook SET phone = ? WHERE id = ?", (new_phone, id))
    conn.commit()
    conn.close()

def delete_phonebook(id):
    conn = sqlite3.connect("phonebook.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM phonebook WHERE id = ?", (id,))
    conn.commit()
    conn.close()

# Example usage:
read_phonebook()
# Show all entries
update_phonebook(1, "555-9999")
# Update Sela's phone
delete_phonebook(2)
# Delete Zepora's entry
read_phonebook()
# Show updated entries