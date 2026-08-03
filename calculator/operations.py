"""
Operations module containing mathematical functions.
"""

import math


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the division result. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def power(base: float, exponent: float) -> float:
    """Return base raised to power exponent."""
    return base ** exponent


def modulus(a: float, b: float) -> float:
    """Return remainder of division. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot perform modulus by zero.")
    return a % b


def square_root(a: float) -> float:
    """Return the square root of a number. Raises ValueError if a < 0."""
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(a)


def calculate_percentage(value: float, percentage: float) -> float:
    """Return the given percentage of a value."""
    return (value * percentage) / 100


def factorial(n: int) -> int:
    """Return factorial of a non-negative integer. Raises ValueError if negative or not integer."""
    if n < 0 or not float(n).is_integer():
        raise ValueError("Factorial requires a non-negative integer.")
    return math.factorial(int(n))

def calculate_percentage(value: float, percentage: float) -> float:
    """Return the given percentage of a value."""
    return (value * percentage) / 100
