import pytest
import time

@pytest.fixture
def dbconnection():
    print("settng up db connection")
    print("connecting to db")
    time.sleep(2)

    yield "db connection established"

    print("tearing down db connection")
