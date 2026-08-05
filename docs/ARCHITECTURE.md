# NefiSpec Architecture

## Visão Geral

NefiSpec é uma plataforma RPA **multi-tenant** e **spec-driven** para validação e reconciliação de notas fiscais. A arquitetura é construída sobre:

- **Python 3.10+**: Backend resiliente
- **Neo4j**: Banco de dados em grafo para relacionamentos complexos
- **Playwright**: Automação de processos RPA
- **Streamlit**: Dashboard interativo
- **Pydantic**: Validação de dados rigorosa

## Componentes Principais

### 1. Core Engine (`src/core/engine.py`)

Orquestra fluxos de execução e gerencia o ciclo de vida das operações RPA:

```
Execução RPA
├─ Criar (PENDENTE)
├─ Processar (Validar especificações)
├─ Reconciliar (Comparar fontes)
└─ Finalizar (CONFIRMADA|DIVERGENCIA|ERRO)
```

### 2. Database Layer (`src/database/neo4j_client.py`)

Gerencia a persistência em Neo4j:

- **Nós**: Execução, NotaFiscal, Item, Divergência
- **Relacionamentos**: CONTÉM, DIVERGENCIA, REQUER_CONFIRMACAO
- **Queries Cypher**: Análises de relacionamentos

### 3. Models & Schemas (`src/models/schemas.py`)

Define contratos de dados com Pydantic:

```python
- StatusExecucao: PENDENTE, CONFIRMADA, DIVERGENCIA, CONFIRMACAO_JA_REALIZADA
- Execucao: Orquestra uma rodada de validação
- NotaFiscal: Nota com itens e divergências detectadas
- Item: Linha individual de uma NF
- Divergencia: Ocorrência de inconsistência
```

### 4. Connectors (`src/connectors/`)

Adaptadores para diferentes fontes:

#### Saniagro (`saniagro/automation.py`)
- Automação via Playwright
- Extração de notas fiscais
- Validação conforme specs

#### Rodopar (`rodopar/views.py`)
- Extração via SQL views
- Integração direta com banco
- Dados estruturados de referência

### 5. Dashboard (`src/dashboard/app.py`)

Interface Streamlit para:
- Monitoramento de execuções
- Visualização de divergências
- Gestão de configurações
- Relatórios e analytics

## Fluxo de Dados

```
┌─────────────────┐
│  Connector      │  (Saniagro/Rodopar)
│  (RPA ou SQL)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Engine          │  Orquestra e valida
│ (Core Logic)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Neo4j           │  Persiste grafo
│ (Database)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Dashboard       │  Visualiza resultados
│ (Streamlit)     │
└─────────────────┘
```

## Multi-Tenancy

Cada tenant é isolado:

- **Separação lógica**: Campo `tenant` em cada entidade
- **Segregação de dados**: Queries filtragem por tenant
- **Escalabilidade**: Múltiplas execuções simultâneas

## Segurança

- ✅ Validação rigorosa com Pydantic
- ✅ Logging estruturado
- ✅ Variáveis de ambiente (.env)
- ✅ Isolamento de tenant
- ✅ Trato de erros com early returns

## Próximas Fases

### Fase 2: Validação Avançada
- [ ] Rules engine para specs customizadas
- [ ] Divergência inteligente com IA
- [ ] Webhooks para notificações

### Fase 3: Escalabilidade
- [ ] Filas assíncronas (Celery)
- [ ] Cache distribuído (Redis)
- [ ] Clusters Neo4j
