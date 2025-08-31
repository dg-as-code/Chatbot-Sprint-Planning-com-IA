def validar_campos_historia(historia):
    """
    Valida se uma história possui todos os campos obrigatórios.
    """
    campos = {"titulo", "descricao", "valor_negocio", "esforco", "risco"}
    if not campos.issubset(historia.keys()):
        return False, f"História faltando campos: {historia}"
    return True, None

def validar_lista_historias(historias):
    """
    Valida uma lista de histórias.
    """
    for h in historias:
        valido, erro = validar_campos_historia(h)
        if not valido:
            return False, erro
    return True, None

def validar_estimar_inputs(historia):
    """
    Valida os campos necessários para estimativa via IA.
    """
    campos = {"titulo", "descricao"}
    if not campos.issubset(historia.keys()):
        return False, f"História faltando campos para estimativa: {historia}"
    return True, None