"""
Cliente Neo4j para gerenciar conexões e operações de grafo.
"""
from typing import Optional, List, Dict, Any
import logging
from neo4j import GraphDatabase, Session
from neo4j.exceptions import Neo4jError


logger = logging.getLogger(__name__)


class Neo4jClient:
    """Cliente para interagir com banco de dados Neo4j."""
    
    def __init__(self, uri: str, user: str, password: str):
        """
        Inicializa o cliente Neo4j.
        
        Args:
            uri: URL de conexão (bolt://...)
            user: Usuário Neo4j
            password: Senha Neo4j
        """
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self._verify_connection()
    
    def _verify_connection(self) -> None:
        """Verifica a conexão com o servidor Neo4j."""
        try:
            with self.driver.session() as session:
                session.run("RETURN 1")
            logger.info("✓ Conexão Neo4j estabelecida com sucesso")
        except Neo4jError as e:
            logger.error(f"✗ Erro ao conectar ao Neo4j: {e}")
            raise
    
    def close(self) -> None:
        """Fecha a conexão com o banco de dados."""
        self.driver.close()
        logger.info("Conexão Neo4j fechada")
    
    def create_node(self, label: str, properties: Dict[str, Any]) -> str:
        """
        Cria um novo nó no grafo.
        
        Args:
            label: Rótulo do nó (ex: 'Execucao', 'NotaFiscal')
            properties: Dicionário de propriedades
            
        Returns:
            ID do nó criado
        """
        with self.driver.session() as session:
            result = session.run(
                f"CREATE (n:{label} $props) RETURN id(n) as node_id",
                props=properties
            )
            node_id = result.single()["node_id"]
            logger.info(f"Nó {label} criado: {node_id}")
            return node_id
    
    def create_relationship(self, from_id: int, to_id: int, rel_type: str, 
                           properties: Optional[Dict] = None) -> None:
        """
        Cria um relacionamento entre dois nós.
        
        Args:
            from_id: ID do nó de origem
            to_id: ID do nó de destino
            rel_type: Tipo de relacionamento (ex: 'CONTÉM', 'DIVERGENCIA')
            properties: Propriedades do relacionamento
        """
        query = f"""
        MATCH (a) WHERE id(a) = $from_id
        MATCH (b) WHERE id(b) = $to_id
        CREATE (a)-[r:{rel_type} $props]->(b)
        RETURN type(r) as rel_type
        """
        
        with self.driver.session() as session:
            result = session.run(query, from_id=from_id, to_id=to_id, 
                               props=properties or {})
            rel = result.single()
            logger.info(f"Relacionamento {rel['rel_type']} criado")
    
    def get_node(self, node_id: int) -> Optional[Dict]:
        """Recupera um nó pelo ID."""
        with self.driver.session() as session:
            result = session.run(
                "MATCH (n) WHERE id(n) = $id RETURN n",
                id=node_id
            )
            record = result.single()
            return dict(record["n"]) if record else None
    
    def query(self, cypher: str, parameters: Optional[Dict] = None) -> List[Dict]:
        """
        Executa uma query Cypher customizada.
        
        Args:
            cypher: Query Cypher
            parameters: Parâmetros da query
            
        Returns:
            Lista de resultados
        """
        with self.driver.session() as session:
            result = session.run(cypher, parameters or {})
            return [dict(record) for record in result]
