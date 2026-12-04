
# ==========================================
#       STUDENT MANAGEMENT SYSTEM
#       Created by: Lalitha
# ==========================================

students = {}

def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    department = input("Enter Department: ")
    email = input("Enter Email: ")

    students[student_id] = {
        "Name": name,
        "Age": age,
        "Department": department,
        "Email": email
    }

    print("\nStudent added successfully!")


def view_students():
    print("\n--- STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    for student_id, details in students.items():
        print("\nStudent ID:", student_id)
        print("Name:", details["Name"])
        print("Age:", details["Age"])
        print("Department:", details["Department"])
        print("Email:", details["Email"])


def search_student():
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("\nStudent Found!")
        for key, value in students[student_id].items():
            print(key + ":", value)
    else:
        print("Student not found!")


def update_student():
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Leave blank to keep the existing value.")

        for field in ["Name", "Age", "Department", "Email"]:
            new_value = input(f"Enter new {field}: ")

            if new_value.strip():
                students[student_id][field] = new_value

        print("Student details updated successfully!")
    else:
        print("Student not found!")


def delete_student():
    print("\n--- DELETE STUDENT ---")

    student_id = input("Enter Student ID: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main Menu
while True:
    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
