from calc import add,substract,multiply
import pytest

def test_addition_postive_numbers():
    assert add(2,3) == 5

def test_addition_negative_numbers():
    assert add(-2,-3) == -5

@pytest.mark.parametrize("a,b,expected",[
    (2,5,7),
    (-2,-5,-7),
    (0,0,0)
],ids=["positive nmbers","negative numbers","zero numbers"])
def test_add(a,b,expected):
    assert add(a,b)==expected
    print(f"Test add has passed for inputs {a},{b} and expected result is {expected}")



@pytest.mark.parametrize("a,b,expected",[
    pytest.param(2,5,-3,id="positive numbers"),
    pytest.param(-2,-5,3, id="negative numbers"),
    pytest.param(0,0,0,id="zero numbers")
])
def test_substract(a,b,expected):
    assert substract(a,b)==expected
    print(f"Test sunstract has passed for inputs {a},{b} and expected result is {expected}")