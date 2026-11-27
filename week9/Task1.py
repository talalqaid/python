import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius


if __name__ == '__main__':
    circle1 = Circle(4)
    print(f"Area:{circle1.area():.2f}")
    print(f"Circumference:{circle1.circumference():.2f}")
    circle2 = Circle(5)
    print(f"Area:{circle2.area():.2f}")
    print(f"Circumference:{circle2.circumference():.2f}")