import pytest
from ecommerce import calcular_preco_final




def test_preco_invalido():
    with pytest.raises(ValueError):
        calcular_preco_final(0)




def test_sem_cupom_com_frete():
    resultado = calcular_preco_final(100)
    assert resultado == 120  




def test_cupom_promo10():
    resultado = calcular_preco_final(100, cupom="PROMO10")
    assert resultado == pytest.approx(110)  





def test_cupom_promo20():
    resultado = calcular_preco_final(200, cupom="PROMO20")
    assert resultado == pytest.approx(180)  




def test_cupom_invalido():
    resultado = calcular_preco_final(100, cupom="INVALIDO")
    assert resultado == 120  




def test_frete_gratis_parametro():
    resultado = calcular_preco_final(100, frete_gratis=True)
    assert resultado == 100  




def test_frete_gratis_por_valor():
    resultado = calcular_preco_final(600)
    assert resultado == 600  




def test_limite_500_exato():
    resultado = calcular_preco_final(500)
    assert resultado == 520  