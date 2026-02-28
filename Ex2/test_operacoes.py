import pytest
from operacoes import (
    somar,
    subtrair,
    multiplicar,
    dividir,
    raiz_quadrada,
    calcular_media,
    eh_par
)


def test_somar():
    assert somar(2, 3) == 5


def test_subtrair():
    assert subtrair(10, 5) == 5


def test_multiplicar():
    assert multiplicar(4, 5) == 20


def test_dividir():
    assert dividir(10, 2) == 5


def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)




def test_raiz_quadrada_valida():
    assert raiz_quadrada(9) == 3


def test_raiz_quadrada_negativa():
    with pytest.raises(ValueError):
        raiz_quadrada(-4)




def test_calcular_media_inteiros():
    assert calcular_media([2, 4, 6]) == 4


def test_calcular_media_floats():
    resultado = calcular_media([0.1, 0.2, 0.3])
    assert resultado == pytest.approx(0.2)


def test_calcular_media_lista_vazia():
    with pytest.raises(ValueError):
        calcular_media([])




def test_eh_par_true():
    assert eh_par(4) is True


def test_eh_par_false():
    assert eh_par(5) is False