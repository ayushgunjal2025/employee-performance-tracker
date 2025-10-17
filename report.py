# report.py
import sqlite3
from db_connections import get_sql_connection, get_mongo_collection

# ------------------ Report 1: Employee Project Summary ------------------
def employee_project_summary_report():
    """Generates a report showing employees and the projects they are assigned to."""
    conn = get_sql_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT 
                e.employee_id,
                e.first_name,
                e.last_name,
                p.project_name,
                ep.role,
                p.status
            FROM Employees e
            LEFT JOIN EmployeeProjects ep ON e.employee_id = ep.employee_id
            LEFT JOIN Projects p ON ep.project_id = p.project_id
            ORDER BY e.employee_id, p.project_name
        """)

        results = cursor.fetchall()
        conn.close()

        if results:
            print("\n📊 Employee Project Summary Report 📊")
            print("=" * 100)
            print("{:<5} {:<15} {:<15} {:<25} {:<15} {:<15}".format(
                "ID", "First Name", "Last Name", "Project Name", "Role", "Project Status"
            ))
            print("-" * 100)
            
            current_employee_id = None
            for row in results:
                emp_id, first, last, project, role, status = row
                
                # Only print employee details on the first row for that employee
                if emp_id != current_employee_id:
                    print("{:<5} {:<15} {:<15} {:<25} {:<15} {:<15}".format(
                        emp_id, first, last, project or "N/A", role or "N/A", status or "N/A"
                    ))
                    current_employee_id = emp_id
                else:
                    # For subsequent projects, leave employee columns blank for readability
                    print("{:<5} {:<15} {:<15} {:<25} {:<15} {:<15}".format(
                        "", "", "", project or "N/A", role or "N/A", status or "N/A"
                    ))
            
            print("=" * 100)
        else:
            print("⚠️ No employee or project data available to generate the summary report.")

    except Exception as e:
        print("❌ Error generating employee project summary report:", e)
    finally:
        if conn:
            conn.close()

# ------------------ Report 2: Low-Rated Performance Reviews ------------------
def low_rated_reviews_report(min_rating=0.0, max_rating=2.5):
    """Generates a report for performance reviews with a rating below or equal to a threshold (default 2.5)."""
    collection = get_mongo_collection()
    
    # Fetch reviews within the low-rated range
    reviews = list(collection.find({
        "overall_rating": {"$gte": min_rating, "$lte": max_rating}
    }).sort("review_date", -1))

    if reviews:
        print(f"\n🚨 Low-Rated Performance Reviews Report (Rating <= {max_rating}) 🚨")
        print("=" * 80)
        
        # We need employee names from SQLite to make the report meaningful
        conn = get_sql_connection()
        cursor = conn.cursor()
        
        for r in reviews:
            emp_id = r.get('employee_id')
            
            # Fetch employee name
            cursor.execute("SELECT first_name, last_name FROM Employees WHERE employee_id = ?", (emp_id,))
            employee = cursor.fetchone()
            
            emp_name = f"{employee[0]} {employee[1]}" if employee else "Unknown Employee"
            
            print(f"Employee: {emp_name} (ID: {emp_id})")
            print(f"Review Date: {r.get('review_date')} | Reviewer: {r.get('reviewer_name')}")
            print(f"Rating: {r.get('overall_rating')}")
            print(f"Improvements: {r.get('areas_for_improvement')}")
            print("-" * 80)
            
        if conn:
            conn.close()
    else:
        print(f"🎉 No performance reviews found with a rating of {max_rating} or lower.")

# ------------------ Main Report Menu ------------------
def reports_menu():
    """Menu to select which report to run."""
    while True:
        print("""
        ================================
        📈 REPORTS MENU
        ================================
        1️⃣  Employee Project Summary
        2️⃣  Low-Rated Performance Reviews (<= 2.5)
        ⬅️  Return to Main Menu
        """)
        
        report_choice = input("Enter your report choice (1, 2, or 'return'): ").lower()
        
        if report_choice == "1":
            employee_project_summary_report()
        elif report_choice == "2":
            low_rated_reviews_report()
        elif report_choice == "return":
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, or 'return'.")