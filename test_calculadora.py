import pytest

from calculadora import calcular_total


def test_total_sem_desconto():
    itens = [(10.0, 2), (5.0, 1)]

    assert calcular_total(itens) == 25.0


def test_total_com_dez_por_cento_de_desconto():
    itens = [(100.0, 2), (50.0, 1)]

    assert calcular_total(itens, desconto_percentual=10) == 225.0


def test_desconto_invalido():
    with pytest.raises(ValueError):
        calcular_total([(100.0, 1)], desconto_percentual=110)


# === AULA 2 ===
def test_desconto_cupom():
    itens = [(50.0, 1), (25.0, 2)]
    assert calcular_total(itens, cupom="DevOps")

def test_cupom_soma_descontos_existentes():
    itens = [(100.0, 1)]
    total = calcular_total(itens, desconto_percentual=5,cupom="devops")
    assert total == 85.0

def test_cupoms_invalidos():
    with pytest.raises(ValueError):
        calcular_total([100.0, 1], cupom="XPT0")