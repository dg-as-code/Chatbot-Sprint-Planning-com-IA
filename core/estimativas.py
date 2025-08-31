def calcular_wsjf(valor_negocio, tempo_trabalho, risco, oportunidade):
    """
    Calcula o WSJF (Weighted Shortest Job First) para uma história.
    WSJF = (Valor de Negócio + Oportunidade) / (Tempo de Trabalho + Risco)
    """
    denominador = tempo_trabalho + risco
    if denominador == 0:
        denominador = 1  # evita divisão por zero
    wsjf = (valor_negocio + oportunidade) / denominador
    return wsjf

def estimar_esforco(historia):
    """
    Retorna uma estimativa de esforço baseada nos dados da história.
    """
    # Exemplo: retorna o campo 'esforco' ou calcula baseado em outros campos
    return historia.get('esforco', 1)

def estimar_valor(historia):
    """
    Retorna uma estimativa de valor de negócio baseada nos dados da história.
    """
    return historia.get('valor_negocio', 1)

def estimar_risco(historia):
    """
    Retorna uma estimativa de risco baseada nos dados da história.
    """
    return historia.get('risco', 1)