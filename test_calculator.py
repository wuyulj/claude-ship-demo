"""Unit tests for calculator.py (standard library unittest)."""

import io
import unittest
from contextlib import redirect_stdout, redirect_stderr

import calculator


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculator.add(2, 3), 5)
        self.assertEqual(calculator.add(-1, 1), 0)
        self.assertEqual(calculator.add(0.1, 0.2), 0.1 + 0.2)

    def test_subtract(self):
        self.assertEqual(calculator.subtract(10, 4), 6)
        self.assertEqual(calculator.subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(calculator.multiply(6, 7), 42)
        self.assertEqual(calculator.multiply(-3, 4), -12)
        self.assertEqual(calculator.multiply(0, 99), 0)

    def test_divide(self):
        self.assertEqual(calculator.divide(10, 4), 2.5)
        self.assertEqual(calculator.divide(9, 3), 3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(1, 0)


class TestCalculate(unittest.TestCase):
    def test_all_operators(self):
        self.assertEqual(calculator.calculate(1, "+", 2), 3)
        self.assertEqual(calculator.calculate(5, "-", 2), 3)
        self.assertEqual(calculator.calculate(3, "*", 4), 12)
        self.assertEqual(calculator.calculate(8, "/", 2), 4)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculator.calculate(1, "%", 2)

    def test_divide_by_zero_propagates(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.calculate(1, "/", 0)


class TestFormat(unittest.TestCase):
    def test_integral_float_formatted_as_int(self):
        self.assertEqual(calculator._format(7.0), "7")

    def test_fractional_float_kept(self):
        self.assertEqual(calculator._format(2.5), "2.5")

    def test_int_unchanged(self):
        self.assertEqual(calculator._format(3), "3")


class TestCli(unittest.TestCase):
    def test_basic_expression(self):
        self.assertEqual(calculator._evaluate_argv(["3", "+", "4"]), "7")

    def test_division_result(self):
        self.assertEqual(calculator._evaluate_argv(["10", "/", "4"]), "2.5")

    def test_wrong_argument_count(self):
        with self.assertRaises(ValueError):
            calculator._evaluate_argv(["3", "+"])

    def test_non_numeric_operand(self):
        with self.assertRaises(ValueError):
            calculator._evaluate_argv(["a", "+", "4"])

    def test_main_prints_result(self):
        out = io.StringIO()
        with redirect_stdout(out):
            rc = calculator.main(["2", "*", "21"])
        self.assertEqual(rc, 0)
        self.assertEqual(out.getvalue().strip(), "42")

    def test_main_reports_error(self):
        err = io.StringIO()
        with redirect_stderr(err):
            rc = calculator.main(["1", "/", "0"])
        self.assertEqual(rc, 1)
        self.assertIn("division by zero", err.getvalue())


if __name__ == "__main__":
    unittest.main()
