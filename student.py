import csv

students = []

with open("student.csv") as file:
    reader = csv.reader(file)
    for name, house in reader:
        students.append({"name": name,"house": house})
    
#def get_name(student):
#    return student["name"]


for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}")    