import pytest
from calculator import divide


def test_divide_positive_numbers():
    """Test dividing two positive numbers."""
    assert divide(10, 2) == 5
    assert divide(15, 3) == 5
    assert divide(7, 2) == 3.5


def test_divide_negative_numbers():
    """Test dividing two negative numbers."""
    assert divide(-10, -2) == 5
    assert divide(-15, -3) == 5


def test_divide_positive_negative():
    """Test dividing a positive and a negative number."""
    assert divide(10, -2) == -5
    assert divide(-10, 2) == -5
    assert divide(15, -3) == -5
    assert divide(-15, 3) == -5


def test_divide_by_one():
    """Test dividing by one."""
    assert divide(5, 1) == 5
    assert divide(-5, 1) == -5
    assert divide(0, 1) == 0


def test_divide_zero():
    """Test dividing zero by a number."""
    assert divide(0, 5) == 0
    assert divide(0, -5) == 0


def test_divide_floats():
    """Test dividing floating point numbers."""
    assert divide(3.5, 2.0) == pytest.approx(1.75)
    assert divide(0.3, 0.1) == pytest.approx(3.0)  # Using pytest.approx for float comparison
    assert divide(-1.5, 2.0) == pytest.approx(-0.75)


def test_divide_large_numbers():
    """Test dividing large numbers."""
    assert divide(1000000, 1000) == 1000
    assert divide(2000000, 2) == 1000000


def test_divide_by_zero():
    """Test division by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)
    
    with pytest.raises(ZeroDivisionError):
        divide(-5, 0)
        
    with pytest.raises(ZeroDivisionError):
        divide(0, 0)


def test_divide_identity():
    """Test dividing a number by itself."""
    assert divide(5, 5) == 1
    assert divide(-5, -5) == 1
    assert divide(3.14, 3.14) == pytest.approx(1.0)


if __name__ == "__main__":
    pytest.main()