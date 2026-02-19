class Vault:
    def __init__(self,galleons=0, sickles=0,knuts=0):
        self.galleons=galleons
        self.sickles=sickles
        self.knuts=knuts

    def __str__(self):
        return f"{self.galleons} Galleons, {self.sickles} Sickles , {self.knuts} knuts"   

    def __add__(self,other):
        galleons = self.galleons + other.galleons
        sickles = self.sickles + other.sickles
        knuts = self.knuts + other.knuts


potter = Vault(100,50,30)        
print(potter)

weasley = Vault(30,50,100)
print(weasley)

total = potter + weasley 
print(total)