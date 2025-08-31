import pandas as pd

def validar_historias(historias):
    """
    Valida se cada história tem os campos esperados.
    """
    campos = {"titulo", "descricao", "valor_negocio", "esforco", "risco"}
    for h in historias:
        if not campos.issubset(h.keys()):
            return False, f"História faltando campos: {h}"
    return True, None

def priorizar_backlog(historias):
    """
    Prioriza o backlog usando a fórmula (Valor de Negócio - Risco) / Esforço.
    Retorna uma lista ordenada de histórias.
    """
    valido, erro = validar_historias(historias)
    if not valido:
        return {"error": erro}

    df = pd.DataFrame(historias)
    df['esforco'] = df['esforco'].apply(lambda x: x if x > 0 else 1)
    df['prioridade'] = (df['valor_negocio'] - df['risco']) / df['esforco']
    df_ordenado = df.sort_values(by='prioridade', ascending=False).reset_index(drop=True)
    return df_ordenado.to_dict(orient='records')