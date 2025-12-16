import sqlite3

conn = sqlite3.connect("market.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS ticks (
        symbol TEXT,
        price REAL,
        qty REAL,
        timestamp INTEGER
    )
""")
conn.commit()
