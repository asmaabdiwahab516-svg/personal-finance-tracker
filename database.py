import sqlite3
connection = sqlite3.connect("finance.db", check_same_thread=False)
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 type TEXT,
 category TEXT,
 description TEXT,
 amount REAL
)
""")
connection.commit()

