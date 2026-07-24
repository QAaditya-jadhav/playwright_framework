import pytest

def test_firstMethods():
    # l1=[1,2]
    print("35 lakh package1")
    # print(l1[2])

@pytest.mark.order(1)
@pytest.mark.sample 
@pytest.mark.Regression           
def test_2ndMethods():
    print("35 lakh package2")

@pytest.mark.order(3)
def test_3rdMethods():
    print("35 lakh package3")

@pytest.mark.Regression
@pytest.mark.order(2)
def test_4thMethods():
    print("35 lakh package4")

@pytest.mark.skip
def test_5thMethods():
    print("35 lakh package5 mark to skip default in pytest")  