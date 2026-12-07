while True:
    try:
        n = int (input("what is the vlue of n: "))
        if n > 0:
            break
    except ValueError:
        print("invalid input try again")        
       
print(n)   
