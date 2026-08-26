import pytest

def test_user_name():
    user={"name":"sheela","age":22,"city":"bangalore"}
    assert user["name"]=="sheela"
    print(f"test_user_name passed for user {user['name']}")

def test_user_age():
    user={"name":"sheela","age":22,"city":"bangalore"}
    assert user["age"]==22
    print(f"test_user_age passed for user {user['age']}")

def test_user_city():
    user={"name":"sheela","age":22,"city":"bangalore"}
    assert user["city"]=="bangalore"
    print(f"test_user_city passed for user {user['city']}")