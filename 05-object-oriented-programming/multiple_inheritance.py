class father:
    def skill(self):
        print("good at driving")

class mother:
    def talent(self):
        print("good at singing")   

class child(father, mother):
    def hobby(self):
        print("loves painting")  

c = child()
c.skill()
c.talent()
c.hobby()                  