import json
from student import Student
class StudentManager:
    def __init__(self):
        self.students = []
    def add_student(self, student):
        self.students.append(student)
    def list_students(self):
        for student in self.students:
            print(student)
    def search_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None
    def get_average_grade(self):
        totalgrade = sum(student.grade for student in self.students)
        return totalgrade / len(self.students)
    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False
    def count_students(self):
        return len(self.students)
    def get_passing_students(self):
        passing_students = [student for student in self.students if student.is_passing()]
        return passing_students
    def save_students(self):
        with open("students.json", "w") as file:
            json.dump(
                [student.to_dict() for student in self.students], file, indent=4
        )
    def load_students(self):
        with open("students.json", "r") as file:
            data = json.load(file)

        self.students = [
            Student(
                student["name"],
                student["age"],
                student["grade"]
            )
            for student in data
        ]
