import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTests(unittest.TestCase):
    def test_area_radius_0(self):
        self.assertAlmostEqual(circle.area(0), 0.0000000000)

    def test_area_radius_1(self):
        self.assertAlmostEqual(circle.area(1), 3.1415926536)

    def test_area_radius_2(self):
        self.assertAlmostEqual(circle.area(2), 12.5663706144)

    def test_area_radius_3(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_area_radius_5(self):
        self.assertAlmostEqual(circle.area(5), 78.5398163397)

    def test_area_fractional_radius(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981634)

    def test_area_negative_radius(self):
        self.assertAlmostEqual(circle.area(-2), 12.5663706144)

    def test_perimeter_radius_0(self):
        self.assertAlmostEqual(circle.perimeter(0), 0.0000000000)

    def test_perimeter_radius_1(self):
        self.assertAlmostEqual(circle.perimeter(1), 6.2831853072)

    def test_perimeter_radius_2(self):
        self.assertAlmostEqual(circle.perimeter(2), 12.5663706144)

    def test_perimeter_radius_3(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_perimeter_radius_5(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.4159265359)

    def test_perimeter_fractional_radius(self):
        self.assertAlmostEqual(circle.perimeter(0.5), 3.1415926536)

    def test_perimeter_negative_radius_formula(self):
        self.assertAlmostEqual(circle.perimeter(-2), -12.5663706144)

    def test_area_and_perimeter_radius_10(self):
        self.assertAlmostEqual(circle.area(10), 314.1592653590)
        self.assertAlmostEqual(circle.perimeter(10), 62.8318530718)

class RectangleTests(unittest.TestCase):
    def test_area_2_3(self):
        self.assertEqual(rectangle.area(2, 3), 6)

    def test_area_1_1(self):
        self.assertEqual(rectangle.area(1, 1), 1)

    def test_area_0_5(self):
        self.assertEqual(rectangle.area(0, 5), 0)

    def test_area_4_0(self):
        self.assertEqual(rectangle.area(4, 0), 0)

    def test_area_10_5(self):
        self.assertEqual(rectangle.area(10, 5), 50)

    def test_area_fractional(self):
        self.assertEqual(rectangle.area(2.5, 4), 10)

    def test_area_negative(self):
        self.assertEqual(rectangle.area(-2, 3), -6)

    def test_perimeter_2_3(self):
        self.assertEqual(rectangle.perimeter(2, 3), 10)

    def test_perimeter_1_1(self):
        self.assertEqual(rectangle.perimeter(1, 1), 4)

    def test_perimeter_0_5(self):
        self.assertEqual(rectangle.perimeter(0, 5), 10)

    def test_perimeter_4_0(self):
        self.assertEqual(rectangle.perimeter(4, 0), 8)

    def test_perimeter_10_5(self):
        self.assertEqual(rectangle.perimeter(10, 5), 30)

    def test_perimeter_fractional(self):
        self.assertEqual(rectangle.perimeter(2.5, 4), 13)

    def test_perimeter_negative(self):
        self.assertEqual(rectangle.perimeter(-2, 3), 2)

    def test_area_and_perimeter_equal_sides(self):
        self.assertEqual(rectangle.area(6, 6), 36)
        self.assertEqual(rectangle.perimeter(6, 6), 24)


class SquareTests(unittest.TestCase):
    def test_area_side_0(self):
        self.assertEqual(square.area(0), 0)

    def test_area_side_1(self):
        self.assertEqual(square.area(1), 1)

    def test_area_side_2(self):
        self.assertEqual(square.area(2), 4)

    def test_area_side_3(self):
        self.assertEqual(square.area(3), 9)

    def test_area_side_10(self):
        self.assertEqual(square.area(10), 100)

    def test_area_fractional_side(self):
        self.assertEqual(square.area(0.5), 0.25)

    def test_area_negative_side_formula(self):
        self.assertEqual(square.area(-3), 9)

    def test_perimeter_side_0(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_side_1(self):
        self.assertEqual(square.perimeter(1), 4)

    def test_perimeter_side_2(self):
        self.assertEqual(square.perimeter(2), 8)

    def test_perimeter_side_3(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_perimeter_side_10(self):
        self.assertEqual(square.perimeter(10), 40)

    def test_perimeter_fractional_side(self):
        self.assertEqual(square.perimeter(0.5), 2)

    def test_perimeter_negative_side_formula(self):
        self.assertEqual(square.perimeter(-3), -12)

    def test_area_and_perimeter_side_5(self):
        self.assertEqual(square.area(5), 25)
        self.assertEqual(square.perimeter(5), 20)


class TriangleTests(unittest.TestCase):
    def test_area_base_0_height_5(self):
        self.assertEqual(triangle.area(0, 5), 0)

    def test_area_base_2_height_3(self):
        self.assertEqual(triangle.area(2, 3), 3)

    def test_area_base_4_height_6(self):
        self.assertEqual(triangle.area(4, 6), 12)

    def test_area_equal_base_and_height(self):
        self.assertEqual(triangle.area(5, 5), 12.5)

    def test_area_fractional_base(self):
        self.assertEqual(triangle.area(0.5, 4), 1)

    def test_area_fractional_height(self):
        self.assertEqual(triangle.area(4, 0.5), 1)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_perimeter_2_3_4(self):
        self.assertEqual(triangle.perimeter(2, 3, 4), 9)

    def test_perimeter_1_1_1(self):
        self.assertEqual(triangle.perimeter(1, 1, 1), 3)

    def test_perimeter_3_4_5(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equal_sides(self):
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)

    def test_perimeter_one_zero_side(self):
        self.assertEqual(triangle.perimeter(0, 3, 4), 7)

    def test_perimeter_fractional_sides(self):
        self.assertEqual(triangle.perimeter(1.5, 2.5, 3), 7)

    def test_perimeter_negative_side_formula(self):
        self.assertEqual(triangle.perimeter(-1, 3, 4), 6)

    def test_area_and_perimeter_6_8_10(self):
        self.assertEqual(triangle.area(6, 4), 12)
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)


if __name__ == "__main__":
    unittest.main()
