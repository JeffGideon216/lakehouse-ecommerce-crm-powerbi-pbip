# Modelo de Dados — Dashboard E-commerce & CRM

O modelo semântico (`Dashboard Ecomerce.SemanticModel`) consome a camada **Gold** do catálogo `projeto_crm_ecommerce` no Databricks em modo `import`.

## Tabelas do Modelo (7 tabelas)

### Dimensões (4)

| Tabela | Chave / Papel | Principais Colunas |
| :--- | :--- | :--- |
| `dim_calendario` | `data` (`dataCategory: Time`, `isKey`) | `data`, `ano`, `mes`, `ano_mes`, `nome_mes`, `mes_abrev`, `trimestre`, `dia_semana`, `nome_dia_semana`, `fl_fim_de_semana`, `_gold_timestamp` |
| `dim_clientes` | `cliente_id` | `cliente_id`, `cnpj`, `razao_social`, `segmento`, `cidade`, `uf`, `regiao`, `bairro`, `data_cadastro`, `ano_cadastro`, `fl_ativo`, `_gold_timestamp` |
| `dim_produtos` | `sku` | `sku`, `descricao`, `categoria`, `marca`, `nota_olfativa`, `unidade`, `preco_tabela`, `custo_unitario`, `margem_bruta_tabela`, `margem_pct_tabela`, `data_lancamento`, `fl_ativo`, `_gold_timestamp` |
| `dim_vendedores` | `vendedor_id` | `vendedor_id`, `nome`, `regiao`, `uf`, `data_admissao`, `data_desligamento`, `meta_mensal`, `fl_ativo`, `_gold_timestamp` |

### Fatos (3)

| Tabela | Granularidade / IDs | Principais Colunas |
| :--- | :--- | :--- |
| `fato_vendas` | Itens de pedido (`pedido_id`, `item_id`) | `cliente_id`, `vendedor_id`, `sku`, `data_pedido`, `ano_mes_pedido`, `canal`, `status_pedido`, `quantidade`, `preco_praticado`, `desconto_pct`, `valor_bruto`, `valor_liquido`, `custo_total`, `lucro_bruto`, `fl_cancelado`, `fl_devolucao`, `fl_venda_valida`, `_gold_timestamp` |
| `fato_funil_crm` | Oportunidades (`oportunidade_id`) | `cliente_id`, `vendedor_id`, `origem`, `etapa`, `data_abertura`, `ano_mes_abertura`, `data_fechamento`, `probabilidade_pct`, `valor_estimado`, `ciclo_dias`, `motivo_perda`, `fl_ganha`, `fl_perdida`, `fl_em_aberto`, `_gold_timestamp` |
| `fato_pagamentos` | Títulos / pagamentos (`pagamento_id`, `pedido_id`) | `cliente_id`, `data_vencimento`, `ano_mes_vencimento`, `data_pagamento`, `forma_pagamento`, `status_pagamento`, `parcelas`, `valor_titulo`, `taxa_pct`, `valor_recebido_liquido`, `dias_atraso`, `fl_pago`, `fl_atrasado`, `fl_inadimplente`, `_gold_timestamp` |

## Relacionamentos

| Origem (Fato) | Destino (Dimensão) | Status |
| :--- | :--- | :--- |
| `fato_vendas.cliente_id` | `dim_clientes.cliente_id` | Ativo |
| `fato_vendas.sku` | `dim_produtos.sku` | Ativo |
| `fato_vendas.vendedor_id` | `dim_vendedores.vendedor_id` | Ativo |
| `fato_vendas.data_pedido` | `dim_calendario.data` | Ativo |
| `fato_funil_crm.cliente_id` | `dim_clientes.cliente_id` | Ativo |
| `fato_funil_crm.vendedor_id` | `dim_vendedores.vendedor_id` | Ativo |
| `fato_funil_crm.data_abertura` | `dim_calendario.data` | Ativo |
| `fato_funil_crm.data_fechamento` | `dim_calendario.data` | Inativo (`USERELATIONSHIP`) |
| `fato_pagamentos.cliente_id` | `dim_clientes.cliente_id` | Ativo |
| `fato_pagamentos.data_vencimento` | `dim_calendario.data` | Ativo |
| `fato_pagamentos.data_pagamento` | `dim_calendario.data` | Inativo (`USERELATIONSHIP`) |
