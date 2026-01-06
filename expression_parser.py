import re
import operator

class ExpressionParser:
    """
    A simple calculator that can evaluate basic mathematical expressions.
    Supports addition, subtraction, multiplication, division, and parentheses.
    """

    def __init__(self):
        self.operators = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '^': operator.pow,
        }

    def parse(self, expression):
        """
        Parse and evaluate a mathematical expression.

        Args:
            expression (str): The mathematical expression to evaluate

        Returns:
            float: The result of the calculation
        """
        # Remove all whitespace
        expression = re.sub(r'\s+', '', expression)

        # Validate the expression contains only allowed characters
        if not re.match(r'^[0-9+\-*/().^]+$', expression):
            raise ValueError("Invalid characters in expression")

        # Handle the calculation
        try:
            result = self._evaluate_expression(expression)
            return result
        except ZeroDivisionError:
            raise ZeroDivisionError("Cannot divide by zero")
        except Exception as e:
            raise ValueError(f"Invalid expression: {str(e)}")

    def _evaluate_expression(self, expr):
        """Evaluate an expression with proper order of operations."""
        # Simplified approach using Python's eval with safety checks
        # For a more robust implementation, a proper parsing algorithm would be used

        # First, validate the expression structure
        if not self._is_valid_syntax(expr):
            raise ValueError("Invalid expression syntax")

        # Evaluate using Python's eval (in a restricted environment)
        allowed_names = {
            "__builtins__": {},
        }

        # Replace ^ with ** for exponentiation in Python
        expr = expr.replace('^', '**')

        result = eval(expr, allowed_names)
        return float(result)

    def _is_valid_syntax(self, expr):
        """Check if the expression has valid syntax."""
        # Check for balanced parentheses
        count = 0
        for char in expr:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
                if count < 0:
                    return False
        return count == 0


def calculate(expression):
    """
    Convenience function to calculate an expression.

    Args:
        expression (str): The mathematical expression to evaluate

    Returns:
        float: The result of the calculation
    """
    parser = ExpressionParser()
    return parser.parse(expression)


if __name__ == "__main__":
    # Example usage
    parser = ExpressionParser()
    print("Simple Calculator")
    print("Enter 'quit' to exit")

    while True:
        try:
            expr = input("Enter expression: ")
            if expr.lower() == 'quit':
                break
            result = parser.parse(expr)
            print(f"Result: {result}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")