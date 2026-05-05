import pandas as pd

from app.utils.paths import GOLD_DIR, GOLD_ORDER_SUMMARY_PATH, SILVER_ORDERS_PATH


def construir_camada_gold() -> pd.DataFrame:
    if not SILVER_ORDERS_PATH.exists():
        raise FileNotFoundError(f"Arquivo silver_orders.parquet nao encontrado em: {SILVER_ORDERS_PATH}")

    df = pd.read_parquet(SILVER_ORDERS_PATH)

    return (
        df.groupby(["cliente", "ativo"], as_index=False)
        .agg(
            total_operacoes=("id_ordem", "count"),
            quantidade_total=("quantidade", "sum"),
            financeiro_total=("valor_total", "sum"),
        )
    )


def main() -> None:
    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    gold = construir_camada_gold()
    gold.to_parquet(GOLD_ORDER_SUMMARY_PATH, index=False)

    print(f"Gold gerada com {len(gold)} linhas agregadas.")
    print(f"Silver lida de: {SILVER_ORDERS_PATH}")
    print(f"Gold salva em: {GOLD_ORDER_SUMMARY_PATH}")


if __name__ == "__main__":
    main()
