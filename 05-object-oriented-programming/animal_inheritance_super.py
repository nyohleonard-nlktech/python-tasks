class Animal:
    def __init__(self,name):
        self.name = name
    def info(self):
        print(f"i am and animal named {self.name}")    

class Dog(Animal):
    def __init__(self,name,breed):
        #call parent class consturct   
        super().__init__(name)
        self.breed = breed
        
    def info(self):
        super().info() 
        print(f"i am a {self.breed}") 

dog = Dog("buddy", "german sheperd")
dog.info()               