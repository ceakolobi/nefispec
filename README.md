# NefiSpec 🚀

**Plataforma RPA Multi-Tenant Spec-Driven**

Uma solução moderna para automação de processos robóticos (RPA) alimentada por Neo4j e Vibe Coding, especialmente projetada para validação e reconciliação de notas fiscais.

---

## Características

✨ **Multi-Tenant**: Suporte simultâneo para múltiplos clientes com isolamento completo  
🚀 **Spec-Driven**: Especificações versionadas guiam validações automáticas  
📊 **Neo4j Graph DB**: Armazena relacionamentos complexos entre execuções e notas  
🤖 **RPA Automation**: Playwright para automação de navegadores e Saniagro  
📈 **Dashboard Real-Time**: Streamlit para monitoramento interativo  
🔐 **Pydantic Validation**: Validação rigorosa de dados em entrada

---

## Stack Técnico

- **Backend**: Python 3.10+
- **Database**: Neo4j 5.17+ (Graph Database)
- **Automation**: Playwright (Browser RPA)
- **Web UI**: Streamlit
- **Validation**: Pydantic v2
- **Container**: Docker Compose
- **Logging**: Loguru

---

## Instalação Rápida

### 1. Clonar Repositório

\`\`\`bash
git clone https://github.com/ceakolobi/nefispec.git
cd nefispec
\`\`\`

### 2. Configurar Ambiente

\`\`\`bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar .env com suas credenciais
# NEO4J_PASSWORD=sua_senha_aqui
\`\`\`

### 3. Iniciar Docker (Neo4j)

\`\`\`bash
docker-compose up -d
\`\`\`

Aguarde ~40s para Neo4j estar pronto. Acesse: http://localhost:7474

### 4. Instalar Dependências

\`\`\`bash
python -m venv venv

# Windows
venv\\Scripts\\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
\`\`\`

### 5. Executar Engine

\`\`\`bash
python -m src.main
\`\`\`

### 6. Iniciar Dashboard

\`\`\`bash
streamlit run src/dashboard/app.py
\`\`\`

Dashboard disponível em: http://localhost:8501

---

## Arquitetura

```
┌──────────────────────────────────────────────┐
│         NefiSpec Platform                    │
├──────────────────────────────────────────────┤
│                                              │
│  ┌─────────────────────────────────────┐   │
│  │  Connectors Layer                   │   │
│  │  ├─ Saniagro (Playwright RPA)      │   │
│  │  └─ Rodopar (SQL Views)            │   │
│  └────────────────┬────────────────────┘   │
│                   │                         │
│  ┌────────────────▼────────────────────┐   │
│  │  Core Engine                        │   │
│  │  ├─ Execução Manager               │   │
│  │  ├─ Spec Validator                 │   │
│  │  └─ Divergence Detector            │   │
│  └────────────────┬────────────────────┘   │
│                   │                         │
│  ┌────────────────▼────────────────────┐   │
│  │  Persistence Layer                  │   │
│  │  └─ Neo4j (Graph Database)         │   │
│  └────────────────┬────────────────────┘   │
│                   │                         │
│  ┌────────────────▼────────────────────┐   │
│  │  Dashboard (Streamlit)              │   │
│  │  ├─ Real-time Monitoring            │   │
│  │  ├─ Divergence Analysis             │   │
│  │  └─ Configuration                   │   │
│  └─────────────────────────────────────┘   │
│                                              │
└──────────────────────────────────────────────┘
```

---

## Estrutura de Pastas

\`\`\`
nefispec/
├── docs/
│   ├── ARCHITECTURE.md          # Documentação técnica
│   └── specs/
│       └── saniagro_v04.md      # Spec do Saniagro
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   └── engine.py            # Engine principal
│   ├── database/
│   │   ├── __init__.py
│   │   └── neo4j_client.py      # Cliente Neo4j
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py           # Pydantic schemas
│   ├── connectors/
│   │   ├── saniagro/
│   │   │   ├── __init__.py
│   │   │   └── automation.py    # RPA Saniagro
│   │   └── rodopar/
│   │       ├── __init__.py
│   │       └── views.py         # SQL Rodopar
│   ├── dashboard/
│   │   ├── __init__.py
│   │   └── app.py               # Dashboard Streamlit
│   └── main.py                  # Ponto de entrada
├── .env.example                 # Variáveis de exemplo
├── .gitignore                   # Git ignore
├── docker-compose.yml           # Configuração Docker
├── requirements.txt             # Dependências Python
├── LICENSE                      # MIT License
└── README.md                    # Este arquivo
\`\`\`

---

## Uso

### Criar uma Execução

\`\`\`python
from src.database.neo4j_client import Neo4jClient
from src.core.engine import NefiSpecEngine
from src.models.schemas import NotaFiscal, Item

# Conectar
neo4j = Neo4jClient("bolt://localhost:7687", "neo4j", "password")
engine = NefiSpecEngine(neo4j)

# Criar execução
execucao = engine.criar_execucao("saniagro", "exec_001")

# Adicionar nota
nf = NotaFiscal(
    numero="123456",
    serie="A",
    data_emissao=datetime.now(),
    fornecedor="Fornecedor X",
    valor_total=5000.00,
    itens=[Item(numero=1, descricao="Produto", quantidade=10, 
                valor_unitario=500, valor_total=5000)]
)
engine.adicionar_nota_fiscal("exec_001", nf)

# Finalizar
engine.finalizar_execucao("exec_001", StatusExecucao.CONFIRMADA)
\`\`\`

---

## Acessar Neo4j Browser

Após iniciar Docker:

- **URL**: http://localhost:7474
- **Usuário**: neo4j
- **Senha**: password (mude em .env para produção)

Exemplo de query:

\`\`\`cypher
MATCH (e:Execucao)-[:CONTÉM]->(nf:NotaFiscal)
RETURN e, nf
\`\`\`

---

## Troubleshooting

### Neo4j não conecta

\`\`\`bash
# Verificar se container está rodando
docker-compose ps

# Ver logs
docker-compose logs neo4j

# Reiniciar
docker-compose restart neo4j
\`\`\`

### Playwright não encontra navegador

\`\`\`bash
# Instalar dependências do Playwright
playwright install
\`\`\`

### Erro de importação

Certifique-se de que:
1. Está em `/nefispec` (raiz do projeto)
2. Venv está ativado
3. Dependencies instaladas: `pip install -r requirements.txt`

---

## Roadmap

- ✅ Arquitetura base
- ✅ Engine RPA
- ✅ Neo4j integration
- ✅ Connector Saniagro
- ⏳ Spec validator avançado
- ⏳ Webhook notifications
- ⏳ Multi-specs suporte
- ⏳ CI/CD pipeline
- ⏳ Kubernetes deployment

---

## Contribuindo

1. Fork o repositório
2. Crie uma branch: `git checkout -b feature/sua-feature`
3. Commit: `git commit -m "feat: descrição"`
4. Push: `git push origin feature/sua-feature`
5. Abra um Pull Request

---

## Licença

MIT License - veja [LICENSE](LICENSE) para detalhes.

---

## Contato & Support

- **Email**: kolobi2013cf@gmail.com
- **Issues**: GitHub Issues
- **Docs**: `/docs` folder

---

**Desenvolvido com ❤️ por Antum Technologies**
