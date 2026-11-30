class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        print(self.x + other.x, self.y + other.y)

A = Point(1, 2)
B = Point(3, 4)
A + B
