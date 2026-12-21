from lab_2.circle import Circle
from lab_2.rectangle import Rectangle
from lab_2.square import Square


def create_circle(radius, color):
    return Circle(radius, color)


def create_rectangle(width, height, color):
    return Rectangle(width, height, color)


def create_square(side, color):
    return Square(side, color)