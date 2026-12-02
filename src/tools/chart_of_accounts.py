import json
from pathlib import Path
from langchain_core.tools import tool

PLANO_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "plano_contas.json"

@tool
def consultar_plano_contas(termo_busca: str = "") -> str:
    """Consulta o plano de contas simplificado. Retorna JSON com contas que contenham o termo (ou todas se vazio)."""
    try:
        with open(PLANO_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        contas = data["contas"]
        if termo_busca:
            termo = termo_busca.lower()
            contas = [c for c in contas if termo in c["nome"].lower() or termo in c["codigo"]]
        return json.dumps(contas, ensure_ascii=False)
    except Exception as e:
        return f"ERRO ao consultar plano de contas: {str(e)}"