from behave import given, when, then

from lab5 import create_circle, create_rectangle, create_square


@given("круг радиуса {radius:d}")
def given_circle(context, radius):
    context.figure = create_circle(radius, "зеленый")


@given("прямоугольник со сторонами {width:d} и {height:d}")
def given_rectangle(context, width, height):
    context.figure = create_rectangle(width, height, "синий")


@given("квадрат со стороной {side:d}")
def given_square(context, side):
    context.figure = create_square(side, "красный")


@when("вычисляю площадь")
def when_area(context):
    context.area = context.figure.area()


@then("площадь равна {expected}")
def then_area(context, expected):
    assert abs(context.area - float(expected)) < 1e-9