# Base de Conhecimento

## Dados Utilizados

Descreva se usou os arquivos da pasta `data`, por exemplo:

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `regras_laboratorio.txt` | TXT | Contextualizar interações anteriores |
| `guia_kali_linux.json` | JSON | Personalizar recomendações |
| `manual_medusa.json` | JSON | Fornecer a sintaxe e casos de uso para simulação de força bruta. |
| `alvo_metasploitable.txt` | TXT | Detalhar as vulnerabilidades intencionais do sistema alvo. |

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

Os dados mockados originais focados em finanças foram substituídos por manuais técnicos e regras de cibersegurança defensiva. Os guias foram escritos de forma resumida para otimizar o consumo de tokens pelo modelo de linguagem, mantendo apenas a sintaxe essencial e as diretrizes de mitigação.

---

## Estratégia de Integração

### Como os dados são carregados?
> Descreva como seu agente acessa a base de conhecimento.

Os arquivos de texto e JSON são lidos localmente na inicialização da aplicação web construída com Streamlit. O conteúdo lido é convertido em strings e armazenado no estado da sessão (session_state) ou em variáveis globais no código. Não há uso de mecanismos de busca externa ou bancos de dados complexos; a arquitetura é inteiramente baseada em injeção de contexto local na aplicação web.

### Como os dados são usados no prompt?
> Os dados vão no system prompt? São consultados dinamicamente?

Todo o conteúdo lido dos arquivos da pasta data é concatenado e injetado diretamente no System Prompt (Prompt de Sistema) inicial do agente. O modelo de linguagem utiliza esse bloco de texto fixo como sua única fonte de verdade para responder às interações da pessoa usuária durante a sessão.

---

## Exemplo de Contexto Montado

> Mostre um exemplo de como os dados são formatados para o agente.

```
[REGRAS DO LABORATÓRIO]
- Operação estrita em rede local isolada (Host-only).
- Proibido fornecer comandos para IPs públicos.

[FERRAMENTA: MEDUSA]
- Descrição: Ferramenta de login de força bruta paralela, rápida e modular.
- Alvo ideal no Lab: Metasploitable 2 (IP local).
- Sintaxe Básica: medusa -h [IP_ALVO] -u [USUARIO] -P [LISTA_SENHAS] -M [SERVICO]
- Modos de falha: Falta de dicionário adequado ou bloqueio de tentativas (Fail2Ban).

[SISTEMA ALVO: METASPLOITABLE 2]
- Descrição: Máquina virtual vulnerável por design.
- Serviços ativos: SSH, Telnet, FTP, Apache.
...
```
