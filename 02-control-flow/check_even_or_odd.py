def main():
    x = int(input("what is x "))
    if is_even(x):
        print("even")
    else:
        print("odd")


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False    
# we could use return True if n % 2 == else False
# also  return n % 2 == 0

main()    

