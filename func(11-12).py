#area of square
def square(n):
    print(f"Area of square is {n**2}")
# square(4)
#area of rectangle
def rectangle(l,b):
    print(f"Area of rectangle is {l*b}")
# rectangle(5,4)
#area of circle
def circle(r):
    print(f"Area of circle is {(3.14)*r**2}")
# circle(2)
#area of trapezoid
def trapezoid(a,b,h):
    print(f"Area of trapezoid is {((a+b)/2)*h}")
# trapezoid(2,3,4)
#area of hexagon
def hexagon(a):
    print(f"Area of hexagon is {(3*(3**0.5)/2)*(a**2)}")
# hexagon(4)
#volume of cube
def cube(n):
    print(f"volume of cube is {n**3}")
# cube(4)
while True:
    option=int(input("enter the option: "))
    if option==1:
        square(4) 
    elif option==2:
        rectangle(5,4)
    elif option==3:
        circle(2)
    elif option==4:
        trapezoid(2,3,4)
    elif option==5:
        hexagon(4)
    elif option==6:
        cube(4)
    else:
        print("Entered Invalid Input")    



