# src/agent/executor.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent 
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from src.tools.chart_of_accounts import consultar_plano_contas
from src.tools.journal_entry import registrar_lancamento

EXECUTOR_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """Você é um executor de plano contábil. Execute cada etapa do plano usando as ferramentas disponíveis.
Regras:
- Use 'consultar_plano_contas' para buscar contas.
- Use 'registrar_lancamento' para criar o lançamento.
- Se uma ferramenta falhar, informe claramente e tente uma alternativa ou encerre.
- Ao final, retorne o lançamento completo com débito, crédito, valor, histórico e justificativa.
- NUNCA invente códigos de conta que não existam no plano."""),
    ("human", "Plano a executar:\n{plano}\n\nOperação original: {operacao}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# CORRIGIDO A TIPAGEM AQUI
def executar_plano(plano: list[str], operacao: str, llm: ChatGoogleGenerativeAI, max_iterations: int = 10):
    tools = [consultar_plano_contas, registrar_lancamento]
    
    # create_tool_calling_agent funciona perfeitamente com Gemini
    agent = create_tool_calling_agent(llm, tools, EXECUTOR_PROMPT)
    
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=max_iterations,
        handle_parsing_errors=True,
        return_intermediate_steps=True,
    )
    
    plano_texto = "\n".join(f"{i+1}. {e}" for i, e in enumerate(plano))
    resultado = executor.invoke({"plano": plano_texto, "operacao": operacao})
    return resultado
