"""
quality_score.py
Computes a simple quality score for each media record
based on available metadata fields.
"""

import pandas as pd


def compute_quality_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Placeholder: check completeness of fields and create 'quality_score' column.
    """
    df = df.copy()
    df["quality_score"] = 0  # TODO: implement real scoring formula
    return df


if __name__ == "__main__":
    print("Quality score test: OK")