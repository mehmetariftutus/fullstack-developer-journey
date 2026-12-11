class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"My name is {self.name}")

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade
    def introduce(self):
        print(
            f"My name is {self.name} "
            f"and My grade is {self.grade}.")
        
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
    def introduce(self):
        print(
            f"My name is {self.name} "
            f"and I teach {self.subject}.")

people = [
    Student("Alice", 20, 85),
    Student("Bob", 22, 75),
    Teacher("Ms. Smith", 40, "Math")
]

for person in people:
    person.introduce()

