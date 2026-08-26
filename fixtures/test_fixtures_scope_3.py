import pytest
import time

@pytest.fixture(scope="module")
def dbconnection():
    print("settng up db connection")
    print("connecting to db")
    time.sleep(2)

    yield "db connection established"

    print("tearing down db connection")


class TestDBConnection:
    def test_db_1(self,dbconnection):
        print("this is first test")


    def test_db_2(self,dbconnection):
        print("this is second test")

class TestDBConnection1:
    def test_db_3(self,dbconnection):
        print("this is first test")


    def test_db_4(self,dbconnection):
        print("this is second test")