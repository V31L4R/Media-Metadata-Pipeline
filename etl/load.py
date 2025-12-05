"""
load.py
Loads the final curated DataFrame into DuckDB (or optionally PostgreSQL).
"""

from pathlib import Path
import duckdb
import pandas as pd


DUCKDB_PATH = Path("db/duckdb/media_catalog.duckdb")


def load_to_duckdb(df: pd.DataFrame, table_name: str = "media_files"):
    """
    Placeholder: create / connect to DuckDB and insert records.
    """
    DUCKDB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # when implementing, will open connection and load DataFrame
    # for now — only print action
    print(f"[LOAD] Would load {len(df)} rows into DuckDB table '{table_name}'")


if __name__ == "__main__":
    print("Load test: OK")
