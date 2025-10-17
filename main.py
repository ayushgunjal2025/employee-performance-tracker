# main.py
from db_connections import initialize_sql_tables
from employee_manager import add_employee, list_all_employees, get_employee_by_id
from project_manager import add_project, assign_employee_to_project, get_projects_for_employee
from performance_reviewer import submit_performance_review, get_performance_reviews_for_employee
from report import reports_menu # NEW: Import the reports menu function

def main():
    print("\n🚀 Employee Performance Tracking System 🚀")
    print("=========================================")
    
    # Initialize database tables
    initialize_sql_tables()

    while True:
        print("""
        ================================
        📋 MAIN MENU
        ================================
        1️⃣  Add Employee
        2️⃣  View Employee by ID
        3️⃣  List All Employees
        4️⃣  Add Project
        5️⃣  Assign Employee to Project
        6️⃣  View Employee Projects
        7️⃣  Submit Performance Review
        8️⃣  View Employee Performance Reviews
        9️⃣  Generate Reports
        🔟  Exit
        """)

        choice = input("Enter your choice (1-10): ")

        if choice == "1":
            first_name = input("Enter First Name: ")
            last_name = input("Enter Last Name: ")
            email = input("Enter Email: ")
            hire_date = input("Enter Hire Date (YYYY-MM-DD): ")
            department = input("Enter Department: ")
            add_employee(first_name, last_name, email, hire_date, department)

        elif choice == "2":
            emp_id = int(input("Enter Employee ID: "))
            get_employee_by_id(emp_id)

        elif choice == "3":
            list_all_employees()

        elif choice == "4":
            project_name = input("Enter Project Name: ")
            start_date = input("Enter Start Date (YYYY-MM-DD): ")
            end_date = input("Enter End Date (YYYY-MM-DD or leave blank): ") or None
            status = input("Enter Status (default 'Planning'): ") or "Planning"
            add_project(project_name, start_date, end_date, status)

        elif choice == "5":
            emp_id = int(input("Enter Employee ID: "))
            proj_id = int(input("Enter Project ID: "))
            role = input("Enter Role: ")
            assign_employee_to_project(emp_id, proj_id, role)

        elif choice == "6":
            emp_id = int(input("Enter Employee ID: "))
            get_projects_for_employee(emp_id)

        elif choice == "7":
            emp_id = int(input("Enter Employee ID: "))
            reviewer = input("Enter Reviewer Name: ")
            rating = float(input("Enter Overall Rating (0-5): "))
            strengths = input("Enter Strengths: ")
            improvements = input("Enter Areas for Improvement: ")
            comments = input("Enter Comments: ")
            goals = input("Enter Goals for Next Period: ")
            submit_performance_review(emp_id, reviewer, rating, strengths, improvements, comments, goals)

        elif choice == "8":
            emp_id = int(input("Enter Employee ID: "))
            get_performance_reviews_for_employee(emp_id)
            
        elif choice == "9": 
            reports_menu()

        elif choice == "10": 
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select a number between 1 and 10.")

if __name__ == "__main__":
    main()