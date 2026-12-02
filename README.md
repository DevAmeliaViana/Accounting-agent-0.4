# 🤖 Accounting Agent 0.4

**Desafio do Ciclo 1 — Engenharia de Agentes em Produção (I2A2 Brasil)**

Este projeto implementa um agente de Inteligência Artificial capaz de interpretar operações contábeis em texto livre, planejar as etapas necessárias e executar o lançamento contábil em partidas dobradas utilizando a arquitetura **LangChain** e o modelo **Google Gemini**.

## 🎯 O que o agente faz

O agente foi projetado para resolver o seguinte fluxo:
1.  **Recebe** uma operação contábil em linguagem natural (ex: *"Pagamento de aluguel no valor de R$ 2.500,00"*).
2.  **Planeja** explicitamente uma lista ordenada de etapas para resolver o problema (Fase 1).
3.  **Executa** o plano utilizando *Function Calling* (Ferramentas) em um *Agent Loop* (Fase 2).
4.  **Valida** o resultado com código determinístico (sem depender do LLM para a validação final).
5.  **Entrega** o lançamento completo (Débito, Crédito, Valor, Histórico e Justificativa) e salva as evidências em log.

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python 3.12
*   **Framework de Agentes:** LangChain (v1.x) com `langchain-classic` para compatibilidade do AgentExecutor.
*   **LLM:** Google Gemini (`gemini-3.5-flash-lite`).
*   **Validação:** Pydantic e código Python determinístico.
*   **Ambiente:** `python-dotenv` para gestão de chaves de API.

## 🚀 Como Executar o Projeto

Siga os passos abaixo para rodar o agente na sua máquina.

