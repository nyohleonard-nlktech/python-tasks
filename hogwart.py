students = [
    {"name" : "hermoine", "house" : "gryffindoor" , "patronous" : "otter" },
    {"name" : "harry", "house" : "gryffindoor" , "patronous" : "stag" },
    {"name" : "ron", "house" : "gryffindoor" , "patronous" : "jack russell terrier" },
    {"name" : "draco", "house" : "slytherin" , "patronous" : "None" }



]
for student in students:
    print("NAME   " "  |" "HOUSE     " "   |" "PATRONOUS")
    print(student["name"] , student["house"] , student["patronous"] , sep=" | ")

