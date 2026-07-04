import sqlite3

DB_NAME= "url_shortener.db"

def get_connection():
    conn =sqlite3.connect(DB_NAME)
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urls(
            short_code TEXT PRIMARY KEY,
            original_url TEXT NOT NULL)
        """)
    conn.commit()
    conn.close()
if __name__ == "__main__":
    create_table()
    print("Table created successfully!")
