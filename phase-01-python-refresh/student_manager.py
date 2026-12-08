
def show_menu():
    print("\nStudent Management System ")
    print("1. Add Student")
    print("2. List Students")
    print("3. Search Students")
    print("4. Exit")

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
    pass  # This function is not implemented yet

def load_students():
    pass  # This function is not implemented yet

students = []

while True:
    show_menu()

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    
    elif choice == "2":
        list_students()
            
    elif choice == "3":
        search_students()
    elif choice == "4":
        break