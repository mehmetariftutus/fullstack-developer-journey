import json

student = {
    "name": "Mehmet",
    "age": 25,
    "city": "Duisburg"
}

# Convert the dictionary to a JSON string
json_string = json.dumps(student)
print(json_string)

student = json.loads(json_string)
print(student)
print(student["name"])

with open("students.json", "r") as file:
    student = json.load(file)
    
    print(student)
    print(student["name"])