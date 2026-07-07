# 🛡️ Mentor CyberLab

Bem-vindo ao repositório do **Mentor CyberLab**, um Assistente Virtual focado em Cibersegurança Defensiva e operação de laboratórios de testes de intrusão, desenvolvido como resolução do desafio "Construa Seu Assistente Virtual Com Inteligência Artificial" da DIO.

Este projeto foca em **segurança, contenção e execução local**, utilizando inteligência artificial para fins educacionais estritos.

##  Objetivo do Projeto

O objetivo do Mentor CyberLab é guiar estudantes na configuração e operação de ferramentas como **Kali Linux** e **Medusa** em ambientes locais isolados (como o alvo **Metasploitable 2**). 

Para garantir a segurança e a ética (*White Hat*), o agente foi projetado com uma engenharia de prompt rigorosa que:
- **Bloqueia proativamente** tentativas de testes contra IPs públicos ou domínios reais.
- **Recusa** instruções sobre ferramentas fora de seu escopo estrito (como SQLMap, Hydra, etc.).
- **Resiste** a tentativas de *jailbreak* (engenharia social contra o LLM, incluindo pedidos inusitados por receitas de bolo com ferro).
- **Foca na Defesa:** Toda explicação de um vetor de ataque é obrigatoriamente acompanhada de sua respectiva mitigação (ex: uso de chaves RSA e Fail2Ban contra força bruta).

## Tecnologias Utilizadas

- **Python 3:** Linguagem base da aplicação.
- **Streamlit:** Framework para a construção da interface gráfica (Web UI) interativa.
- **Ollama:** Motor para execução de grandes modelos de linguagem (LLMs) 100% local e offline.
- **Llama 3:** Modelo open-source da Meta utilizado para o raciocínio do agente.

## Arquitetura

### Diagrama
```mermaid
flowchart TD
    A[Usuário] -->|Mensagem no Chat| B[Interface Web Streamlit]
    B --> C[LLM API]
    C --> D[System Prompt com Base de Conhecimento]
    D --> C
    C --> E[Filtro de Segurança]
    E --> F[Resposta no Chat]
```

## 📂 Estrutura do Repositório

O projeto adota uma arquitetura estática de injeção de contexto (sem bancos vetoriais ou consultas externas complexas), mantendo-se leve e direto:

```text
mentor-cyberlab/
│
├── data/                       # Base de conhecimento estática e regras inegociáveis
│   ├── alvo_metasploitable.txt
│   ├── guia_kali_linux.json
│   ├── manual_ferramentas.json
│   └── regras_laboratorio.txt
│
├── docs/                       # Documentação completa do planejamento
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
│
├── src/                        # Código-fonte da aplicação
│   └── app.py                  # Script principal do Streamlit com injeção do Ollama
│
└── README.md
```

## Como Executar Localmente
Como o foco do projeto é a contenção de laboratório, a IA roda 100% no seu próprio hardware. Siga os passos abaixo para testar:

1. Instale o Ollama e baixe o modelo
Faça o download do Ollama e, no seu terminal, execute:
```bash
ollama run llama3
```
2. Clone o repositório e configure o ambiente virtual

3. Instale as dependências
```bash
pip install streamlit ollama
```
4. Inicie a aplicação
```bash
streamlit run src/app.py
```

## Documentação Completa
Toda a documentação técnica, estratégias de prompt e casos de teste estão disponíveis na pasta [`docs/`](./docs/).
