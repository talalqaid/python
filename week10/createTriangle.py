from Shapes import *


def main():
    side1 = float(input("Enter first side: "))
    side2 = float(input("Enter second side: "))
    side3 = float(input("Enter third side: "))
            
    triangle1 = Triangle(side1,side2,side3)

    print("The area of the square is", triangle1.getArea())
    print("The boundary of the square is", triangle1.getBoundary())
    print("The number of shapes created:", Shape.getCount())
    print("The number of triangles created:", Triangle.getCount())


main()
