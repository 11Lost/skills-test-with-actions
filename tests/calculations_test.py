
import pytest
import math

import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from calculations import area_of_circle, get_nth_fibonacci
# Circle tests
def test_area_of_circle():
    assert area_of_circle(5) == math.pi * 25

def test_area_of_circle_zero():
    assert area_of_circle(0) == 0

def test_area_of_circle_negative():
    with pytest.raises(ValueError):
        area_of_circle(-5)


# Fibonacci tests
def test_fibonacci_zero():
    assert get_nth_fibonacci(0) == 0

def test_fibonacci_one():
    assert get_nth_fibonacci(1) == 1

def test_fibonacci_positive():
    assert get_nth_fibonacci(6) == 8

def test_fibonacci_negative():
    with pytest.raises(ValueError):
        get_nth_fibonacci(-1)

