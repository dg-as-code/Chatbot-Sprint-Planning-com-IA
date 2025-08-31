import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "gemma3:latest"

# Timeout em segundos: (conexão, leitura). Leitura ampliada para modelos mais pesados.
REQUEST_TIMEOUT = (10, 300)

def organizar_sprint(dados):
    """
    Usa IA para sugerir a organização do backlog em sprints.
    Espera um dicionário com 'historias' (lista) e 'capacidade' (int).
    """
    historias = dados.get("historias", [])
    capacidade = dados.get("capacidade", 10)
    prompt = (
        f"Considere o seguinte backlog de histórias de usuário:\n"
    )
    for h in historias:
        prompt += f"- {h.get('titulo', '')} (Esforço: {h.get('esforco', 1)})\n"
    prompt += (
        f"\nSugira uma divisão dessas histórias em sprints, considerando uma capacidade máxima de {capacidade} pontos de esforço por sprint. "
        "Liste os grupos de histórias para cada sprint."
    )
    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"num_predict": 64}
    }
    try:
        resp = requests.post(OLLAMA_URL, json=data, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        resposta = resp.json().get("response", "")
        return {"organizacao_sprint": resposta.strip()}
    except Exception as e:
        return {"error": f"Erro na organização de sprint via IA: {e}"}