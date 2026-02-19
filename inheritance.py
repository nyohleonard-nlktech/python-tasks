class Animal: #parent class
    def speak(self):
        print("Animals make Sound")

class Dog(Animal): #child class
    def bark(self):
        print("Woof!, woof! ")  

d = Dog()
d.speak()
d.bark()          
