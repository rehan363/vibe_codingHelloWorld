import pytest
from calculator import multiply


def test_multiply_positive_numbers():
    """Test multiplying two positive numbers."""
    assert multiply(5, 3) == 15
    assert multiply(10, 7) == 70


def test_multiply_negative_numbers():
    """Test multiplying two negative numbers."""
    assert multiply(-5, -3) == 15
    assert multiply(-10, -7) == 70


def test_multiply_positive_negative():
    """Test multiplying a positive and a negative number."""
    assert multiply(5, -3) == -15
    assert multiply(-5, 3) == -15
    assert multiply(10, -10) == -100


def test_multiply_by_zero():
    """Test multiplying with zero."""
    assert multiply(5, 0) == 0
    assert multiply(0, 5) == 0
    assert multiply(0, 0) == 0


def test_multiply_floats():
    """Test multiplying floating point numbers."""
    assert multiply(3.5, 2.0) == pytest.approx(7.0)
    assert multiply(0.1, 0.2) == pytest.approx(0.02)  # Using pytest.approx for float comparison
    assert multiply(-1.5, 2.0) == pytest.approx(-3.0)


def test_multiply_large_numbers():
    """Test multiplying large numbers."""
    assert multiply(1000000, 2000000) == 2000000000000


def test_multiply_by_one():
    """Test multiplying by one."""
    assert multiply(5, 1) == 5
    assert multiply(1, 5) == 5
    assert multiply(-5, 1) == -5
    assert multiply(1, -5) == -5
    assert multiply(0, 1) == 0
    assert multiply(1, 0) == 0


if __name__ == "__main__":
    pytest.main()