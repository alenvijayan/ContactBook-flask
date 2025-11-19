import sqlite3

conn = sqlite3.connect('contacts.db')

conn.execute('''
CREATE TABLE contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT
)
''')

conn.close()
print("Database created.")
