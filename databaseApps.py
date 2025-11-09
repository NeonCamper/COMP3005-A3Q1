import psycopg2

# Database connection
def get_connection():
    return psycopg2.connect(
        dbname="studentdb_demo",
        user="postgres",
        password="Student2000",
        host="localhost",
        port="5432"
    )
    
# Function to retrieve students
def getAllStudents():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students;")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()

# Function to add a new student
def addStudent(first_name, last_name, email, enrollment_date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES (%s, %s, %s, %s);",
        (first_name, last_name, email, enrollment_date)
    )
    conn.commit()
    cur.close()
    conn.close()

# Function to update student email
def updateStudentEmail(student_id, new_email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET email = %s WHERE student_id = %s;",
        (new_email, student_id)
    )
    conn.commit()
    cur.close()
    conn.close()
    
# Function to delete student
def deleteStudent(student_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE student_id = %s;", (student_id,))
    conn.commit()
    cur.close()
    conn.close()
    
if __name__ == "__main__":
    while True:
        print("\n--- Student Database Menu ---")
        print("1. Get all students")
        print("2. Add a student")
        print("3. Update student email")
        print("4. Delete a student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            getAllStudents()

        elif choice == "2":
            first_name = input("First name: ")
            last_name = input("Last name: ")
            email = input("Email: ")
            enrollment_date = input("Enrollment date (YYYY-MM-DD): ")
            addStudent(first_name, last_name, email, enrollment_date)
            print("Student added.")

        elif choice == "3":
            student_id = int(input("Student ID to update: "))
            new_email = input("New email: ")
            updateStudentEmail(student_id, new_email)
            print("Email updated.")

        elif choice == "4":
            student_id = int(input("Student ID to delete: "))
            deleteStudent(student_id)
            print("Student deleted.")

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice, try again.")