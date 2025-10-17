# employee_manager.py
import sqlite3
from db_connections import get_sql_connection

# ------------------ Add Employee ------------------
def add_employee(first_name, last_name, email, hire_date, department):
    """Insert a new employee into the Employees table."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO Employees (first_name, last_name, email, hire_date, department)
            VALUES (?, ?, ?, ?, ?)
        """, (first_name, last_name, email, hire_date, department))

        conn.commit()
        print(f"Employee {first_name} {last_name} added successfully!")

    except sqlite3.IntegrityError:
        print(" Error: An employee with this email already exists.")
    except Exception as e:
        print("Error inserting employee:", e)
    finally:
        conn.close()

# ------------------ Get Employee by ID ------------------
def get_employee_by_id(employee_id):
    """Fetch employee details by their ID."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employee_id, first_name, last_name, email, hire_date, department
        FROM Employees WHERE employee_id = ?
    """, (employee_id,))

    employee = cursor.fetchone()
    conn.close()

    if employee:
        print(f"🧾 Employee Details: ID={employee[0]}, Name={employee[1]} {employee[2]}, Email={employee[3]}, Hire Date={employee[4]}, Department={employee[5]}")
    else:
        print("⚠️ No employee found with that ID.")

# ------------------ List All Employees ------------------
def list_all_employees():
    """Display all employees in the database."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employee_id, first_name, last_name, email, hire_date, department
        FROM Employees
    """)

    employees = cursor.fetchall()
    conn.close()

    if employees:
        print("\n📋 All Employees:")
        print("-" * 70)
        print("{:<5} {:<12} {:<12} {:<25} {:<12} {:<10}".format(
            "ID", "First Name", "Last Name", "Email", "Hire Date", "Department"
        ))
        print("-" * 70)
        for emp in employees:
            print("{:<5} {:<12} {:<12} {:<25} {:<12} {:<10}".format(*emp))
    else:
        print("⚠️ No employees found in the database.")
