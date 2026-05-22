# Simple Calculator

A Python-based calculator that can evaluate basic mathematical expressions with support for operations like addition, subtraction, multiplication, division, and exponentiation.

## Features

- Basic arithmetic operations: `+`, `-`, `*`, `/`
- Exponentiation: `^`
- Parentheses for grouping: `()`
- Support for decimal numbers
- Proper order of operations (PEMDAS)
- Error handling for invalid expressions and division by zero
- Whitespace tolerance (spaces, tabs, newlines are ignored)

## Installation

This project uses Python 3 and the `uv` package manager. To get started:

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd calculater
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

## Usage

### As a module

```python
from src.calculater.expression_parser import ExpressionParser, calculate

# Using the ExpressionParser class
parser = ExpressionParser()
result = parser.parse("2 + 3 * 4")
print(result)  # Output: 14.0

# Using the convenience function
result = calculate("(10 - 4) / 2")
print(result)  # Output: 3.0
```

### Interactive mode

Run the calculator in interactive mode:

```bash
python -m src.calculater.expression_parser
```

This will start an interactive session where you can enter expressions:

```
Simple Calculator
Enter 'quit' to exit
Enter expression: 2 + 2
Result: 4.0
Enter expression: (5 + 3) * 2
Result: 16.0
Enter expression: quit
Goodbye!
```

## Examples

Here are some examples of valid expressions:

- `2 + 2` → `4.0`
- `10 - 3 * 2` → `4.0` (respecting order of operations)
- `(2 + 3) * 4` → `20.0`
- `2.5 * 4` → `10.0`
- `8 / 2 ^ 2` → `2.0`
- `-5 + 10` → `5.0`

## Running Tests

To run the unit tests:

```bash
python -m pytest src/calculater/test_expression_parser.py -v
```

Or run the tests directly:

```bash
python -m src.calculater.test_expression_parser
```

## Supported Operations

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Exponentiation: `^`
- Grouping: `()`
## Error Handling

The calculator provides appropriate error messages for:

- Division by zero
- Invalid characters in expressions
- Unbalanced parentheses
- Empty expressions

## Project Structure

```
calculater/
├── README.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .venv/
└── src/
    └── calculater/
        ├── __init__.py
        ├── expression_parser.py
        └── test_expression_parser.py
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.
