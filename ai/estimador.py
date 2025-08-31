import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "gemma3:latest"

def estimar_historia(historia):
    """
    Usa IA para estimar esforço, valor de negócio e risco de uma história.
    Espera um dicionário com 'titulo' e 'descricao'.
    """
    prompt = (
        f"Considere a seguinte história de usuário:\n"
        f"Título: {historia.get('titulo')}\n"
        f"Descrição: {historia.get('descricao')}\n"
        "Estime os seguintes valores (de 1 a 10) e responda no formato:\n"
        "Esforço: <valor>\nValor de Negócio: <valor>\nRisco: <valor>"
    )
    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        resp = requests.post(OLLAMA_URL, json=data, timeout=300)
        resp.raise_for_status()
        resposta = resp.json().get("response", "")
        # Parse simples da resposta da IA
        estimativas = {}
        for linha in resposta.splitlines():
            if "Esforço:" in linha:
                estimativas["esforco"] = int(''.join(filter(str.isdigit, linha)))
            if "Valor de Negócio:" in linha:
                estimativas["valor_negocio"] = int(''.join(filter(str.isdigit, linha)))
            if "Risco:" in linha:
                estimativas["risco"] = int(''.join(filter(str.isdigit, linha)))
        return estimativas if estimativas else {"error": "Não foi possível extrair estimativas da IA."}
    except Exception as e:
        return {"error": f"Erro na estimativa via IA: {e}"}

def estimar_planning_poker(historia):
    """
    Usa IA para sugerir uma estimativa de Planning Poker para uma história.
    Retorna um valor típico da sequência de Fibonacci usada em Planning Poker.
    """
    prompt = (
        f"Considere a seguinte história de usuário:\n"
        f"Título: {historia.get('titulo')}\n"
        f"Descrição: {historia.get('descricao')}\n"
        "Sugira uma estimativa de Planning Poker (1, 2, 3, 5, 8, 13, 21, 34, 55, 89) para o esforço dessa história. "
        "Responda apenas com o número sugerido."
    )
    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        resp = requests.post(OLLAMA_URL, json=data, timeout=300)
        resp.raise_for_status()
        resposta = resp.json().get("response", "").strip()
        # Tenta converter a resposta para inteiro
        try:
            poker_point = int(resposta)
        except ValueError:
            poker_point = resposta  # Retorna a resposta bruta se não for número
        return {"planning_poker": poker_point}
    except Exception as e:
        return {"error": f"Erro na estimativa Planning Poker via IA: {e}"}