# Lakehouse E-commerce & CRM — Entregando Valor com Negócio e Stack Moderna

> *"Não basta dominar ferramentas se o dado não responder às perguntas do negócio — e não basta conhecer o negócio se ficarmos presos a processos manuais que não escalam."*

Este repositório registra a evolução real de um projeto de **Business Intelligence e Analytics** para **E-commerce, CRM e Financeiro**, construído na prática: enfrentando as dificuldades técnicas de integrar **Databricks Lakehouse**, **Power BI como código (PBIP/TMDL/PBIR)**, **Git** e **automação em Python**, com foco total em **entregar valor mensurável para a tomada de decisão**.

---

## A Jornada: Da Dificuldade à Entrega de Valor

Construir um projeto de dados de ponta a ponta fora da zona de conforto exige superar barreiras reais — de modelagem estrela e limpeza de tabelas automáticas ocultas do Power BI até configuração de certificados Git, organização de repositório e controle de versão em texto puro.

A virada de chave deste projeto foi sair do fluxo tradicional e opaco de *"arrasta e solta"* em `.pbix` único para tratar o BI com **disciplina de engenharia de software** aliada à **visão de negócio**:

- **Em vez de apenas gerar gráficos**, a modelagem separa claramente dimensões e fatos para responder perguntas sobre margem, funil comercial e inadimplência.
- **Em vez de aceitar o modelo inchado**, o *Auto Date/Time* foi desativado (`__PBI_TimeIntelligenceEnabled = 0`), removendo 13 tabelas automáticas desnecessárias e mantendo uma única `dim_calendario` oficial (`dataCategory: Time`).
- **Em vez de depender de conferência manual**, o modelo semântico em **TMDL** é versionado no Git e validado automaticamente com **Python + `pytest`**.

---

## Habilidades de Negócio Aplicadas

Cada tabela consumida da camada **Gold** (`projeto_crm_ecommerce.gold` no Databricks) atende a uma frente estratégica da operação:

### 1. Vendas & Rentabilidade (`fato_vendas`)
- Distinção entre pedidos brutos e **vendas válidas** (`fl_venda_valida`), isolando cancelamentos (`fl_cancelado`) e devoluções (`fl_devolucao`).
- Análise de receita líquida (`valor_liquido`), descontos (`desconto_pct`), custo (`custo_total`) e **lucro bruto** (`lucro_bruto`) por canal, produto e vendedor.

### 2. Eficiência Comercial & Funil CRM (`fato_funil_crm`)
- Acompanhamento do pipeline por origem, etapa, probabilidade (`probabilidade_pct`) e valor estimado (`valor_estimado`).
- Medição do **ciclo de vendas** (`ciclo_dias`) e análise de motivos de perda (`motivo_perda`), utilizando relacionamento ativo por `data_abertura` e inativo por `data_fechamento` (pronto para `USERELATIONSHIP`).

### 3. Saúde Financeira & Pagamentos (`fato_pagamentos`)
- Controle de títulos por forma de pagamento, parcelamento, taxas (`taxa_pct`) e valor líquido recebido (`valor_recebido_liquido`).
- Monitoramento de **atraso** (`dias_atraso`, `fl_atrasado`) e **inadimplência** (`fl_inadimplente`), cruzando vencimento (relacionamento ativo) e pagamento efetivo (relacionamento inativo).

### 4. Visão 360° pelas Dimensões
- **`dim_clientes`**: segmentação, localização (`cidade`, `uf`, `regiao`), histórico de cadastro e status ativo.
- **`dim_produtos`**: catálogo por `sku`, marca, categoria, `nota_olfativa`, custo unitário e margem de tabela.
- **`dim_vendedores`**: metas mensais (`meta_mensal`), cobertura regional e status da equipe.
- **`dim_calendario`**: calendário corporativo único para análises temporais consistentes entre Vendas, CRM e Financeiro.

---

## Stack Moderna Utilizada

| Camada | Tecnologia / Padrão | Papel no Projeto |
| :--- | :--- | :--- |
| **Lakehouse (Origem)** | **Databricks** (`projeto_crm_ecommerce.gold`) | Consumo de tabelas dimensão e fato já tratadas e prontas para análise |
| **Modelagem Semântica** | **Power BI TMDL** (`Dashboard Ecomerce.SemanticModel`) | Definição declarativa de tabelas, tipos, relacionamentos e partições M |
| **Relatório como Código** | **Power BI PBIP / PBIR** (`Dashboard Ecomerce.Report`) | Estrutura modular em JSON versionável página a página e visual a visual |
| **Qualidade & Validação** | **Python 3.11** + **`uv`** + **`pytest`** | Script automatizado que valida integridade de tabelas, datas e relacionamentos TMDL |
| **Versionamento** | **Git & GitHub** | Histórico rastreável ignorando caches binários (`.pbi/cache.abf`) e configs locais |

---

## Estrutura do Repositório

```text
power-bi-databricks/
├── Dashboard Ecomerce.pbip              # Ponto de entrada do projeto Power BI Desktop
├── Dashboard Ecomerce.Report/           # Definição PBIR de páginas, visuais e tema
├── Dashboard Ecomerce.SemanticModel/    # Modelo semântico TMDL (tabelas, relacionamentos, M)
├── docs/
│   └── modelo-dados.md                  # Dicionário das tabelas, colunas e relacionamentos
├── scripts/
│   └── validar_modelo_tmdl.py           # Validação estrutural automática dos arquivos TMDL
├── tests/
│   └── test_modelo_tmdl.py              # Teste automatizado com pytest
├── .gitignore                           # Exclusões de cache Power BI (.pbi) e ambiente Python
├── pyproject.toml                       # Configuração do ambiente Python gerenciado via uv
├── uv.lock
└── README.md
```

> Consulte o detalhamento completo de colunas e relacionamentos em [docs/modelo-dados.md](docs/modelo-dados.md).

---

## Como Abrir e Validar Localmente

### 1. Abrir no Power BI Desktop
Abra o arquivo **`Dashboard Ecomerce.pbip`** diretamente no Power BI Desktop (com suporte a projetos `.pbip` e formato TMDL habilitado).

### 2. Validar o Modelo Semântico via Terminal
Com o **[uv](https://docs.astral.sh/uv/)** instalado, sincronize o ambiente virtual e execute os testes de integridade do modelo:

```powershell
uv sync
uv run python scripts/validar_modelo_tmdl.py
uv run pytest
```
