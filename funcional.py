"""
Semana 3 — Reescrevendo com programação funcional

Funções puras, sem estado e sem alterar os dados recebidos.
"""

from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {"cesta_basica": 0.0, "reduzido": 0.10, "padrao": 0.25}

Item = namedtuple(
    "Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1]
)


def aliquota(categoria):
    """Retorna a alíquota da categoria. ValueError se não existir."""
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria inválida: {categoria}")
    return ALIQUOTAS[categoria]


def imposto_item(item):
    """Imposto de uma unidade, arredondado, vezes a quantidade."""
    por_unidade = round(item.preco * aliquota(item.categoria), 2)
    return round(por_unidade * item.quantidade, 2)


def total_impostos(itens):
    """Soma dos impostos de todos os itens."""
    return round(sum(map(imposto_item, itens)), 2)


def total_compra(itens):
    """Soma de preço x quantidade, mais os impostos."""
    subtotal = sum(map(lambda i: i.preco * i.quantidade, itens))
    return round(subtotal + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria):
    """Nova lista apenas com os itens da categoria."""
    return list(filter(lambda i: i.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente=False):
    """Nova lista ordenada pelo preço unitário."""
    return sorted(itens, key=lambda i: i.preco, reverse=decrescente)


def economia_total(itens):
    """Quanto a mais seria pago se todos tivessem a alíquota padrão."""
    imposto_padrao = sum(
        map(lambda i: round(i.preco * ALIQUOTA_PADRAO, 2) * i.quantidade, itens)
    )
    return round(imposto_padrao - total_impostos(itens), 2)



# ---------------------------------------------------------------
# Semana 4 — Funções de ordem superior
# ---------------------------------------------------------------

def criar_calculadora(aliquota_padrao):
    """Retorna calcular(item) usando outra alíquota padrão."""
    if aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa")

    aliquotas = {
        "cesta_basica": 0.0,
        "reduzido": aliquota_padrao * 0.4,
        "padrao": aliquota_padrao,
    }

    def calcular(item):
        if item.categoria not in aliquotas:
            raise ValueError(f"Categoria inválida: {item.categoria}")
        por_unidade = round(item.preco * aliquotas[item.categoria], 2)
        return round(por_unidade * item.quantidade, 2)

    return calcular


def compor(*funcoes):
    """compor(f, g)(x) == f(g(x)). Sem funções, retorna a identidade."""
    return lambda x: reduce(lambda acc, f: f(acc), reversed(funcoes), x)


def gerar_relatorio(itens):
    """Resumo da compra com valores por categoria, totais e economia."""
    return {
        "por_categoria": {
            categoria: float(total_compra(filtrar_por_categoria(itens, categoria)))
            for categoria in ALIQUOTAS
        },
        "total_impostos": float(total_impostos(itens)),
        "total": float(total_compra(itens)),
        "economia": float(economia_total(itens)),
    }