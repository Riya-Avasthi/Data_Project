import requests
from database import get_connection, create_table, insert_books
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

URL = "https://openlibrary.org/search.json?q=python&limit=10"

def fetch_books():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    books = []

    for doc in response.json().get("docs", []):
        title = doc.get("title")
        if not title:
            continue
        author = (doc.get("author_name") or ["Unknown"])[0]
        books.append((title, author, doc.get("first_publish_year")))
    return books

if __name__ == "__main__":
    conn = get_connection()

    try:
        create_table(conn)
        books = fetch_books()
        logging.info("Fetched %d books from API", len(books))
        insert_books(conn,books)
        conn.commit()
        logging.info("Saved to database")
    except requests.RequestException as e:
        logging.error("API falied: %s", e)
    except Exception as e:
        conn.rollback()
        logging.error("Database error : %s", e)
    finally:
        conn.close()