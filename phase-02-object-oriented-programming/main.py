from student import Student
from student_manager import StudentManager 

manager = StudentManager()
# manager.add_student(Student("Arif", 20, 85))
# manager.add_student(Student("Bob", 22, 75))
# manager.add_student(Student("Charlie", 19, 55))
# manager.add_student(Student("David", 21, 90))
# manager.add_student(Student("Eve", 23, 65))
# manager.add_student(Student("Frank", 20, 45))
# manager.add_student(Student("Grace", 22, 80))
# manager.add_student(Student("Heidi", 19, 70))
# manager.add_student(Student("Ivan", 21, 95))
# manager.list_students()

# result = manager.search_student("Bob")
# if result:
#     print(result)
# else:
#     print("Student not found.")
# print(manager.get_average_grade())
# manager.remove_student("Bob")
# manager.list_students()
# print(manager.count_students())

# result = manager.search_student("Arif")
# print(result.grade)
# student1 = Student("Arif", 20, 85)

# student1.grade = 95
# print(student1.grade)

# student1.grade = 150
# print(student1.grade)
# manager.save_students()
manager.load_students()
manager.list_students()