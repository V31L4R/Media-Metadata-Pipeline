"""
run_local.py
Simple local runner for the JSON-only ETL:
bad metadata JSON -> normalized DataFrame -> quality score -> DuckDB load.
"""

from etl.extract import extract_media_files, extract_dirty_json
from etl.transform import normalize_records
from etl.quality_score import compute_quality_score
from etl.load import load_to_duckdb


def main():
    media_meta = extract_media_files()     # currently returns []
    bad_meta = extract_dirty_json()

    print(f"[EXTRACT] media_meta records: {len(media_meta)}")
    print(f"[EXTRACT] bad_meta records: {len(bad_meta)}")

    df = normalize_records(media_meta, bad_meta)
    df = compute_quality_score(df)

    print("[TRANSFORM] Sample rows:")
    print(df.head())

    load_to_duckdb(df)
    print("[DONE] Local ETL run finished.")


if __name__ == "__main__":
    main()
