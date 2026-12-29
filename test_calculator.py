import unittest

import calculator


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculator.add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(calculator.subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(calculator.multiply(4, 3), 12)

    def test_divide(self):
        self.assertEqual(calculator.divide(10, 4), 2.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculator.divide(1, 0)

    def test_power(self):
        self.assertEqual(calculator.power(2, 3), 8)

    def test_power_non_real_result(self):
        with self.assertRaises(ValueError):
            calculator.power(-1.0, 0.5)

    def test_power_zero_to_negative(self):
        with self.assertRaises(ValueError):
            calculator.power(0.0, -1.0)

    def test_power_overflow(self):
        with self.assertRaises(ValueError):
            calculator.power(10.0, 1000.0)

    def test_modulo(self):
        self.assertEqual(calculator.modulo(10, 3), 1)

    def test_modulo_by_zero(self):
        with self.assertRaises(ValueError):
            calculator.modulo(1, 0)


if __name__ == "__main__":
    unittest.main()
