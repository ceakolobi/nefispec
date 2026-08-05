"""
Pydantic schemas para NefiSpec.
Define os modelos de dados com validação automática.
"""
from enum import Enum
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class StatusExecucao(str, Enum):
    """Estados possíveis de uma execução."""
    PENDENTE = "PENDENTE"
    CONFIRMADA = "CONFIRMADA"
    DIVERGENCIA = "DIVERGENCIA"
    CONFIRMACAO_JA_REALIZADA = "CONFIRMACAO_JA_REALIZADA"
    ERRO = "ERRO"


class Item(BaseModel):
    """Representação de um item em nota fiscal."""
    numero: int
    descricao: str
    quantidade: float
    valor_unitario: float
    valor_total: float
    
    class Config:
        json_schema_extra = {
            "example": {
                "numero": 1,
                "descricao": "Produto X",
                "quantidade": 10.5,
                "valor_unitario": 100.00,
                "valor_total": 1050.00
            }
        }


class Divergencia(BaseModel):
    """Registro de divergência encontrada."""
    tipo: str = Field(..., description="Tipo de divergência: quantidade, valor, etc")
    descricao: str
    valor_esperado: Optional[str] = None
    valor_encontrado: Optional[str] = None
    severidade: str = Field(default="media", description="baixa, media ou alta")


class NotaFiscal(BaseModel):
    """Representação de uma nota fiscal."""
    numero: str
    serie: str
    data_emissao: datetime
    fornecedor: str
    valor_total: float
    itens: List[Item]
    divergencias: List[Divergencia] = []
    
    class Config:
        json_schema_extra = {
            "example": {
                "numero": "123456",
                "serie": "A",
                "data_emissao": "2026-01-15T10:30:00",
                "fornecedor": "Fornecedor A",
                "valor_total": 5000.00,
                "itens": [
                    {
                        "numero": 1,
                        "descricao": "Produto X",
                        "quantidade": 10,
                        "valor_unitario": 500.00,
                        "valor_total": 5000.00
                    }
                ],
                "divergencias": []
            }
        }


class Execucao(BaseModel):
    """Representação de uma execução do RPA."""
    id: str
    tenant: str
    timestamp_inicio: datetime
    timestamp_fim: Optional[datetime] = None
    status: StatusExecucao = StatusExecucao.PENDENTE
    notas_fiscais: List[NotaFiscal] = []
    total_divergencias: int = 0
    mensagem_erro: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "exec_123",
                "tenant": "saniagro",
                "timestamp_inicio": "2026-01-15T10:00:00",
                "timestamp_fim": "2026-01-15T10:45:00",
                "status": "CONFIRMADA",
                "total_divergencias": 2
            }
        }
