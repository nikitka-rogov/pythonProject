import pytest

from factory import ShapeFactory, Circle, Rectangle, Square


def test_create_circle():
    circle = ShapeFactory.create_shape("circle", 5)

    assert isinstance(circle, Circle)
    assert round(circle.area(), 2) == 78.5


def test_create_rectangle():
    rectangle = ShapeFactory.create_shape("rectangle", 4, 5)

    assert isinstance(rectangle, Rectangle)
    assert rectangle.area() == 20


def test_create_square():
    square = ShapeFactory.create_shape("square", 4)

    assert isinstance(square, Square)
    assert square.area() == 16


def test_unknown_shape():
    with pytest.raises(ValueError):
        ShapeFactory.create_shape("triangle", 5)