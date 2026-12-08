import csv
import logging
import os
import re
import sqlite3

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

BASE = os.path.dirname(__file__)
CSV_FILE = os.path.join(BASE, "users.csv")
DB_PATH = os.path.join(BASE, "..","database","users.db")
EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")

def is_valid(name, email):
    return bool(name) and bool(EMAIL_PATTERN.match(email or ""))


def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute("""
        CREATE TABLE IF  NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE) """)

        inserted, skipped_invalid,skipped_duplicate = 0, 0, 0

        with open(CSV_FILE, newline="", encoding="utf8") as f:
            for row in csv.DictReader(f):
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not is_valid(name,email):
                    logging.warning("Invalid row skipped: %s", row)
                    skipped_invalid += 1
                    continue

                cursor = conn.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?,?)",
                    (name, email)
                )

                if cursor.rowcount == 1:
                    inserted += 1
                else:
                    skipped_duplicate += 1

            conn.commit()
            logging.info("Inserted: %d | Invalid: %d | Duplicates: %d", inserted, skipped_invalid, skipped_duplicate)
        
    except Exception as e:
        conn.rollback()
        logging.error("Import failed: %s", e)
    finally:
        conn.close()

if __name__ == "__main__":
    main()