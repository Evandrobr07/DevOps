def calcular_total(itens, desconto_percentual=0, cupom=""):
    """
    Calcula o total de uma compra.

    Cada item representa uma tupla no formato:
    (preco_unitario, quantidade)
    """
    
    if not 0 <= desconto_percentual <= 100:
        
        raise ValueError("O desconto precisa estar entre 0 e 100.")

    if cupom.lower().strip() == "devops":
        desconto_percentual += 10
    elif cupom != "":
        raise ValueError("Cupom Inválido!")

    if desconto_percentual > 100:
        desconto_percentual = 100

    subtotal = sum(
        preco_unitario * quantidade
        for preco_unitario, quantidade in itens
    )
        
    total = subtotal * (1- desconto_percentual/100) 

    return round(total, 2)