class Student:
    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self, value):
        if 0 <= value <= 100:
            self._grade = value
        else:
            print("Invalid grade")
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self._grade = grade
    def display_student(self):
        print(f"Name: {self.name}, " 
              f"Age: {self.age}, "
              f"Grade: {self._grade}")
    def is_passing(self):
        if self._grade >= 60:
            return True
        else:
            return False
    def upgrade_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self._grade = new_grade
        else:
            print("Invalid grade. Please enter a grade between 0 and 100.")
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self._grade}"
    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "grade": self.grade
        }
