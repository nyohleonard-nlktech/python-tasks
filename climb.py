def climbingstairs(n: int, seen={1:1, 2:2}) -> int:
    if n in seen:
        return seen[n]

    result = climbingstairs(n-1, seen) + climbingstairs(n-2, seen)
    seen[n] = result

    return result

def get_integer():
    while True:
        try:
            num = int(input("Enter an integer greater than or equal to 1: "))
            if num >= 1:
                return num
            print("Number must be at least 1. Enter again.")
        except ValueError:
            print("Invalid input. Enter an integer.")

def main():
    print("This program calculates the number of ways to climb stairs")
    number = get_integer()
    result = climbingstairs(number)
    print(f"Number of ways to climb {number} stairs: {result}")

if __name__=="__main__":
    main()
