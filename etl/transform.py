"""
transform.py
Takes extracted raw metadata and normalizes fields:
- dates
- genres
- authors
- computes derived features
"""

from typing import List, Dict, Any
import pandas as pd


def normalize_records(
    media_meta: List[Dict[str, Any]], 
    dirty_meta: List[Dict[str, Any]]
) -> pd.DataFrame:
    """
    Placeholder: join datasets, normalize date formats, genres, authors.
    Returns a Pandas DataFrame.
    """
    df = pd.DataFrame()  # TODO: implement real logic
    return df


if __name__ == "__main__":
    print("Transform test: OK")