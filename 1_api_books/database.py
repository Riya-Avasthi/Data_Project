import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__),"..","database","books.db")

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)

def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        publication_year INTEGER,
        UNIQUE(title, author))
    """)

def insert_books(conn, books):
    conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, publication_year)"
        "VALUES (?,?,?)", books)

def get_all_books(conn):
    return conn.execute("SELECT title, author, publication_year FROM books").fetchall()