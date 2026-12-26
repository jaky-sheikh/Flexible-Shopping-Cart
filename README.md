# Flexible Shopping Cart

## Project Description
This is a simple Python project demonstrating Object-Oriented Programming (OOP), focusing on flexible method arguments using `*args`.

The project implements a Shopping Cart that calculates the total price of multiple products using a single method.

## Concepts Covered
- Classes and Objects
- Methods
- `*args`
- Variable-Length Positional Arguments
- Loops
- Return Statement
- Method Overloading-like Behavior in Python

## Features
- Accepts multiple product prices.
- Calculates the total price dynamically.
- Supports different numbers of arguments.
- Uses a single method for multiple calculations.

## Example Usage

```python
class ShoppingCart:
    def calculate_total(self, *args):
        total = 0

        for price in args:
            total += price

        return total
```

## Expected Output

```text
500
1200
2500
```

## Technologies Used
- Python 3
- PyCharm
- Git and GitHub

## Author
Jaky Sheikh