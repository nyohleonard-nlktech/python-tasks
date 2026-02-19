def main():
    number = get_number()
    meow(number)

def meow(n):
    for i in range(n):
        print("meow")

def get_number():
    while True:
        n = int(input("what is n ")) 
        if n > 0:
            break  
    return n    



main ()