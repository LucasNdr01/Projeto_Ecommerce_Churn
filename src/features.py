import numpy as np

def criar_features(dados):
    dados = dados.copy()

    # Evitar divisão por zero
    pedidos = dados['OrderCount'].replace(0, np.nan)

    # Calcular cashback médio por pedido
    dados['cashback_por_pedido'] = (
        dados['CashbackAmount'] / pedidos
    )

    return dados
