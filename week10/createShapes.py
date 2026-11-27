from Shapes import *


def main():
    choice = 'y'

    while choice == 'y':

        print("Enter 1 for Square, 2 for Triangle, 3 for Circle:")
        userChoice = int(input("Enter choice: "))

        if userChoice == 1:
            length = float(input("Enter length: "))
            s1 = Square(length)
            print("You choose Square")
            print("The area of the square is", s1.getArea())
            print("The boundary of the square is", s1.getBoundary())

        elif userChoice == 2:
            side1 = float(input("Enter first side: "))
            side2 = float(input("Enter second side: "))
            side3 = float(input("Enter third side: "))            
            s1 = Triangle(side1,side2,side3)
            print("You choose Triangle")
            print("The area of the triangle is", s1.getArea())
            print("The boundary of the triangle is", s1.getBoundary())

        else:
            radius = float(input("Enter radius: "))
            s1 = Circle(radius)
            print("You choose Circle")
            print("The area of the circle is", s1.getArea())
            print("The boundary of the circle is", s1.getBoundary())

        choice = input("Do you want to go again? ('y' for yes): ")

    print("The number of shapes created:", Shape.getCount())
    print("The number of squares created:", Square.getCount())
    print("The number of triangles created:", Triangle.getCount())
    print("The number of circles created:", Circle.getCount())

main()
