def main():
    print_square(4)


def print_square(size):
    for i in  range(size):
        for j in  range(size-1):
            print("#", end="")
        print()


       # print("also")
       # for i in  range(size):
           # print("#" * size)



main()

