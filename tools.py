from datetime import datetime


def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


def subtract_numbers(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b


def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""
    return a * b


def divide_numbers(a: float, b: float) -> float:
    """Divide the first number by the second number."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def get_current_datetime() -> str:
    """Return the current date and time from this computer."""
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


def greet_user(name: str) -> str:
    """Return a personalized greeting for the given name."""
    return f"Hello {name}! Welcome to our AI Agent."
