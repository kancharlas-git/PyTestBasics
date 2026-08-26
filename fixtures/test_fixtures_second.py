import pytest

@pytest.fixture
def user():
    return {"name":"sheela","age":22,"city":"bangalore"}


def test_user_name(user):
    assert user["name"]=="sheela"
    print(f"test_user_name passed for user {user['name']}")
  

def test_user_age(user):
    assert user["age"]==22
    print(f"test_user_age passed for user {user['age']}")

def test_user_city(user):
    assert user["city"]=="bangalore"
    print(f"test_user_city passed for user {user['city']}")