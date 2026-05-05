# Arquitetura do Pipeline Medallion

Este projeto simula um pipeline de dados proximo do tempo real para eventos financeiros, como ordens de compra e venda de ativos. O fluxo foi pensado para demonstrar uma arquitetura simples, clara e aderente a projetos de Engenharia de Dados e Analytics Engineering.

## Fluxo conceitual

```text
Producer -> Kafka -> Bronze -> Silver -> Gold -> Consumo analitico futuro
```

## Camadas de dados

### Bronze

A camada Bronze recebe os eventos brutos consumidos do Kafka e persiste os registros em Parquet. Ela preserva os dados com o menor nivel possivel de transformacao para manter rastreabilidade da ingestao.

### Silver

A camada Silver padroniza os tipos, remove registros invalidos, elimina duplicidades por `id_ordem` e cria campos derivados, como `valor_total` e `data_evento`.

### Gold

A camada Gold agrega os dados por cliente e ativo, gerando metricas como quantidade de operacoes, quantidade total negociada e volume financeiro total. Essa camada fica pronta para consultas, dashboards ou modelos analiticos futuros.

## Decisoes tecnicas

### Por que usar Kafka

Kafka representa a entrada de eventos em streaming. Mesmo em uma simulacao local, ele ajuda a demonstrar conceitos importantes: produtor, consumidor, topico, grupo de consumo e ingestao continua.

### Por que usar Airflow

Airflow orquestra as etapas de transformacao e validacao. Ele deixa explicita a dependencia entre as camadas: a Silver depende da Bronze, a Gold depende da Silver, e as validacoes rodam ao final.

### Por que usar Parquet

Parquet e um formato colunar eficiente para dados analiticos. Ele reduz o tamanho dos arquivos, preserva schema e funciona bem com ferramentas de processamento como Pandas, Spark, DuckDB e engines de lakehouse.

### Por que usar Medallion Architecture

A arquitetura Medallion separa o pipeline por nivel de confiabilidade dos dados. Isso melhora organizacao, rastreabilidade e leitura do projeto:

- Bronze: dados brutos ingeridos.
- Silver: dados tratados, padronizados e validados.
- Gold: dados agregados e prontos para analise.

