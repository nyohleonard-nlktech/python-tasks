students = [
    {"name" : "hermoine", "house" : "gryffindoor" , "patronous" : "otter" },
    {"name" : "harry", "house" : "gryffindoor" , "patronous" : "stag" },
    {"name" : "ron", "house" : "gryffindoor" , "patronous" : "jack russell terrier" },
    {"name" : "draco", "house" : "slytherin" , "patronous" : "None" },
    {"name" : "padma", "house" : "ravenclaw", "patronous" : " None"}
]

houses = set()
for student in students:
    houses.add(student["house"])

for house in sorted(houses):
    print(houses)    