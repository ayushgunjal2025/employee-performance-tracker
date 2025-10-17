# project_manager.py
import sqlite3
from db_connections import get_sql_connection

# ------------------ Add Project ------------------
def add_project(project_name, start_date, end_date=None, status="Planning"):
    """Insert a new project into the Projects table."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO Projects (project_name, start_date, end_date, status)
            VALUES (?, ?, ?, ?)
        """, (project_name, start_date, end_date, status))

        conn.commit()
        print(f"✅ Project '{project_name}' added successfully!")

    except Exception as e:
        print("❌ Error adding project:", e)
    finally:
        conn.close()

# ------------------ Assign Employee to Project ------------------
def assign_employee_to_project(employee_id, project_id, role):
    """Assign an employee to a project."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    try:
        # Ensure employee and project exist
        cursor.execute("SELECT employee_id FROM Employees WHERE employee_id = ?", (employee_id,))
        emp = cursor.fetchone()
        cursor.execute("SELECT project_id FROM Projects WHERE project_id = ?", (project_id,))
        proj = cursor.fetchone()

        if not emp:
            print(f"⚠️ No employee found with ID {employee_id}.")
            return
        if not proj:
            print(f"⚠️ No project found with ID {project_id}.")
            return

        cursor.execute("""
            INSERT INTO EmployeeProjects (employee_id, project_id, role)
            VALUES (?, ?, ?)
        """, (employee_id, project_id, role))

        conn.commit()
        print(f"✅ Employee {employee_id} assigned to Project {project_id} as {role}.")

    except sqlite3.IntegrityError as e:
        print("❌ Integrity error (possible duplicate or FK issue):", e)
    except Exception as e:
        print("❌ Error assigning employee to project:", e)
    finally:
        conn.close()

# ------------------ Get Projects for an Employee ------------------
def get_projects_for_employee(employee_id):
    """Retrieve all projects assigned to a given employee."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT e.first_name, e.last_name, p.project_name, ep.role, ep.assignment_date
        FROM EmployeeProjects ep
        JOIN Employees e ON ep.employee_id = e.employee_id
        JOIN Projects p ON ep.project_id = p.project_id
        WHERE e.employee_id = ?
    """, (employee_id,))

    results = cursor.fetchall()
    conn.close()

    if results:
        print(f"\n📋 Projects for Employee ID {employee_id}:")
        print("-" * 80)
        print("{:<15} {:<20} {:<15} {:<15}".format("Employee", "Project", "Role", "Assigned Date"))
        print("-" * 80)
        for row in results:
            emp_name = f"{row[0]} {row[1]}"
            print("{:<15} {:<20} {:<15} {:<15}".format(emp_name, row[2], row[3], row[4]))
    else:
        print(f"⚠️ No projects found for Employee ID {employee_id}.")
