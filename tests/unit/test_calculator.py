import pytest
from src.calculator import add, subtract, multiply, divide, power, modulo, InvalidInputError, UnsupportedOperationError


def test_add_two_numbers():


    assert add(1, 2) == 3


    assert add(0, 0) == 0


    assert add(-1, 1) == 0


    assert add(-1, -1) == -2


    assert add(1.5, 2.5) == 4.0





def test_subtract_two_numbers():
    assert subtract(5, 3) == 2


    assert subtract(10, 4) == 6


    assert subtract(0, 0) == 0


    assert subtract(1, 2) == -1


    assert subtract(-1, -1) == 0


    assert subtract(2.5, 1.5) == 1.0





def test_multiply_two_numbers():
    assert multiply(6, 7) == 42


    assert multiply(2, 0) == 0


    assert multiply(-1, 5) == -5


    assert multiply(-2, -3) == 6


    assert multiply(2.5, 2) == 5.0





def test_divide_two_numbers():
    assert divide(10, 2) == 5


    assert divide(5, 2) == 2.5


    assert divide(-10, 2) == -5


    assert divide(10, -2) == -5


    assert divide(0, 5) == 0


    assert divide(5, 0) == 0 # Division by zero returns 0 as per FR-006


    assert divide(-5, 0) == 0


    assert divide(0.0, 0.0) == 0.0 # FR-006





def test_power_two_numbers():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -1) == 0.5
    assert power(4, 0.5) == 2
    assert power(-2, 3) == -8
    assert power(-2, 2) == 4


def test_modulo_two_numbers():
    assert modulo(10, 3) == 1
    assert modulo(7, 2) == 1
    assert modulo(10, 5) == 0
    assert modulo(-10, 3) == 2
    assert modulo(10, -3) == -2
    assert modulo(5.5, 2) == 1.5


def test_invalid_numeric_input():


    with pytest.raises(InvalidInputError, match="Input must be numeric"):


        add("a", 2)


    with pytest.raises(InvalidInputError, match="Input must be numeric"):


        add(1, "b")





def test_empty_input():


    with pytest.raises(InvalidInputError, match="Input must be numeric and not empty"):


        add(None, 2)


    with pytest.raises(InvalidInputError, match="Input must be numeric and not empty"):


        add(1, None)





def test_add_does_not_raise_unsupported_operation_error_for_valid_input():


    try:


        add(1, 2)


    except UnsupportedOperationError:


        pytest.fail("UnsupportedOperationError raised for valid input")





def test_add_raises_invalid_input_error_for_non_numeric_types_not_unsupported_operation_error():


    with pytest.raises(InvalidInputError):


        # Ensure it raises InvalidInputError, not UnsupportedOperationError


        add("text", 5)