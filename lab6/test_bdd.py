import pytest

from pytest_bdd import scenarios, given, when, then

from factory import ShapeFactory, Circle, Rectangle, Square


scenarios("features/factory.feature")


@pytest.fixture
def context():
    return {}


@given("я использую фабрику фигур")
def use_factory(context):
    context["factory"] = ShapeFactory


@when("я создаю круг с радиусом 5")
def create_circle(context):
    context["shape"] = context["factory"].create_shape("circle", 5)


@when("я создаю прямоугольник шириной 4 и высотой 5")
def create_rectangle(context):
    context["shape"] = context["factory"].create_shape(
        "rectangle", 4, 5
    )


@when("я создаю квадрат со стороной 4")
def create_square(context):
    context["shape"] = context["factory"].create_shape("square", 4)


@then("должна быть создана фигура Circle")
def check_circle(context):
    assert isinstance(context["shape"], Circle)


@then("должна быть создана фигура Rectangle")
def check_rectangle(context):
    assert isinstance(context["shape"], Rectangle)


@then("должна быть создана фигура Square")
def check_square(context):
    assert isinstance(context["shape"], Square)


@then("площадь фигуры должна быть 78.5")
def check_circle_area(context):
    assert round(context["shape"].area(), 2) == 78.5


@then("площадь фигуры должна быть 20")
def check_rectangle_area(context):
    assert context["shape"].area() == 20


@then("площадь фигуры должна быть 16")
def check_square_area(context):
    assert context["shape"].area() == 16