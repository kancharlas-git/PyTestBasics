import pytest
import time

@pytest.fixture(scope="function")
def dbconnection():
    print("settng up db connection")
    print("connecting to db")
    time.sleep(2)

    yield "db connection established"

    print("tearing down db connection")


def test_db_1(dbconnection):
    print("this is first test")


def test_db_2(dbconnection):
    print("this is second test")