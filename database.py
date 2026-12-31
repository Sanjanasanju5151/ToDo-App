
import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    list_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    FOREIGN KEY (list_id) REFERENCES lists(id)
)
""")

conn.commit()
conn.close()

print("Tasks table created successfully!")

#checkbox part

import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(tasks)")
columns = [column[1] for column in cursor.fetchall()]

if "completed" not in columns:
    cursor.execute(
        "ALTER TABLE tasks ADD COLUMN completed INTEGER DEFAULT 0"
    )

conn.commit()
conn.close()

print("Task completion column added successfully!")

import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(tasks)")
columns = [column[1] for column in cursor.fetchall()]

if "due_date" not in columns:
    cursor.execute("ALTER TABLE tasks ADD COLUMN due_date TEXT")

conn.commit()
conn.close()

print("Due date column added successfully!")