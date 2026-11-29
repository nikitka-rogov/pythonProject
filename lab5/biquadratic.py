import math


class BiquadraticEquation:
    """
    Решение биквадратного уравнения:
    ax^4 + bx^2 + c = 0
    """

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def solve(self):
        if self.a == 0:
            raise ValueError("Коэффициент A не может быть равен 0")

        d = self.b ** 2 - 4 * self.a * self.c
        roots = []

        if d >= 0:
            if d == 0:
                t_values = [-self.b / (2 * self.a)]
            else:
                sqrt_d = math.sqrt(d)
                t_values = [
                    (-self.b + sqrt_d) / (2 * self.a),
                    (-self.b - sqrt_d) / (2 * self.a)
                ]

            for t in t_values:
                if t > 0:
                    roots.extend([
                        math.sqrt(t),
                        -math.sqrt(t)
                    ])
                elif t == 0:
                    roots.append(0.0)

        return sorted(set(roots))