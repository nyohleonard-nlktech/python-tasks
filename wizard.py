class Wizard:
    def __init__self(self,name):
        if not name:
            raise ValueError("MISSING name")
        self.name = name

class Student(wizard):
    def __init__(self, name, house):
        super().__init__(name)
        self.house = house


    ...

class Professor(wizard):
    def __init(self,name,sudject):
        super().__init__(name)
        self.sudject = sudject

    ...    


wizard = Wizard("Albus")
student = Student("harry", gryffindor) 
proffessor = Professor("severus", "defense against the dark arts")   
           