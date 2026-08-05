"""
Engine principal do NefiSpec.
Orquestra fluxos de RPA multi-tenant alimentados por specs.
"""
import logging
from typing import Optional, List
from datetime import datetime
from src.models.schemas import Execucao, StatusExecucao, NotaFiscal
from src.database.neo4j_client import Neo4jClient


logger = logging.getLogger(__name__)


class NefiSpecEngine:
    """Engine principal que orquestra execuções RPA."""
    
    def __init__(self, neo4j_client: Neo4jClient):
        """
        Inicializa o engine.
        
        Args:
            neo4j_client: Cliente Neo4j configurado
        """
        self.neo4j = neo4j_client
        self.execucoes: dict = {}
    
    def criar_execucao(self, tenant: str, execution_id: str) -> Execucao:
        """
        Cria uma nova execução.
        
        Args:
            tenant: Identificador do tenant
            execution_id: ID único da execução
            
        Returns:
            Nova instância de Execucao
        """
        execucao = Execucao(
            id=execution_id,
            tenant=tenant,
            timestamp_inicio=datetime.now(),
            status=StatusExecucao.PENDENTE
        )
        
        # Persiste no Neo4j
        node_id = self.neo4j.create_node("Execucao", {
            "exec_id": execution_id,
            "tenant": tenant,
            "timestamp_inicio": execucao.timestamp_inicio.isoformat(),
            "status": execucao.status.value
        })
        
        self.execucoes[execution_id] = execucao
        logger.info(f"Execução criada: {execution_id} (nó Neo4j: {node_id})")
        return execucao
    
    def adicionar_nota_fiscal(self, execution_id: str, nf: NotaFiscal) -> None:
        """
        Adiciona uma nota fiscal a uma execução.
        
        Args:
            execution_id: ID da execução
            nf: NotaFiscal a ser adicionada
        """
        if execution_id not in self.execucoes:
            logger.error(f"Execução não encontrada: {execution_id}")
            return
        
        execucao = self.execucoes[execution_id]
        execucao.notas_fiscais.append(nf)
        execucao.total_divergencias += len(nf.divergencias)
        
        logger.info(f"Nota fiscal {nf.numero} adicionada à execução {execution_id}")
    
    def finalizar_execucao(self, execution_id: str, status: StatusExecucao) -> None:
        """
        Finaliza uma execução.
        
        Args:
            execution_id: ID da execução
            status: Status final
        """
        if execution_id not in self.execucoes:
            logger.error(f"Execução não encontrada: {execution_id}")
            return
        
        execucao = self.execucoes[execution_id]
        execucao.timestamp_fim = datetime.now()
        execucao.status = status
        
        logger.info(f"Execução finalizada: {execution_id} com status {status.value}")
    
    def obter_execucao(self, execution_id: str) -> Optional[Execucao]:
        """Recupera uma execução pelo ID."""
        return self.execucoes.get(execution_id)
