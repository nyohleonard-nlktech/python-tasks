import math
def main():
    while True:
        try:
            print("A quadratic equation is of the form ax^2 +bx + c = 0")
            a = float(input("enter the coefficient of a  "))
            b = float(input("enter the coefficient of b  "))
            c = float(input("enter the coefficient of c  "))
            print(f"\nThe equation is {a}x^2 +{b}x + {c} = 0 \n ")
            
            #calling function correctly 



            nature_root(a,b,c)
            break #exit loop after sucessfull input
        except ValueError:
            print("the value enterred is not a number try again. \n")


def nature_root(a,b,c):
    D = b**2 -4*a*c      #calling the disctiminant

    if D == 0:
        print( " This equation has equal root.")
        x = -b / (2 * a)
        print(f"x1 = x2 = {x}")



    elif D > 0:
        print("this equation has real and distinct root. ")
        x1 = (-b + math.sqrt(D))/ (2 * a)
        x2 = (-b - math.sqrt(D))/ (2 * a)
        print(f"x1 = {x1} and x2 = {x2}")


    else:
        print("this equation has complex root. ")
        real = -b / (2 * a )
        img = math.sqrt(-D) / (2 *  a )
        print(f"x1 = {real} + {img}i")  
        print(f"x2 = {real} - {img}i")  


main ()           





