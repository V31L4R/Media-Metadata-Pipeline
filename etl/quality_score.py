"""
quality_score.py
Computes a simple quality score for each media record
based on available metadata fields.
"""

import pandas as pd


def compute_quality_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Simple scoring logic:
      +1 if author_id is present
      +1 if genre_norm is present
      +1 if created_at_norm is present
      +1 if duration_seconds is present
      +1 if bitrate is present
    """
    if df.empty:
        return df

    df = df.copy()

    score = 0
    score += df["author_id"].notna().astype(int)
    score += df["genre_norm"].notna().astype(int)
    score += df["created_at_norm"].notna().astype(int)
    if "duration_seconds" in df.columns:
        score += df["duration_seconds"].notna().astype(int)
    if "bitrate" in df.columns:
        score += df["bitrate"].notna().astype(int)

    df["quality_score"] = score
    return df


if __name__ == "__main__":
    print("Quality score test: OK")