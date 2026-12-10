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
        average = totalgrade / len(self.students)
        return average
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
    def get_average_grade(self, students):
        totalgrade = sum(student.grade for student in students)
        average = totalgrade / len(students)
        return average