import sqlite3

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create student table
cursor.execute(""" 
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT,
    marks REAL
)
""")

conn.commit()

# 1. Add Student Function
def add_student():
    print("\n--- Add New Student ---")

    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter age: "))
        course = input("Enter Course:")
        marks = float(input("Enter Marks:"))

        cursor.execute(
            "INSERT INTO students (id, name, age, course, marks) VALUES(?,?,?,?,?)",
            (student_id, name, age, course, marks)
        )        

        conn.commit()
        print("Student Added Successfully!")

    except ValueError:
        print("Please Enter valid numeric values for ID, age, and marks.")

    except sqlite3.IntegrityError:
        print("This Student ID already exists!")

# 2. View Students
def view_students():
    print("\n ---All Student Records---")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        for students in records:
            print(students)
    else:
        print("No Student Records Found!!")

# 3. Search Student
def search_student():
    print("\n ---Search Student---")

    try:
        student_id = int(input("Enter Student ID:"))

        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,) )
        student = cursor.fetchone()

        if student:
            print("Student Found:",student)
        else:
            print("Student Not Found!")
    except ValueError:
        print("Please enter a valid Student ID.")

#4.Update Student
def update_student():
    print("\n ---Update Student Details---")

    try:
        student_id = int(input("Enter Student ID:"))

        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,) )
        student = cursor.fetchone()

        if student:
            print("Current Details:", student)

            name = input("Enter new Name:")
            age = int(input("Enter new Age:"))
            course = input("Enter new Course:")
            marks = float(input("Enter new Marks:"))

            cursor.execute("""
                UPDATE students
                SET name  = ?, age = ?, course=?, marks = ?
                 WHERE id = ?
                   """,(name, age, course, marks, student_id))

            conn.commit()
            print("Student Details Updated Successfully!")
        else:
            print("Student Not Found!")

    except ValueError:
        print("Please enter valid numeric values.")

# 5.Delete Student
def delete_student():
    print("\n ---Delete Student---")

    try:
        student_id = int(input("Enter Student ID:"))

        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()

        if student :
            print("Stdeunt Details:",student)

            confirm = input("Are you sure? (yes/no):").lower()

            if confirm == "yes":
                cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
                conn.commit()
                print("Student Deleted Successfully!")

            else:
                print("Deletion Cancelled!")

        else:
            print("Student Not Found!")
    
    except ValueError:
        print("Please enter a valid Student ID:")

#Main Menu
try:
    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice:")

        if choice == "1":
            add_student()
        
        elif choice == "2":
            view_students()

        elif choice =="3":
            search_student()
        
        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid Choice! Please try again.")

finally:
    conn.close()
