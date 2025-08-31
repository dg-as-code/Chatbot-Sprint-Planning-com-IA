from flask import Flask, request, jsonify
from core.backlog import priorizar_backlog
from ai.estimador import estimar_historia
from ai.organizador import organizar_sprint
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/completions"

@app.route('/estimativa', methods=['POST'])
def estimativa():
    """
    Recebe uma história e retorna estimativa de esforço/valor/risco via IA.
    """
    historia = request.get_json()
    
    # Enviar requisição para o OLLAMA
    resp = requests.post(OLLAMA_URL, json=historia, timeout=300)
    
    # Obter o resultado da resposta
    resultado = resp.json()
    
    return jsonify(resultado)

@app.route('/priorizar', methods=['POST'])
def priorizar():
    """
    Recebe uma lista de histórias e retorna backlog priorizado.
    """
    historias = request.get_json()
    resultado = priorizar_backlog(historias)
    return jsonify(resultado)

@app.route('/organizar_sprint', methods=['POST'])
def organizar():
    """
    Recebe backlog e retorna sugestão de sprint (ex: agrupamento por capacidade).
    """
    dados = request.get_json()
    resultado = organizar_sprint(dados)
    return jsonify(resultado)

if __name__ == "__main__":
    app.run(debug=True, port=5000)