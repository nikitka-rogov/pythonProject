import pytest
from biquadratic import BiquadraticEquation


def test_two_positive_t_values():
    """
    x^4 - 5x^2 + 4 = 0

    Замена t = x^2:
    t^2 - 5t + 4 = 0

    t1 = 4, t2 = 1

    x = -2, -1, 1, 2
    """
    equation = BiquadraticEquation(1, -5, 4)

    assert equation.solve() == [-2.0, -1.0, 1.0, 2.0]


def test_one_zero_root():
    """
    x^4 + x^2 = 0

    x^2(x^2 + 1) = 0

    Единственный действительный корень:
    x = 0
    """
    equation = BiquadraticEquation(1, 1, 0)

    assert equation.solve() == [0.0]


def test_no_real_roots():
    """
    x^4 + x^2 + 1 = 0

    Дискриминант отрицательный,
    действительных корней нет.
    """
    equation = BiquadraticEquation(1, 1, 1)

    assert equation.solve() == []


def test_invalid_coefficient():
    """
    Проверяем ошибку при A = 0.
    """
    equation = BiquadraticEquation(0, 2, 1)

    with pytest.raises(ValueError):
        equation.solve()