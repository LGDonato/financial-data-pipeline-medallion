import pandas as pd

from app.utils.paths import BRONZE_ORDERS_PATH, SILVER_DIR, SILVER_ORDERS_PATH


def construir_camada_silver() -> pd.DataFrame:
    if not BRONZE_ORDERS_PATH.exists():
        raise FileNotFoundError(f"Arquivo bronze_orders.parquet nao encontrado em: {BRONZE_ORDERS_PATH}")

    df = pd.read_parquet(BRONZE_ORDERS_PATH)

    df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce")
    df["preco"] = pd.to_numeric(df["preco"], errors="coerce")
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    df = df.dropna(subset=["id_ordem", "cliente", "ativo", "tipo", "quantidade", "preco", "timestamp"])
    df = df.drop_duplicates(subset=["id_ordem"])

    df["valor_total"] = df["quantidade"] * df["preco"]
    df["data_evento"] = df["timestamp"].dt.date

    return df


def main() -> None:
    SILVER_DIR.mkdir(parents=True, exist_ok=True)
    df = construir_camada_silver()
    df.to_parquet(SILVER_ORDERS_PATH, index=False)

    print(f"Silver gerada com {len(df)} registros.")
    print(f"Bronze lida de: {BRONZE_ORDERS_PATH}")
    print(f"Silver salva em: {SILVER_ORDERS_PATH}")


if __name__ == "__main__":
    main()
