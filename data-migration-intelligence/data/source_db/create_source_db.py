import sqlite3

conn = sqlite3.connect("source.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    fname TEXT,
    lname TEXT,
    email TEXT,
    dob DATE
)
""")

cursor.execute("""
INSERT INTO users (fname, lname, email, dob)
VALUES
('John', 'Doe', 'john@example.com', '1995-05-12'),
('Jane', 'Smith', 'jane@example.com', '1998-08-21')
""")

conn.commit()
conn.close()

print("✅ source.db created with users table")
