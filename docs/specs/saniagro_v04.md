# Especificação Saniagro v0.4

## Visão Geral

Especificação para integração e validação de notas fiscais da plataforma Saniagro.

## Campos Obrigatórios

### Nota Fiscal

| Campo | Tipo | Validação | Exemplo |
|-------|------|-----------|---------|
| `numero` | String | Não vazio, 1-20 chars | "123456" |
| `serie` | String | Máximo 5 chars | "A" |
| `data_emissao` | DateTime | ISO 8601 | "2026-01-15T10:30:00" |
| `fornecedor` | String | Não vazio | "Fornecedor X" |
| `valor_total` | Float | >= 0 | 5000.00 |

### Item

| Campo | Tipo | Validação | Exemplo |
|-------|------|-----------|---------|
| `numero` | Int | >= 1 | 1 |
| `descricao` | String | Não vazio | "Produto X" |
| `quantidade` | Float | > 0 | 10.5 |
| `valor_unitario` | Float | > 0 | 100.00 |
| `valor_total` | Float | >= 0 | 1050.00 |

## Regras de Validação

### Verificação de Integridade

1. **Soma de itens**: `sum(itens.valor_total) == nf.valor_total`
   - Tolerância: ±0.01

2. **Quantidade vs Unitário**:
   - `item.valor_total ≈ item.quantidade × item.valor_unitario`
   - Tolerância: ±0.01

3. **Dados Duplicados**:
   - Não permitir NFe duplicadas no mesmo dia
   - Validar hash da NF

### Verificação de Divergências

Classificação de divergências encontradas:

- **BAIXA**: Diferença de arredondamento < 0.05
- **MEDIA**: Descrepância de valor 0.05 - 10.00
- **ALTA**: Divergência > 10.00 ou quantidade errada

## Estados de Execução

```
PENDENTE
    ↓
CONFIRMADA (sem divergências)
    ou
DIVERGENCIA (com inconsistências)
    ou
CONFIRMACAO_JA_REALIZADA (já reconciliada)
```

## Exemplo de Payload

```json
{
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
```

## Changelog

### v0.4 (2026-01)
- Adicionado campo de divergências
- Suporte para tolerâncias de arredondamento
- Estados CONFIRMACAO_JA_REALIZADA

### v0.3 (2025-12)
- Validação básica de NF
- Suporte para múltiplos itens

### v0.1 (2025-11)
- Inicial
