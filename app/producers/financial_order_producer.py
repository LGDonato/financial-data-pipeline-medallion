import json
import random
import time
from datetime import datetime

from kafka import KafkaProducer

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"
KAFKA_TOPIC = "ordens-investidor"

CLIENTES = ["Lucas", "Ana", "Pedro", "Marina", "Joao"]
ATIVOS = ["PETR4", "VALE3", "ITUB4", "BBDC4", "MGLU3"]
TIPOS_OPERACAO = ["compra", "venda"]


def gerar_ordem_investidor(id_ordem: int) -> dict:
    return {
        "id_ordem": id_ordem,
        "cliente": random.choice(CLIENTES),
        "ativo": random.choice(ATIVOS),
        "tipo": random.choice(TIPOS_OPERACAO),
        "quantidade": random.randint(1, 100),
        "preco": round(random.uniform(8, 45), 2),
        "timestamp": datetime.now().isoformat(),
    }


def criar_producer() -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda valor: json.dumps(valor).encode("utf-8"),
    )


def main() -> None:
    producer = criar_producer()
    id_ordem = 1

    while True:
        evento = gerar_ordem_investidor(id_ordem)
        producer.send(KAFKA_TOPIC, value=evento)
        producer.flush()

        print(f"Evento enviado: {evento}")

        id_ordem += 1
        time.sleep(2)


if __name__ == "__main__":
    main()
