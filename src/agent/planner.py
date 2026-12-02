# src/agent/planner.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List

class Plano(BaseModel):
    etapas: List[str] = Field(description="Lista ordenada de etapas a executar")

PLANNER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """Você é um planejador contábil. Dada uma operação em texto livre, gere um plano em etapas ordenadas para:
1. Consultar o plano de contas para identificar as contas corretas.
2. Registrar o lançamento contábil em partidas dobradas.

Cada etapa deve ser uma ação concreta e verificável. Responda APENAS com JSON válido no formato {{"etapas": ["etapa 1", "etapa 2", ...]}}."""),
    ("human", "Operação: {operacao}")
])

def gerar_plano(operacao: str, llm: ChatGoogleGenerativeAI) -> List[str]:
    # A MUDANÇA ESTÁ AQUI: method="json_mode" força o Gemini a responder em JSON puro
    chain = PLANNER_PROMPT | llm.with_structured_output(Plano, method="json_mode")
    resultado = chain.invoke({"operacao": operacao})
    return resultado.etapas