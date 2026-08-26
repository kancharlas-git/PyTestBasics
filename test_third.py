import pytest;

def test_first():
    assert 1==1
    print("test_first passed")

class TestThird:
    def test_third_string_comparision(self):
        assert "hello" == "hello"
        assert "low" in "hello"
        print("test_third_string_comparison failed")