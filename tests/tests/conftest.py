import pytest
from src.main import Calculadora

@pytest.fixture
def calc():

    return Calculadora()