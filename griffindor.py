students = [
    {"name" : "hermoine", "house" : "gryffindor" , "patronous" : "otter" },
    {"name" : "harry", "house" : "gryffindor" , "patronous" : "stag" },
    {"name" : "ron", "house" : "gryffindor" , "patronous" : "jack russell terrier" },
    {"name" : "draco", "house" : "slytherin" , "patronous" : "None" }

]

gryffindor = [
    student["name"] for student in students if student["house"] ==  "gryffindor"
]

for gryffindor in sorted(gryffindor):
    print(gryffindor)