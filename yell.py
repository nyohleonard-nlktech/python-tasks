def main():
    yell("This", "is" ,"CS50")
    yell("This", "was" ,"CS50")




def yell(*words):
    uppercase = map(str.upper,words)
    print(*uppercase)
def yell(*words):
    uppercased = [word.upper() for word in words]
    print(*uppercased)



if __name__=="__main__":
    main()        