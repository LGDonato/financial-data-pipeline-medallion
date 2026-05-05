import json

import pandas as pd
from kafka import KafkaConsumer

from app.utils.paths import BRONZE_DIR, BRONZE_ORDERS_PATH

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"
KAFKA_TOPIC = "ordens-investidor"
CONSUMER_GROUP = "grupo-bronze"
BATCH_SIZE = 10


def criar_consumer() -> KafkaConsumer:
    return KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id=CONSUMER_GROUP,
        value_deserializer=lambda valor: json.loads(valor.decode("utf-8")),
    )


def salvar_lote_bronze(eventos: list[dict]) -> None:
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)
    df_novo = pd.DataFrame(eventos)

    if BRONZE_ORDERS_PATH.exists():
        df_antigo = pd.read_parquet(BRONZE_ORDERS_PATH)
        df_final = pd.concat([df_antigo, df_novo], ignore_index=True)
    else:
        df_final = df_novo

    df_final.to_parquet(BRONZE_ORDERS_PATH, index=False)
    print(f"Bronze atualizada com {len(df_final)} registros.")


def main() -> None:
    consumer = criar_consumer()
    buffer = []

    for message in consumer:
        evento = message.value
        buffer.append(evento)
        print(f"Consumido: {evento}")

        if len(buffer) >= BATCH_SIZE:
            salvar_lote_bronze(buffer)
            buffer = []


if __name__ == "__main__":
    main()
