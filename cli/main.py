from core.backlog import priorizar_backlog
from ai.estimador import estimar_historia, estimar_planning_poker
from ai.organizador import organizar_sprint
import ollama

client = ollama.Client()
modelo = "gemma3:latest"
pull = client.pull(modelo)

def coletar_historias():
    historias = []
    print("Adicione histórias ao backlog.")
    print("Para finalizar, deixe o campo 'Título da história' em branco e pressione ENTER.\n\n")
    while True:
        titulo = input("Título da história: ")
        if not titulo:
            break
        descricao = input("\nDescrição: ")
        historia = {"titulo": titulo, "descricao": descricao}
        
        # Estimar via IA
        estimativas = estimar_historia(historia)
        if "error" in estimativas:
            print(f"Erro na estimativa: {estimativas['error']}")
            continue
        historia.update(estimativas)
        historias.append(historia)
        print(f"\n\nEstimativas IA: Esforço={historia['esforco']}, Valor={historia['valor_negocio']}, Risco={historia['risco']}\n\n")
    return historias

def main():
    print("==== Sprint Planning Bot ====\n\n")
    historias = coletar_historias()
    if not historias:
        print("Nenhuma história adicionada.")
        return

    print("\nBacklog priorizado:")
    backlog = priorizar_backlog(historias)
    if isinstance(backlog, dict) and not backlog.get("success", True):
        print(f"Erro: {backlog.get('error', 'Erro desconhecido')}")
        return

    contador = 1
    for h in backlog:
        prioridade = h['prioridade'] if 'prioridade' in h else None # type: ignore
        try:
            prioridade_fmt = f"{(prioridade):.2f}"
        except (TypeError, ValueError):
            prioridade_fmt = "N/A"
        print(f"{contador}. {h.get('titulo', 'Sem Título')} (Prioridade: {prioridade_fmt})") # type: ignore
        contador += 1

    while True:
        capacidade_str = input("\nCapacidade de pontos por sprint: ")
        try:
            capacidade = int(capacidade_str)
            if capacidade > 0:
                break
            else:
                print("Por favor, insira um número positivo.")
        except ValueError:
            print("Entrada inválida. Por favor, insira um número inteiro.")


    dados = {"historias": backlog, "capacidade": capacidade} # type: ignore
    organizacao = organizar_sprint(dados)
    print("\nSugestão de organização de sprints pela IA:")
    print(organizacao.get("organizacao_sprint", organizacao.get("error", "Erro na organização.")))

    historia = {
        "titulo": "Login do usuário",
        "descricao": "Como usuário, quero fazer login para acessar minhas informações."
    }
    resultado = estimar_planning_poker(historia)
    print(resultado)

    # Retorno padrão em caso de erro
    return {"success": False, "error": "Mensagem de erro"}

if __name__ == "__main__":
    main()