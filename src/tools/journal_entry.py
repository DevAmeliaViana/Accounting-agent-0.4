from langchain_core.tools import tool
from datetime import datetime

@tool
def registrar_lancamento(
    conta_debito: str,
    conta_credito: str,
    valor: float,
    historico: str,
    justificativa: str
) -> str:
    """Registra um lançamento contábil em partidas dobradas. Retorna confirmação com os dados."""
    if valor <= 0:
        return "ERRO: valor deve ser positivo"
    if not conta_debito or not conta_credito:
        return "ERRO: contas de débito e crédito são obrigatórias"
    
    lancamento = {
        "data_registro": datetime.now().isoformat(),
        "conta_debito": conta_debito,
        "conta_credito": conta_credito,
        "valor": valor,
        "historico": historico,
        "justificativa": justificativa
    }
    return f"LANCAMENTO_REGISTRADO: {lancamento}"