### 1. Pré-requisitos
*   Python 3.10 ou superior instalado.
*   Uma chave de API do Google Gemini (obtida gratuitamente no [Google AI Studio](https://aistudio.google.com/app/apikey)).

### 2. Clonar o Repositório
```bash
git clone https://github.com/DevAmeliaViana/Accounting-agent-0.4.git
cd Accounting-agent-0.4

3. Criar e Ativar o Ambiente Virtual
bash

# Criar o ambiente
python -m venv venv

# Ativar (Linux/Mac)
source venv/bin/activate

# Ativar (Windows)
venv\Scripts\activate

4. Instalar as Dependências
bash

pip install -r requirements.txt

5. Configurar a Chave de API

Crie um arquivo chamado .env na raiz do projeto e adicione a sua chave:
env

GOOGLE_API_KEY=sua-chave-aqui-do-google-ai-studio

(Nota: O arquivo .env está no .gitignore e não é enviado ao repositório por segurança).
6. Executar o Agente
bash

python -m src.main


📸 Evidências de Execução

Abaixo está o log real da execução do agente resolvendo a Operação A (Pagamento de aluguel). O log demonstra o planejamento, a chamada das ferramentas e a validação determinística.
text

============================================================
ACCOUNTING AGENT 0.4 - GEMINI EDITION
============================================================

[OPERAÇÃO] Pagamento do aluguel do escritório referente a novembro de 2026, no valor de R$ 2.500,00, por transferência bancária.

[FASE 1] Gerando plano...
[PLANO GERADO]
  1. Consultar o plano de contas para identificar a conta de despesa de aluguel no ativo circulante ou resultado
  2. Consultar o plano de contas para identificar a conta do banco utilizada para a transferencia
  3. Registrar o lancamento a debito na conta de Despesa de Aluguel no valor de R$ 2.500,00
  4. Registrar o lancamento a credito na conta de Bancos Conta Movimento no valor de R$ 2.500,00

[FASE 2] Executando plano...

> Entering new AgentExecutor chain...
Invoking: `consultar_plano_contas` with `{'termo_busca': 'aluguel'}`
[{"codigo": "4.1.2", "nome": "Despesa com aluguel", "grupo": "Despesa"}]

Invoking: `consultar_plano_contas` with `{'termo_busca': 'banco'}`
[{"codigo": "1.1.2", "nome": "Bancos conta movimento", "grupo": "Ativo"}]

Invoking: `registrar_lancamento` with `{'historico': 'Pagamento do aluguel do escritório referente a novembro de 2026, por transferência bancária.', 'valor': 2500, 'conta_credito': '1.1.2 - Bancos conta movimento', 'justificativa': 'Registro contábil do pagamento de aluguel (despesa) com saída de recursos de bancos conta movimento.', 'conta_debito': '4.1.2 - Despesa com aluguel'}`

LANCAMENTO_REGISTRADO: {'data_registro': '2026-12-02T17:09:16.898800', 'conta_debito': '4.1.2 - Despesa com aluguel', 'conta_credito': '1.1.2 - Bancos conta movimento', 'valor': 2500.0, 'historico': 'Pagamento do aluguel do escritório referente a novembro de 2026, por transferência bancária.', 'justificativa': 'Registro contábil do pagamento de aluguel (despesa) com saída de recursos de bancos conta movimento.'}

> Finished chain.

[SAÍDA DO EXECUTOR]
O plano foi executado com sucesso. Seguem os dados do lançamento contábil registrado:
- Débito: 4.1.2 - Despesa com aluguel
- Crédito: 1.1.2 - Bancos conta movimento
- Valor: R$ 2.500,00
- Histórico: Pagamento do aluguel do escritório referente a novembro de 2026, por transferência bancária.
- Justificativa: Registro contábil do pagamento de aluguel (despesa) com saída de recursos de bancos conta movimento.

[EVIDÊNCIA] logs/execucao.json salvo.

Nota: O aviso UserWarning: Model 'gemini-3.5-flash-lite' uses fixed sampling defaults é esperado e não afeta a execução, pois o modelo do Gemini ignora o parâmetro temperature nesta versão.


📂 Estrutura do Projeto

text

Accounting-agent-0.4/
├── data/
│   └── plano_contas.json      # A "fonte da verdade" com as contas contábeis
├── logs/
│   └── execucao.json          # Evidência gerada após a execução do agente
├── src/
│   ├── agent/
│   │   ├── planner.py         # Agente que gera o plano (Fase 1)
│   │   └── executor.py        # Agente que executa o plano com tools (Fase 2)
│   ├── tools/
│   │   ├── chart_of_accounts.py # Ferramenta: consultar_plano_contas
│   │   └── journal_entry.py     # Ferramenta: registrar_lancamento
│   ├── validators/
│   │   └── accounting.py      # Validação determinística das contas
│   └── main.py                # Script principal que orquestra tudo
├── .env                       # Suas credenciais (NÃO versionado)
├── .gitignore                 # Arquivos ignorados pelo Git
└── requirements.txt           # Dependências do projeto


🧠 Como o Agente Funciona (Arquitetura)

    Planner (src/agent/planner.py): Recebe a operação e usa o Gemini para gerar um plano em formato JSON (lista de strings). O prompt instrui o modelo a ser direto e focado em contabilidade.

    Executor (src/agent/executor.py): Utiliza o AgentExecutor do LangChain. Ele recebe o plano e as ferramentas (consultar_plano_contas e registrar_lancamento). O LLM decide qual ferramenta chamar, em qual ordem, e com quais argumentos.

    Loop e Encerramento: O agente roda em loop até que o LLM decida que a tarefa terminou ou até atingir o limite de max_iterations=10. O parâmetro handle_parsing_errors=True garante que o agente não trave se o LLM alucinar um formato inválido.

    Validação (src/validators/accounting.py): Após o agente registrar o lançamento, uma função Python pura lê o JSON do plano de contas e verifica se as contas usadas realmente existem e se o valor é positivo. Isso é a auditoria determinística exigida no edital.

📝 Exemplo de Operação Resolvida

Input:

    "Pagamento do aluguel do escritório referente a novembro de 2026, no valor de R$ 2.500,00, por transferência bancária."

Output gerado pelo Agente:

    Débito: 4.1.2 - Despesa com aluguel

    Crédito: 1.1.2 - Bancos conta movimento

    Valor: R$ 2.500,00

    Histórico: Pagamento do aluguel do escritório referente a novembro de 2026, por transferência bancária.

    Justificativa: Registro contábil do pagamento de aluguel (despesa) com saída de recursos de bancos conta movimento.


📜 Licença

Este projeto foi desenvolvido para fins educacionais como parte do desafio do curso I2A2 Brasil. Licença MIT.
