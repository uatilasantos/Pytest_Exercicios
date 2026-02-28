import pytest
from operacoes import somar, subtrair, multiplicar, dividir


def test_somar():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0


def test_subtrair():
    assert subtrair(10, 5) == 5
    assert subtrair(0, 5) == -5


def test_multiplicar():
    assert multiplicar(4, 5) == 20
    assert multiplicar(-2, 3) == -6


def test_dividir():
    assert dividir(10, 2) == 5
    assert dividir(9, 3) == 3


def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)