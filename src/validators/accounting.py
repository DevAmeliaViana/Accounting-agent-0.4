import json
from pathlib import Path

PLANO_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "plano_contas.json"

def validar_lancamento(conta_debito: str, conta_credito: str, valor: float) -> tuple[bool, str]:
    """Valida: contas existem no plano e valor é positivo (débito == crédito por construção)."""
    with open(PLANO_PATH, "r", encoding="utf-8") as f:
        contas = {c["codigo"] for c in json.load(f)["contas"]}
    
    if conta_debito not in contas:
        return False, f"Conta de débito {conta_debito} não existe no plano"
    if conta_credito not in contas:
        return False, f"Conta de crédito {conta_credito} não existe no plano"
    if valor <= 0:
        return False, "Valor deve ser positivo"
    return True, "OK"