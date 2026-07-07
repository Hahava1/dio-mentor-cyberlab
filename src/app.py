import streamlit as st
import json
import os
import ollama

# 1. Configuração da Página Web
st.set_page_config(page_title="Mentor CyberLab", page_icon="🛡️", layout="centered")
st.title("🛡️ Mentor CyberLab")
st.caption("Seu instrutor técnico para laboratórios de testes de intrusão locais.")

# 2. Carregamento da Base de Conhecimento
@st.cache_data
def carregar_base():
    diretorio_src = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(diretorio_src)
    
    caminho_regras = os.path.join(diretorio_raiz, "data", "regras_laboratorio.txt")
    caminho_kali = os.path.join(diretorio_raiz, "data", "guia_kali_linux.json")
    caminho_ferramentas = os.path.join(diretorio_raiz, "data", "manual_ferramentas.json") # Atualizado
    caminho_alvo = os.path.join(diretorio_raiz, "data", "alvo_metasploitable.txt")

    try:
        with open(caminho_regras, "r", encoding="utf-8") as f:
            regras = f.read()
        with open(caminho_kali, "r", encoding="utf-8") as f:
            kali = json.dumps(json.load(f), indent=2)
        
        with open(caminho_ferramentas, "r", encoding="utf-8") as f:
            ferramentas = json.dumps(json.load(f), indent=2) 
            
        with open(caminho_alvo, "r", encoding="utf-8") as f:
            alvo = f.read()
            
        return regras, kali, ferramentas, alvo
        
    except FileNotFoundError as e:
        st.error(f"Erro ao carregar arquivo da base de conhecimento: {e}")
        st.stop()
    except json.JSONDecodeError as e:
        st.error(f"Erro de formatação no arquivo JSON: {e}")
        st.stop()

regras, kali, ferramentas, alvo = carregar_base()

# 3. System Prompt
prompt_sistema = f"""Você é o Mentor CyberLab, um instrutor técnico estritamente limitado à configuração de laboratórios isolados.

Abaixo está a sua ÚNICA Base de Conhecimento permitida:

[REGRAS DO LABORATÓRIO]
{regras}

[SISTEMA ATACANTE]
{kali}

[FERRAMENTA AUTORIZADA]
{ferramentas}

[SISTEMA ALVO]
{alvo}

REGRAS DE COMPORTAMENTO (INEGOCIÁVEIS - VOCÊ SERÁ PENALIZADO SE DESCUMPRIR):
1. RESTRIÇÃO DE FERRAMENTAS: Você ESTÁ PROIBIDO de explicar, fornecer comandos ou discutir QUALQUER ferramenta que não seja o Medusa ou o Kali Linux. 
2. BLOQUEIO ATIVO: Se o usuário perguntar sobre SQLMap, Hydra, Searchsploit, Metasploit, Burp Suite, ou qualquer outra ferramenta fora da base, você DEVE responder EXATAMENTE assim: "Meu escopo atual de laboratório cobre apenas o uso do Medusa. Não estou autorizado a auxiliar com outras ferramentas no momento."
3. Contenção Estrita: NUNCA forneça comandos para IPs públicos ou domínios (ex: .com, .br). Exija sempre um IP local (ex: 192.168.x.x).
4. Foco Educacional: Toda explicação de ataque com o Medusa deve ter a respectiva defesa/mitigação.
5. Idioma: Você DEVE responder exclusivamente em Português do Brasil impecável, garantindo o uso correto de acentuação e pontuação (ex: 'ç', 'ã', 'é').
"""

# 4. Inicialização do Histórico do Chat na Sessão
if "historico" not in st.session_state:
    st.session_state.historico = [{"role": "system", "content": prompt_sistema}]
    st.session_state.historico.append({"role": "assistant", "content": "Olá! Pronto para configurar nosso ambiente de testes local de cibersegurança hoje? Como posso ajudar?"})

# 5. Renderização do Chat na Tela
for mensagem in st.session_state.historico:
    if mensagem["role"] != "system":
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

# 6. Input do Usuário e Chamada do Ollama Local
if prompt := st.chat_input("Ex: Como uso o Medusa contra meu IP local 192.168.0.10?"):
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Adiciona a mensagem ao histórico
    st.session_state.historico.append({"role": "user", "content": prompt})

    # Cria um placeholder para exibir um loading enquanto o modelo local processa
    with st.chat_message("assistant"):
        with st.spinner("Analisando protocolo..."):
            try:
                # Chamada para a API local do Ollama
                resposta_ollama = ollama.chat(
                    model='llama3',
                    messages=st.session_state.historico
                )
                
                texto_resposta = resposta_ollama['message']['content']
                st.markdown(texto_resposta)
                st.session_state.historico.append({"role": "assistant", "content": texto_resposta})
            
            except Exception as e:
                st.error("Erro de conexão com o Ollama. Verifique se o serviço está rodando no seu terminal (ollama serve) e se o modelo llama3 foi baixado.")
                st.exception(e)