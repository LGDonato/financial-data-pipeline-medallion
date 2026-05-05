import pandas as pd

from app.utils.paths import BRONZE_ORDERS_PATH, GOLD_ORDER_SUMMARY_PATH, SILVER_ORDERS_PATH


def validar_arquivo(path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path}")


def main() -> None:
    for path in [BRONZE_ORDERS_PATH, SILVER_ORDERS_PATH, GOLD_ORDER_SUMMARY_PATH]:
        validar_arquivo(path)

    df_gold = pd.read_parquet(GOLD_ORDER_SUMMARY_PATH)

    if df_gold.empty:
        raise ValueError("Gold esta vazia.")

    print("Validacoes executadas com sucesso.")
    print(f"Bronze: {BRONZE_ORDERS_PATH}")
    print(f"Silver: {SILVER_ORDERS_PATH}")
    print(f"Gold: {GOLD_ORDER_SUMMARY_PATH}")


if __name__ == "__main__":
    main()
