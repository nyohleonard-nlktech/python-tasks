class Animal:
    def speak(self):
        print("some generic sound ")

class cat(Animal):
    def speak(self):
        print("meow")

class cow(Animal):
    def speak(self):
        print("moo")

animals = [ cat(), cow(), Animal()]
for a in animals:
    a.speak()                        