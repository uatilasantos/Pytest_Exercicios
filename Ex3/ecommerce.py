def calcular_preco_final(preco_base, cupom=None, frete_gratis=False):
    if preco_base <= 0:
        raise ValueError("O preço base deve ser maior que zero")

    preco_final = preco_base

    # cupom
    if cupom == "PROMO10":
        preco_final *= 0.90
    elif cupom == "PROMO20":
        preco_final *= 0.80
    elif cupom is not None:
        # cupom inválido
        pass

    if frete_gratis or preco_final > 500:
        frete = 0
    else:
        frete = 20

    return preco_final + frete