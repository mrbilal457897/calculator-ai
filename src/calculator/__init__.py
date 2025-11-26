from typing import Union, Any

class InvalidInputError(ValueError):
    """Raised when input is non-numeric or empty."""
    pass

class UnsupportedOperationError(ValueError):
    """Raised when an unsupported operation is attempted."""
    pass

Number = Union[int, float]

def _validate_numbers(*args: Any) -> None:
    """Helper function to validate if all arguments are valid numbers."""
    for arg in args:
        if not isinstance(arg, (int, float)):
            if arg is None:
                raise InvalidInputError("Input must be numeric and not empty")
            raise InvalidInputError("Input must be numeric")

def add(a: Number, b: Number) -> Number:
    """Adds two numbers."""
    _validate_numbers(a, b)
    return a + b

def subtract(a: Number, b: Number) -> Number:
    """Subtracts two numbers."""
    _validate_numbers(a, b)
    return a - b

def multiply(a: Number, b: Number) -> Number:
    """Multiplies two numbers."""
    _validate_numbers(a, b)
    return a * b

def divide(a: Number, b: Number) -> Number:
    """Divides two numbers. Returns 0 on division by zero."""
    _validate_numbers(a, b)
    if b == 0:
        return 0
    return a / b

def power(base: Number, exponent: Number) -> Number:
    """Raises base to the power of exponent."""
    _validate_numbers(base, exponent)
    return base ** exponent

def modulo(a: Number, b: Number) -> Number:
    """Returns the remainder of the division of a by b."""
    _validate_numbers(a, b)
    return a % b
