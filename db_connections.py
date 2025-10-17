# db_connection.py
import sqlite3
from pymongo import MongoClient
from config import MONGODB_URL, SQLITE_DB_NAME, MONGO_DB_NAME, MONGO_COLLECTION_NAME

# ------------------ SQLite Connection ------------------
def get_sql_connection():
    """Establish a connection to the SQLite database."""
    conn = sqlite3.connect(SQLITE_DB_NAME)
    return conn

def initialize_sql_tables():
    """Create Employees, Projects, and EmployeeProjects tables if they don't exist."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    # Create Employees Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Employees (
        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        hire_date TEXT NOT NULL,
        department TEXT NOT NULL
    );
    """)

    # Create Projects Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Projects (
        project_id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_name TEXT NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT,
        status TEXT DEFAULT 'Planning'
    );
    """)

    # Create EmployeeProjects Table (junction)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS EmployeeProjects (
        assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER NOT NULL,
        project_id INTEGER NOT NULL,
        role TEXT NOT NULL,
        assignment_date TEXT DEFAULT CURRENT_DATE,
        FOREIGN KEY (employee_id) REFERENCES Employees (employee_id),
        FOREIGN KEY (project_id) REFERENCES Projects (project_id)
    );
    """)

    conn.commit()
    conn.close()

# ------------------ MongoDB Connection ------------------
def get_mongo_collection():
    """Connect to MongoDB and return the reviews collection."""
    client = MongoClient(MONGODB_URL)
    db = client[MONGO_DB_NAME]
    collection = db[MONGO_COLLECTION_NAME]
    return collection
