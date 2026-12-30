import sqlite3
conn=sqlite3.connect("todo.db")
cursor=conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS lists(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS lists(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    list_id INTEGER,
    title TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
""")

conn.commit()
conn.close()
print("Database created successfully!")
