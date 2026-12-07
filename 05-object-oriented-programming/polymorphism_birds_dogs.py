class bird():
    def make_sound(self):
        print("chirp, chirp ")

class Dog:
    def make_sound(self):
        print('woof!, woof!')

# commom inheritance
for animal in (bird() , Dog()):
    animal.make_sound()
                    