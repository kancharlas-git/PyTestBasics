import pytest

@pytest.fixture(scope="session")
def browser():
    print("setting up browser fixture")
    b={"name": "chromium","version":"100","plaform":"windows"}

    yield b

    print("tearing down browser fixture")


@pytest.fixture(scope="module")
def page(browser):
    print("setting up page fixture"+ "with browser: "+browser["name"])
    p={"url": "https://example.com","title":"Example Domain"}
    
    yield p
    
    print("tearing down page fixture")