from src.main import minha_soma

def test_minha_soma():

    x,y = 2,4
    result = minha_soma(x,y)

    assert 6 == result