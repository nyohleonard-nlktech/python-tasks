from turtle import*  
#load every function in python build in turtle graphics library
from colorsys import hsv_to_rgb

speed(0) 
# maximum drawing speed
bgcolor("black") #backgroud canava to black
h = 0 # h is the hue value in HSV Hue is an element of 0 to 1 , so starting at means pure red

for i in range(75): # this loop is responsible for creeting the spiralplus circles
    color(hsv_to_rgb(h,1,1)) # h is h saturation = 1 for full intensity , value or brigthness equal to 1 for maximumum brigthness
    
    h += 0.6
    #movent of outer curve 
    left(1) #makes the tutle turn one degree to the left
    forward(1) # move one pixel forward 

    for j in range(2):
        left(2)
        circle(140)

hideturtle()
done()        
