import csv
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    UserID INTEGER PRIMARY KEY,
    Name TEXT,
    Email TEXT,
    Age INTEGER,
    City TEXT
)
""")

# Read CSV file and insert data into database
with open("user_data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT OR REPLACE INTO users
        (UserID, Name, Email, Age, City)
        VALUES (?, ?, ?, ?, ?)
        """, (
            int(row["UserID"]),
            row["Name"],
            row["Email"],
            int(row["Age"]),
            row["City"]
        ))

conn.commit()

# Display stored user information
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("User Details Stored in SQLite:")
for user in users:
    print(user)

conn.close()