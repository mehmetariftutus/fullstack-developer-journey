class Student:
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
