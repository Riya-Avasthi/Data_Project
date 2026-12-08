from database import get_connection, get_all_books

conn = get_connection()
books = get_all_books(conn)
conn.close()

print(f"{'Title':<45}{'Author':<25}{'Year':<6}")
print("-" * 78)
for title,author,year in books:
    print(f"{title[:44]:<45}{author[:24]:<25}{year or 'N/A':<6}")