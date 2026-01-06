import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from expression_parser import ExpressionParser, calculate


class TestExpressionParser(unittest.TestCase):
    """Test cases for the ExpressionParser class."""

    def setUp(self):
        """Set up the test case."""
        self.parser = ExpressionParser()

    def test_basic_addition(self):
        """Test basic addition operations."""
        self.assertEqual(self.parser.parse("2 + 2"), 4.0)
        self.assertEqual(self.parser.parse("10 + 5"), 15.0)
        self.assertEqual(self.parser.parse("0 + 0"), 0.0)

    def test_basic_subtraction(self):
        """Test basic subtraction operations."""
        self.assertEqual(self.parser.parse("5 - 3"), 2.0)
        self.assertEqual(self.parser.parse("10 - 7"), 3.0)
        self.assertEqual(self.parser.parse("0 - 5"), -5.0)

    def test_basic_multiplication(self):
        """Test basic multiplication operations."""
        self.assertEqual(self.parser.parse("3 * 4"), 12.0)
        self.assertEqual(self.parser.parse("7 * 6"), 42.0)
        self.assertEqual(self.parser.parse("0 * 100"), 0.0)

    def test_basic_division(self):
        """Test basic division operations."""
        self.assertEqual(self.parser.parse("8 / 2"), 4.0)
        self.assertEqual(self.parser.parse("15 / 3"), 5.0)
        self.assertAlmostEqual(self.parser.parse("10 / 3"), 3.333333333333333, places=10)

    def test_exponentiation(self):
        """Test exponentiation operations."""
        self.assertEqual(self.parser.parse("2 ^ 3"), 8.0)
        self.assertEqual(self.parser.parse("5 ^ 2"), 25.0)
        self.assertEqual(self.parser.parse("3 ^ 0"), 1.0)

    def test_complex_expressions(self):
        """Test complex expressions with multiple operations."""
        self.assertEqual(self.parser.parse("(2 + 3) * 4"), 20.0)
        self.assertEqual(self.parser.parse("2 + 3 * 4"), 14.0)  # Order of operations
        self.assertEqual(self.parser.parse("(10 - 4) / 2"), 3.0)
        self.assertEqual(self.parser.parse("2 * (3 + 4)"), 14.0)

    def test_whitespace_handling(self):
        """Test that whitespace is properly handled."""
        self.assertEqual(self.parser.parse(" 2 + 2 "), 4.0)
        self.assertEqual(self.parser.parse("\t5\t*\t3\t"), 15.0)
        self.assertEqual(self.parser.parse("\n10\n/\n2\n"), 5.0)

    def test_decimal_numbers(self):
        """Test operations with decimal numbers."""
        self.assertAlmostEqual(self.parser.parse("2.5 + 1.5"), 4.0, places=7)
        self.assertAlmostEqual(self.parser.parse("3.14 * 2"), 6.28, places=7)
        self.assertAlmostEqual(self.parser.parse("10.5 / 2.5"), 4.2, places=7)

    def test_negative_numbers(self):
        """Test operations with negative numbers."""
        self.assertEqual(self.parser.parse("-5 + 3"), -2.0)
        self.assertEqual(self.parser.parse("5 + (-3)"), 2.0)
        self.assertEqual(self.parser.parse("-10 * 2"), -20.0)

    def test_zero_division_error(self):
        """Test that division by zero raises an error."""
        with self.assertRaises(ZeroDivisionError):
            self.parser.parse("10 / 0")

    def test_invalid_characters(self):
        """Test that invalid characters raise an error."""
        with self.assertRaises(ValueError):
            self.parser.parse("2 + 2a")
        with self.assertRaises(ValueError):
            self.parser.parse("2 & 2")
        with self.assertRaises(ValueError):
            self.parser.parse("sqrt(4)")

    def test_unbalanced_parentheses(self):
        """Test that unbalanced parentheses raise an error."""
        with self.assertRaises(ValueError):
            self.parser.parse("(2 + 3")
        with self.assertRaises(ValueError):
            self.parser.parse("2 + 3)")

    def test_empty_expression(self):
        """Test that empty expression raises an error."""
        with self.assertRaises(ValueError):
            self.parser.parse("")
        with self.assertRaises(ValueError):
            self.parser.parse("   ")

    def test_convenience_function(self):
        """Test the convenience calculate function."""
        self.assertEqual(calculate("2 + 2"), 4.0)
        self.assertEqual(calculate("(5 + 3) * 2"), 16.0)
        self.assertEqual(calculate("10 / 2"), 5.0)


if __name__ == "__main__":
    unittest.main()