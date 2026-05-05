# Real-Time Data Pipeline Medallion

Pipeline de dados em tempo real/proximo do real inspirado em cenarios financeiros e bancarios. O projeto simula ordens de investidores sendo publicadas em Kafka, ingeridas em uma camada Bronze, tratadas na Silver e agregadas na Gold para consumo analitico futuro.

## Objetivo

Demonstrar, de forma simples e profissional, um pipeline de Engenharia de Dados com Python, Kafka, Airflow, Docker, Pandas, Parquet e arquitetura Medallion.

## Problema simulado

Um sistema transacional envia eventos de compra e venda de ativos financeiros. Esses eventos precisam ser capturados, armazenados como dados brutos, tratados e transformados em metricas analiticas para futuras consultas, dashboards ou estudos de comportamento dos clientes.

## Arquitetura

```text
Producer -> Kafka -> Bronze -> Silver -> Gold -> Consumo analitico futuro
```

- Producer: gera ordens financeiras simuladas.
- Kafka: atua como broker de eventos.
- Bronze: armazena dados brutos ingeridos.
- Silver: padroniza, valida e enriquece os dados.
- Gold: gera agregacoes prontas para analise.
- Airflow: orquestra Silver, Gold e validacoes.

## Stack tecnica

- Python
- Apache Kafka
- Apache Airflow
- Docker / Docker Compose
- Pandas
- PyArrow
- Parquet
- Medallion Architecture

## Estrutura de pastas

```text
xp-real-pipeline/
├── app/
│   ├── checks/
│   │   └── validate_medallion_layers.py
│   ├── consumers/
│   │   └── bronze_kafka_consumer.py
│   ├── jobs/
│   │   ├── build_gold_layer.py
│   │   └── build_silver_layer.py
│   ├── producers/
│   │   └── financial_order_producer.py
│   └── utils/
│       └── paths.py
├── dags/
│   └── medallion_pipeline.py
├── data/
│   ├── bronze/
│   │   └── bronze_orders.parquet
│   ├── silver/
│   │   └── silver_orders.parquet
│   └── gold/
│       └── gold_order_summary.parquet
├── docker/
│   ├── docker-compose.airflow.yml
│   └── docker-compose.kafka.yml
├── docs/
│   └── architecture.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Como executar

Instale as dependencias locais:

```bash
pip install -r requirements.txt
```

Suba o Kafka:

```bash
docker compose -f docker/docker-compose.kafka.yml up -d
```

Em um terminal, execute o producer:

```bash
python -m app.producers.financial_order_producer
```

Em outro terminal, execute o consumer da Bronze:

```bash
python -m app.consumers.bronze_kafka_consumer
```

Suba o Airflow:

```bash
docker compose -f docker/docker-compose.airflow.yml up airflow-init
docker compose -f docker/docker-compose.airflow.yml up -d
```

Acesse o Airflow em `http://localhost:8080`.

Credenciais:

```text
usuario: airflow
senha: airflow
```

Ative e execute a DAG `medallion_pipeline`.

## Como validar os arquivos gerados

Execute a validacao das camadas:

```bash
python -m app.checks.validate_medallion_layers
```

Tambem e possivel rodar os jobs manualmente:

```bash
python -m app.jobs.build_silver_layer
python -m app.jobs.build_gold_layer
```

Arquivos esperados:

- `data/bronze/bronze_orders.parquet`
- `data/silver/silver_orders.parquet`
- `data/gold/gold_order_summary.parquet`

## Documentacao

A explicacao detalhada das decisoes tecnicas esta em [docs/architecture.md](docs/architecture.md).
