import pytest

@pytest.fixture
def application_details():
    return {"url":"https://www.example.com","name":"Example Application"}

@pytest.fixture
def enviroment_details():
    return {"env":"production","version":"1.1"}

def test_application_url(application_details, enviroment_details):
    assert application_details["url"]=="https://www.example.com"
    assert enviroment_details["env"]=="production"
    print(f"test_application_url passed for application {application_details['name']} in {enviroment_details['env']} environment")