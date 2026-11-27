from Shapes import *


def main():
    radius = float(input("Enter radius: "))
    circle1 = Circle(radius)

    print("The area of the square is", circle1.getArea())
    print("The boundary of the square is", circle1.getBoundary())
    print("The number of shapes created:", Shape.getCount())
    print("The number of circles created:", Circle.getCount())


main()
