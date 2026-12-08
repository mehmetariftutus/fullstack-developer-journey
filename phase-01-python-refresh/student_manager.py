import json
students = []

def show_menu():
    print("\nStudent Management System ")
    print("1. Add Student")
    print("2. List Students")
    print("3. Search Students")
    print("4. Edit Student")
    print("5. Delete Student")
    print("6. Exit")

def add_student():
    name = input("Student Name: ")
    age = int(input("Student Age: "))
    grade = int(input("Student Grade: "))

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }
    students.append(student)

def list_students():
    print("\nStudents: ")
    for index, student in enumerate(students, start=1):
        print(
            f"{index}. "
            f"{student['name']} | "
            f"Age: {student['age']} | "
            f"Grade: {student['grade']}")

def search_students():
        search_name = input("Enter student name to search: ")

        for student in students:
            if student["name"].lower() == search_name.lower():
                print(
                    f"Found: {student['name']} | "
                    f"Age: {student['age']} | "
                    f"Grade: {student['grade']}")
                break
        else:
            print("No students found with that name.")

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file)


def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []

def edit_student():
    list_students()
    student_index = int(input("Enter the number of the student to edit: ")) - 1

    if 0 <= student_index < len(students):
        student = students[student_index]
        print(f"Editing {student['name']}")

        new_name = input(f"Correct Name (leave blank to keep '{student['name']}'): ")
        new_age = input(f"Correct Age (leave blank to keep '{student['age']}'): ")
        new_grade = input(f"Correct Grade (leave blank to keep '{student['grade']}'): ")

        if new_name:
            student['name'] = new_name
        if new_age:
            student['age'] = int(new_age)
        if new_grade:
            student['grade'] = int(new_grade)

        print("Student updated successfully.")
        save_students()
    else:
        print("Invalid student number.")

def delete_student():
    list_students()
    student_index = int(input("Enter the number of the student to delete: ")) - 1

    if 0 <= student_index < len(students):
        student = students.pop(student_index)
        print(f"Deleted {student['name']}.")
        save_students()
    else:
        print("Invalid student number.")


load_students()

while True:
    show_menu()

    choice = input("Choose: ")

    if choice == "1":
        add_student()
        save_students()
    elif choice == "2":
        list_students()
    elif choice == "3":
        search_students()
    elif choice == "4":
        edit_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting...")
        break