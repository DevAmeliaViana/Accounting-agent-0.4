# src/main.py
import os
import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI # MUDANÇA AQUI
from src.agent.planner import gerar_plano
from src.agent.executor import executar_plano

load_dotenv()

def main(operacao: str):
    print("=" * 60)
    print("ACCOUNTING AGENT 0.4 - GEMINI EDITION")
    print("=" * 60)
    print(f"\n[OPERAÇÃO] {operacao}\n")

    # MUDANÇA AQUI: Instanciando o Gemini. 
    # Use o modelo 'gemini-1.5-flash' ou 'gemini-2.0-flash' (são rápidos e ótimos para tools)
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)

    # FASE 1: Planejar
    print("[FASE 1] Gerando plano...")
    plano = gerar_plano(operacao, llm)
    print("[PLANO GERADO]")
    for i, etapa in enumerate(plano, 1):
        print(f"  {i}. {etapa}")

    # FASE 2: Executar
    print("\n[FASE 2] Executando plano...")
    resultado = executar_plano(plano, operacao, llm, max_iterations=10)
    
    print("\n[SAÍDA DO EXECUTOR]")
    print(resultado["output"])

    # FASE 3: Salvar evidência
    os.makedirs("logs", exist_ok=True)
    with open("logs/execucao.json", "w", encoding="utf-8") as f:
        json.dump({
            "operacao": operacao,
            "plano": plano,
            "output": resultado["output"],
            "intermediate_steps": [
                {"tool": s[0].tool, "input": s[0].tool_input, "output": s[1]}
                for s in resultado.get("intermediate_steps", [])
            ]
        }, f, ensure_ascii=False, indent=2, default=str)
    print("\n[EVIDÊNCIA] logs/execucao.json salvo.")

if __name__ == "__main__":
    operacao_a = "Pagamento do aluguel do escritório referente a novembro de 2026, no valor de R$ 2.500,00, por transferência bancária."
    main(operacao_a)