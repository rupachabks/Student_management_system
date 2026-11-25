# SQLite database used to store application data.
import sqlite3

# Create a connection to the database.
conn = sqlite3.connect('database.db')

# Create cursor object for executing SQL commands.
cursor = conn.cursor()

# Create users table used for student account information.
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT,
    name TEXT,
    course TEXT,
    email TEXT,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS support_requests(
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT,
    category TEXT,
    description TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS staff(
    staff_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin (

    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT NOT NULL UNIQUE,

    password TEXT NOT NULL

)
""")

conn.commit()

conn.close()

print("Database Created Successfully")