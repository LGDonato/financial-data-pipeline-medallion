from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
GOLD_DIR = DATA_DIR / "gold"

BRONZE_ORDERS_PATH = BRONZE_DIR / "bronze_orders.parquet"
SILVER_ORDERS_PATH = SILVER_DIR / "silver_orders.parquet"
GOLD_ORDER_SUMMARY_PATH = GOLD_DIR / "gold_order_summary.parquet"
