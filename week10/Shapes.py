import math


class Shape:
    __count = 0

    def __init__(self):
        self.area = None
        self.boundary = None
        Shape.__count += 1

    def getArea(self):
        return 0

    def getBoundary(self):
        return 0

    @classmethod
    def getCount(cls):
        return Shape.__count

    def printDetails(self):
        print("Area:", self.area)
        print("Boundary", self.boundary)


class Square(Shape):
    __countSquare = 0

    def __init__(self,length):
        super().__init__()
        self.length=length
        self.area = length * length
        self.boundary = 4 * length
        Square.__countSquare += 1

    def getArea(self):
        return self.area

    def getBoundary(self):
        return self.boundary

    @classmethod
    def getCount(cls):
        return Square.__countSquare


class Triangle(Shape):
    __countTriangle = 0

    def __init__(self,side1,side2,side3):
        super().__init__()
        s=side1+side2+side3
        self.area = math.sqrt(s*(s-side1)*(s-side2)*(s-side3))
        self.side1=side1
        self.side2=side2
        self.side3=side3
        self.boundary =s
        Triangle.__countTriangle += 1

    def getArea(self):
        return self.area

    def getBoundary(self):
        return self.boundary

    @classmethod
    def getCount(cls):
        return Triangle.__countTriangle


class Circle(Shape):
    __countCircle = 0

    def __init__(self,radius):
        super().__init__()
        self.radius=radius
        self.area = radius * radius * math.pi
        self.boundary = 2 * radius * math.pi
        Circle.__countCircle += 1

    def getArea(self):
        return self.area

    def getBoundary(self):
        return self.boundary

    @classmethod
    def getCount(cls):
        return Circle.__countCircle
