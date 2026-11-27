from Shapes import *


def main():
    dimension = float(input("Enter dimension: "))
    triangle1 = Triangle(dimension)

    print("The area of the square is", triangle1.getArea())
    print("The boundary of the square is", triangle1.getBoundary())
    print("The number of shapes created:", Shape.getCount())
    print("The number of triangles created:", Triangle.getCount())


main()
