import math
import unittest

from lab5 import create_circle, create_rectangle, create_square


class FigureTests(unittest.TestCase):
    def test_circle_area(self):
        circle = create_circle(2, "зеленый")
        self.assertAlmostEqual(circle.area(), 4 * math.pi)

    def test_rectangle_area(self):
        rectangle = create_rectangle(3, 5, "синий")
        self.assertEqual(rectangle.area(), 15)

    def test_square_area(self):
        square = create_square(4, "красный")
        self.assertEqual(square.area(), 16)


if __name__ == "__main__":
    unittest.main()