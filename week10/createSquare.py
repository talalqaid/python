from Shapes import *


def main():
    length = float(input("Enter length: "))
    square1 = Square(length)
    square1.printDetails()

    print("The area of the square is", square1.getArea())
    print("The boundary of the square is", square1.getBoundary())
    print("The number of shapes created:", Shape.getCount())
    print("The number of squares created:", Square.getCount())
    #square1.printDetails()


main()
