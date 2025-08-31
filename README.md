## Chatbot para planejamento de sprints com estimativas via IA com Planning Poker.

## Descrição do Projeto

Este projeto é um **chatbot para planejamento de sprints ágeis**, que utiliza **Inteligência Artificial** (IA) para auxiliar equipes de desenvolvimento na estimativa e priorização de histórias de usuário. Integrando o modelo Gemma3 via Ollama, o bot oferece funcionalidades como:

###### O que pode fazer:

- **Estimativas automáticas de esforço, valor de negócio e risco** para cada história.
- **Planning Poker virtual** com sugestões de pontos de esforço baseadas em IA.
- **Priorização do backlog** usando técnicas ágeis (ex: WSJF, MoSCoW).
- **Organização de sprints** considerando capacidade da equipe e agrupamento inteligente das histórias.
- **Interface interativa via terminal** e **API REST** para integração com outras ferramentas.

A estrutura modular do projeto facilita manutenção, testes e expansão, permitindo que equipes agilizem o planejamento de sprints com apoio de IA.

---

### Requisitos

  * Python v3.13 ou superior
  * Ollama instalado no seu computador (Windows/Mac/Linux)
  * Modelo **gemma3** baixado no Ollama (~3GB)

---

### Iniciar Ambiente Virtual (ps)

   cd .vevn\Scripts\

   .\Activate.ps1
   
### Iniciar Ambiente Virtual (sh)

    cd .venv\Scripts\

    source activate


### Instalando Dependencias 

    pyhton install ollama

    python install flask

    python install requests

    python install pandas

    python install jsonify

---

### Utilazar dois terminal;


##### primeiro terminal uso para rodar servidor flask;

    python -m api.server

##### segundo terminal uso para rodar chatbot;

    python -m cli.main

---

### Estrutura
sprint_planning_bot/
│
├── core/                   #Lógica de negócio e validação
│   ├── __init__.py
│   ├── estimativas.py       # Funções de estimativa de esforço, valor, risco
│   ├── backlog.py           # Manipulação e priorização do backlog
│   └── validacao.py         # Validação dos dados das histórias
│
├── ai/                      # Integração com IA (Ollama, LLMs, etc)
│   ├── __init__.py
│   ├── estimador.py         # Funções que usam IA para estimar histórias
│   └── organizador.py       # Funções que usam IA para organizar backlog/sprints
│
├── api/                     # Servidor Flask/FastAPI
│   ├── __init__.py
│   └── server.py            # Endpoints REST para interação externa
│
├── cli/                     # Interface de terminal
│   ├── __init__.py
│   └── main.py              # Chatbot interativo via terminal
│
├── data/                    # Dados persistidos
│   └── backlog.JSON   
│
└── README.md

