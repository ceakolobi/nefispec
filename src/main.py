"""
Ponto de entrada principal da plataforma NefiSpec.
"""
import logging
import os
from dotenv import load_dotenv
from src.database.neo4j_client import Neo4jClient
from src.core.engine import NefiSpecEngine
from src.models.schemas import Execucao, StatusExecucao


# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def main():
    """Função principal."""
    logger.info("=" * 60)
    logger.info("Iniciando NefiSpec Platform")
    logger.info("=" * 60)
    
    # Conectar ao Neo4j
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD", "password")
    
    try:
        neo4j_client = Neo4jClient(neo4j_uri, neo4j_user, neo4j_password)
    except Exception as e:
        logger.error(f"Erro ao conectar Neo4j: {e}")
        return
    
    # Inicializar engine
    engine = NefiSpecEngine(neo4j_client)
    
    # Exemplo de uso
    logger.info("Criando execução de exemplo...")
    execucao = engine.criar_execucao(tenant="saniagro", execution_id="exec_001")
    logger.info(f"Execução criada: {execucao.id}")
    
    engine.finalizar_execucao("exec_001", StatusExecucao.CONFIRMADA)
    
    logger.info("=" * 60)
    logger.info("NefiSpec Platform iniciada com sucesso")
    logger.info("=" * 60)
    
    neo4j_client.close()


if __name__ == "__main__":
    main()
