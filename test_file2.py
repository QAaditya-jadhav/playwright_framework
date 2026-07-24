import pytest

@pytest.fixture(scope="session")
def understandinf_fixtures_once():
    print("35 Lakh package is hereonly once for session")

@pytest.fixture(scope="function")
def understanding_fixtures_everytime_beforeTC():
    print("35 Lakh package is here everytime before eery test case")

def test_understandinf_fixtures1(understandinf_fixtures_once,understanding_fixtures_everytime_beforeTC):
    print("35 Lakh package is here1")

def test_understandinf_fixtures2(understanding_fixtures_everytime_beforeTC):
    print("35 Lakh package is here2")
