import pytest
import os
import sys

# 把项目根目录（demo-python）加到 sys.path 里
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.math_utils import add, multiply, average, is_prime


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6


def test_average_normal():
    assert average([1, 2, 3]) == 2
    assert average([10, 20]) == 15


def test_average_empty_list():
    with pytest.raises(ValueError):
        average([])


@pytest.mark.parametrize(
    "n, expected",
    [
        (2, True),
        (3, True),
        (4, False),
        (17, True),
        (18, False),
        (1, False),
        (0, False),
        (-5, False),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) == expected
