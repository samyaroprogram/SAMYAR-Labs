import unittest
from calculator import safe_calculate

class CalculatorTests(unittest.TestCase):
    def test_precedence(self): self.assertEqual(safe_calculate("2 + 3 * (4 - 1)"), 11)
    def test_unary_and_power(self): self.assertEqual(safe_calculate("-2 ** 2"), -4)
    def test_division(self): self.assertEqual(safe_calculate("7 / 2"), 3.5)
    def test_rejects_code_and_attributes(self):
        for value in ("__import__('os')", "open('x')", "x.real", "[1,2]"):
            with self.subTest(value=value), self.assertRaises(ValueError): safe_calculate(value)
    def test_rejects_large_exponent_and_zero_division(self):
        for value in ("2 ** 101", "1 / 0"):
            with self.subTest(value=value), self.assertRaises(ValueError): safe_calculate(value)

if __name__ == "__main__": unittest.main()
