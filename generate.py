import random

number = random.randint(1, 10)
print(number)
card = ["jack" , " queen" , " king"]
#coin = random.choice(["head" ,"tails"])
random.shuffle(card)
for i in card:
    print(i)