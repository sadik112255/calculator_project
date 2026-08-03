"""
Operations module containing mathematical functions.
"""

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

def calculate_percentage(value: float, percentage: float) -> float:
    """Return the given percentage of a value."""
    return (value * percentage) / 100
