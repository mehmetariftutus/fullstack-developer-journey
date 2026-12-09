class student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def display_student(self):
        print(f"Name: {self.name}, " 
              f"Age: {self.age}, "
              f"Grade: {self.grade}")
    def is_passing(self):
        if self.grade >= 60:
            return True
        else:
            return False
    def upgrade_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.grade = new_grade
        else:
            print("Invalid grade. Please enter a grade between 0 and 100.")
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"
def get_average_grade(self, students):
    totalgrade = sum(student.grade for student in students)
    average = totalgrade / len(students)
    return average


student1 = student("Arif", 29, 90)
# student1.display_student()
# print(student1.is_passing())
# student1.upgrade_grade(90)
# student1.display_student()

student2 = student("Madita", 29, 100)
student3 = student("Jane", 32, 75)
students = [student1, student2, student3]

# for student in students:
#     student.display_student()

# print(student1)  # This will call the __str__ method and print the student's information

# student1.upgrade_grade(95)
# student1.display_student()  # This will show the updated grade

# student1.upgrade_grade(-50)  # This will print an error message for invalid grade
# student1.display_student()  # This will show the grade remains unchanged after the invalid update
print(get_average_grade(students))  # This will print the average grade of all students