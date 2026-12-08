import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__),"..","database","users.db")


conn = sqlite3.connect(DB_PATH)
rows = conn.execute("SELECT id, name, email FROM users").fetchall()
conn.close()

print(f"{'ID':<4}{'Name':<12}{'Email':<25}")
print("-"*42)

for user_id, name, email in rows:
    print(f"{user_id:<4}{name:<12}{email:<25}")
print(f"\nTotal users: {len(rows)}")