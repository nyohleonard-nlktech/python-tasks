class Student():
    def __init__(self,name,house,patronus): #__donda
        if not name:
            raise ValueError("Missing name")
        if house not in ["bafoussam", "mile4","bamenda", "douala"]:
            raise ValueError("Invalid house")

        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}" 

    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        patronus = input("Patronus: ")
        return cls(name, house, patronus)


    def charm(self):
        match self.patronus:
            case "A":
                return "💥"
            case "B":
                return "💢"
            case 'C':
                return "💘"     
            case _:
                return "💫"


           

def main ():
    student = Student.get()
    print(student)
    print(student.charm())
    

if __name__=="__main__":
    main()