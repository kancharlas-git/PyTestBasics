import pytest;

def test_first():
    assert 1==1
    print("test_first passed")

def test_first_string_comparison():
    assert "hello" == "hello"
    assert "hell" in "hello"
    print("test_first_string_comparison passed")


def test_second_string_comparison():
    assert "hello" != "world"
    assert "low" in "hello"
    print("test_second_string_comparison failed")