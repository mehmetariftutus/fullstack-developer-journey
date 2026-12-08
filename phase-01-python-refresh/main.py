name = "Mehmet"
age = 25
is_student = True
city = "Duisburg"
country = "Germany"

students = ["Ali", "Ayşe", "Mehmet"]

student = {
    "name": "Mehmet",
    "age": 25,
    "city": "Duisburg",
    "grade": 90 }

print(name)
print(age)
print(is_student)
print(city)
print(country)
print(students)
print(students[0])
print(students[1])

students.append("Fatma")
print(len(students))

print(student)
print(student["name"])
print(student["grade"])

def greet(name):
    return print(f"Hello, {name}!")

greet("Mehmet")

def add(a, b):
    return a + b

result = add(10, 20)
print(result)

def multiply(a, b):
    return a * b

print(multiply(5, 10))

def is_adult(age):
    if age >= 18:
        return True
    else:
        return False

print(is_adult(25))
print(is_adult(10))

students = ["Ali", "Ayşe", "Mehmet", "Ahmet"]

for student in students:
    print(student)

grades = [70, 85, 90, 100]
total = 0

for grade in grades:
    print(grade)
    total += grade

average = total / len(grades)
print(f"Average grade: {average}")

number = 10
while number > 0:
    print(number)
    number -= 1

command = ""
while command != "exit":
    command = input("Enter a command (type 'exit' to quit): ")
    print(command)

try:
    number = int(input("Number: "))
    print(number)
except:
    print("Please enter a valid number")

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("You cannot divide by zero")