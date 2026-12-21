from abc import ABC, abstractmethod


# Продукты
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Shape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


# Фабрика
class ShapeFactory:

    @staticmethod
    def create_shape(shape_type, *args):
        if shape_type == "circle":
            return Circle(*args)

        if shape_type == "rectangle":
            return Rectangle(*args)

        if shape_type == "square":
            return Square(*args)

        raise ValueError("Неизвестный тип фигуры")