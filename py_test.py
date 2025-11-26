import pytest

from lr5 import *
from sorts import *

@pytest.mark.parametrize("a,expected", [
    (2, 2),
    (3, 5),
    (3, 6),
])
def test_fact(a, expected):
    assert fact(a) == expected

@pytest.mark.parametrize("a, b, expected", [
    (3, 2, 1),
    (5, 1, 2),
    (6, 4, 0),
])

def test_fib(a, b,  expected):
    assert fib(a)[b] == expected

@pytest.mark.parametrize("a,b, sign ,expected", [
    (1, 2, '+', 3),
    (2, 5, '-', 7),
    (2, 1, '*', 0),
])

def test_calc(a, b, sign, expected):
    assert calc(a, b, sign) == expected

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 1.5),
    (2, 5, 7),
    (2, 1, 0),
])

def test_sred(a, b, expected):
    assert sred([a, b]) == expected

@pytest.mark.parametrize("a,expected", [
    (7777, 1),
    (84748, 0),
    (2, 1),
])

def test_lucky(a, expected):
    assert lucky(a) == expected

@pytest.mark.parametrize("a, expected", [
    ([30, 54, 87, 38, 56], [30, 38, 54, 56, 87]),
    ([30, 54, 87, 38, 56], [30, 38, 55, 56, 87]),
    # ([]),
])

def test_bubble_sort(a, expected):
    assert bubble_sort(a) == expected

@pytest.mark.parametrize("a, expected", [
    ([30, 54, 87, 38, 56], [30, 38, 54, 56, 87]),
    ([30, 54, 87, 38, 56], [30, 38, 55, 56, 87]),
])

def test_selection_sort(a, expected):
    assert selection_sort(a) == expected

@pytest.mark.parametrize("a, expected", [
    ([30, 54, 87, 38, 56], [30, 38, 54, 56, 87]),
    ([30, 54, 87, 38, 56], [30, 38, 55, 56, 87]),
])
def test_heap_sort(a, expected):
    assert heap_sort(a) == expected

@pytest.mark.parametrize("a, expected", [
    ([30, 54, 87, 38, 56], [30, 38, 54, 56, 87]),
    ([30, 54, 87, 38, 56], [30, 38, 55, 56, 87]),
])

def test_insertion_sort(a, expected):
    assert insertion_sort(a) == expected

@pytest.mark.parametrize("a, expected", [
    ([30, 54, 87, 38, 56], [30, 38, 54, 56, 87]),
    ([30, 54, 87, 38, 56], [30, 38, 55, 56, 87]),
])

def test_merge_sort(a, expected):
    assert merge_sort(a) == expected


