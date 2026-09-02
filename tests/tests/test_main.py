from src.main import Calculadora
import pytest
from unittest.mock import patch

def test_add():
    x,y = 2,4
    x,y = 2,4
    calc = Calculadora()

    result = calc.adicao(x,y)

    assert 6 == result

def test_divisao_correta():
    x,y = 2,2
    calc = Calculadora()

    result = calc.divisao(x,y)

    assert 1 == result

@patch("src.main.chamada_para_modelo_generativo_fake")
def test_calculo_complexo(mock, calc):
    mock.return_value = " 7"
    text = "Qual é a raiz quadrada de 49"

    resposta = calc.calculo_complexo(text)