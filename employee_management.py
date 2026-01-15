import sqlite3

# Connect to SQLite database (creates emp.db if it doesn't exist)
con = sqlite3.connect("emp.db")
cursor = con.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    post TEXT NOT NULL,
    salary INTEGER NOT NULL
)
""")
con.commit()

# Insert sample data if table is empty
cursor.execute("SELECT COUNT(*) FROM employee")
if cursor.fetchone()[0] == 0:
    sample_data = [
        ("Sumit", "Manager", 70000),
        ("Rahul", "Assistant Manager", 40000),
        ("Neha", "Receptionist", 30000),
        ("Manish", "Electrician", 20000),
        ("Parul", "Accountant", 50000)
    ]
    cursor.executemany("INSERT INTO employee (name, post, salary) VALUES (?, ?, ?)", sample_data)
    con.commit()

# Add employee
def add_employee(name, post, salary):
    cursor.execute("INSERT INTO employee (name, post, salary) VALUES (?, ?, ?)", (name, post, salary))
    con.commit()
    print(f"✅ Employee '{name}' added successfully!")

# Remove employee
def remove_employee(emp_id):
    cursor.execute("DELETE FROM employee WHERE id=?", (emp_id,))
    con.commit()
    print(f"🗑️ Employee with ID {emp_id} removed successfully!")

# Promote employee (update salary)
def promote_employee(emp_id, new_salary):
    cursor.execute("UPDATE employee SET salary=? WHERE id=?", (new_salary, emp_id))
    con.commit()
    print(f"⬆️ Employee with ID {emp_id} promoted successfully!")

# Display employees
def display_employees():
    cursor.execute("SELECT * FROM employee")
    rows = cursor.fetchall()
    print("\n📋 Employee Records:")
    print("-" * 50)
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Post: {row[2]}, Salary: {row[3]}")
    print("-" * 50)

# Menu
while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. Remove Employee")
    print("3. Promote Employee")
    print("4. Display Employees")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        post = input("Enter post: ")
        salary = int(input("Enter salary: "))
        add_employee(name, post, salary)

    elif choice == "2":
        emp_id = int(input("Enter employee ID to remove: "))
        remove_employee(emp_id)

    elif choice == "3":
        emp_id = int(input("Enter employee ID to promote: "))
        new_salary = int(input("Enter new salary: "))
        promote_employee(emp_id, new_salary)

    elif choice == "4":
        display_employees()

    elif choice == "5":
        print("Exiting system... 👋")
        break

    else:
        print("❌ Invalid choice! Please try again.")

# Close connection
cursor.close()
con.close()
