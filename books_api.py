
import requests
import sqlite3

# Fetch book details from Open Library API
url = "https://openlibrary.org/search.json?q=python&limit=5"

response = requests.get(url, timeout=20)
response.raise_for_status()
data = response.json()

# Connect to SQLite database
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

# Insert book details into database
for book in data["docs"]:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", ["Unknown"])
    author = authors[0] if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute("""
    INSERT INTO books (title, author, publication_year)
    VALUES (?, ?, ?)
    """, (title, author, year))

conn.commit()

# Display stored book details
cursor.execute("SELECT * FROM books")
books = cursor.fetchall()

print("Book Details:")
for book in books:
    print(book)

conn.close()
