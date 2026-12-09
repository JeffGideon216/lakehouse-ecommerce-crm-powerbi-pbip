# Dashboard E-commerce & CRM — Power BI (PBIP / TMDL)

Projeto de Business Intelligence em **Power BI** (formato **PBIP / TMDL**) para acompanhamento de **Vendas E-commerce**, **Funil de CRM** e **Pagamentos/Inadimplência**, consumindo tabelas já tratadas da camada `gold` do catálogo `projeto_crm_ecommerce` no Databricks.

---

## Estrutura do Projeto

```text
power-bi-databricks/
├── Dashboard Ecomerce.pbip              # Ponto de entrada do projeto Power BI Desktop
├── Dashboard Ecomerce.Report/           # Definição de páginas, visuais e tema do relatório
├── Dashboard Ecomerce.SemanticModel/    # Modelo semântico em formato TMDL (tabelas, relacionamentos, M)
├── docs/
│   └── modelo-dados.md                  # Documentação das tabelas, colunas e relacionamentos
├── scripts/
│   └── validar_modelo_tmdl.py           # Validação estrutural automática dos arquivos TMDL
├── tests/
│   └── test_modelo_tmdl.py              # Teste automatizado de integridade do modelo TMDL
├── .gitignore                           # Exclusões de cache Power BI (.pbi) e ambiente Python
├── pyproject.toml                       # Dependências de validação gerenciadas via uv
├── uv.lock
└── README.md
```

> **Nota sobre os arquivos `.pbip`:** `Dashboard Ecomerce.pbip`, `Dashboard Ecomerce.Report/` e `Dashboard Ecomerce.SemanticModel/` ficam na raiz para preservar as referências relativas originais do Power BI Desktop (`definition.pbir`) e a integração padrão de projetos PBIP.

---

## Modelo Semântico

As tabelas são importadas via Power Query (`DatabricksMultiCloud.Catalogs`) diretamente de `projeto_crm_ecommerce.gold`:

- **Dimensões (4):** `dim_calendario`, `dim_clientes`, `dim_produtos`, `dim_vendedores`
- **Fatos (3):** `fato_vendas`, `fato_funil_crm`, `fato_pagamentos`
- **Inteligência de tempo:** Auto Date/Time desativado (`__PBI_TimeIntelligenceEnabled = 0`), utilizando `dim_calendario` marcada como tabela de data oficial (`dataCategory: Time`).

Consulte os detalhes de colunas, tipos e relacionamentos ativos/inativos em [docs/modelo-dados.md](docs/modelo-dados.md).

---

## Como Abrir e Validar

### Abrir o Dashboard no Power BI

Abra o arquivo **`Dashboard Ecomerce.pbip`** diretamente no Power BI Desktop (com suporte a `.pbip` e formato TMDL habilitado).

### Validar o Modelo Semântico (TMDL)

Sincronize o ambiente virtual de validação (`.venv` com Python 3.11 via [uv](https://docs.astral.sh/uv/)) e execute a checagem:

```powershell
uv sync
uv run python scripts/validar_modelo_tmdl.py
uv run pytest
```
