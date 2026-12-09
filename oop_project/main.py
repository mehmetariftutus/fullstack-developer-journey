from student import Student
from student_manager import StudentManager 

manager = StudentManager()
manager.add_student(Student("Alice", 20, 85))
manager.add_student(Student("Bob", 22, 75))
manager.add_student(Student("Charlie", 19, 55))
manager.add_student(Student("David", 21, 90))
manager.add_student(Student("Eve", 23, 65))
manager.add_student(Student("Frank", 20, 45))
manager.add_student(Student("Grace", 22, 80))
manager.add_student(Student("Heidi", 19, 70))
manager.add_student(Student("Ivan", 21, 95))
# manager.list_students()

# result = manager.search_student("Bob")
# if result:
#     print(result)
# else:
#     print("Student not found.")
# print(manager.get_average_grade())
manager.remove_student("Bob")
manager.list_students()
print(manager.count_students())