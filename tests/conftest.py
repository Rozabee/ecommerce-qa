import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return "https://fakestoreapi.com"

@pytest.fixture(scope="session")
def session():
    with requests.Session() as s:
        yield s