import pytest
from calculator import add


def test_add_positive_numbers():
    """Test adding two positive numbers."""
    assert add(5, 3) == 8
    assert add(10, 7) == 17


def test_add_negative_numbers():
    """Test adding two negative numbers."""
    assert add(-5, -3) == -8
    assert add(-10, -7) == -17


def test_add_positive_negative():
    """Test adding a positive and a negative number."""
    assert add(5, -3) == 2
    assert add(-5, 3) == -2
    assert add(10, -10) == 0


def test_add_zero():
    """Test adding with zero."""
    assert add(5, 0) == 5
    assert add(0, 5) == 5
    assert add(0, 0) == 0


def test_add_floats():
    """Test adding floating point numbers."""
    assert add(3.5, 2.1) == pytest.approx(5.6)
    assert add(0.1, 0.2) == pytest.approx(0.3)  # Using pytest.approx for float comparison
    assert add(-1.5, 2.7) == pytest.approx(1.2)


def test_add_large_numbers():
    """Test adding large numbers."""
    assert add(1000000, 2000000) == 3000000


if __name__ == "__main__":
    pytest.main()