import pytest

@pytest.fixture
def dbconnection():
    print("settng up db connection")
    print("connecting to db")

    yield "db connection established"

    print("tearing down db connection")


def test_db_1(dbconnection):
    print("this is first test")


def test_db_2(dbconnection):
    print("this is second test")