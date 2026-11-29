import pytest
from pytest_bdd import scenarios, given, when, then
from biquadratic import BiquadraticEquation


scenarios("features/biquadratic.feature")


@pytest.fixture
def context():
    return {}


@given("коэффициенты уравнения равны 1, -5, 4")
def equation_four_roots(context):
    context["equation"] = BiquadraticEquation(1, -5, 4)


@given("коэффициенты уравнения равны 1, 1, 0")
def equation_zero_root(context):
    context["equation"] = BiquadraticEquation(1, 1, 0)


@given("коэффициенты уравнения равны 1, 1, 1")
def equation_no_roots(context):
    context["equation"] = BiquadraticEquation(1, 1, 1)


@when("я решаю биквадратное уравнение")
def solve_equation(context):
    context["result"] = context["equation"].solve()


@then("корни равны -2, -1, 1, 2")
def check_four_roots(context):
    assert context["result"] == [-2.0, -1.0, 1.0, 2.0]


@then("корни равны 0")
def check_zero_root(context):
    assert context["result"] == [0.0]


@then("действительных корней нет")
def check_no_roots(context):
    assert context["result"] == []