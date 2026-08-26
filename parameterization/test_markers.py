import pytest

@pytest.mark.smoke
def test_login_admin():
    assert True
    print("this is smoke test")

@pytest.mark.slow
def test_login_superuser():
    assert True
    print("this is slow test")


@pytest.mark.regression
def test_login_normaluser():
    assert True
    print("this is regression test")
