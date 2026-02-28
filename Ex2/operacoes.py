import math


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b


def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não existe raiz quadrada real de número negativo")
    return math.sqrt(numero)


def calcular_media(lista_numeros):
    if not lista_numeros:
        raise ValueError("A lista não pode estar vazia")
    return sum(lista_numeros) / len(lista_numeros)



def eh_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False