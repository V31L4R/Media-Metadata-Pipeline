"""
transform.py
Takes extracted raw metadata and normalizes fields:
- dates
- genres
- authors
- computes derived features
"""

from typing import List, Dict, Any
from datetime import datetime

import pandas as pd


CANONICAL_GENRES = {
    "rock": ["Rock", "рок", "alt-rock"],
    "pop": ["Pop", "поп"],
    "electronic": ["EDM", "electro", "electronic"],
}

AUTHOR_MAP = {
    "The Beatles": "author_001",
    "Beatles": "author_001",
}


def _normalize_date(value) -> str | None:
    if pd.isna(value) or value is None:
        return None
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(str(value), fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def _normalize_genre(value: str | None) -> str | None:
    if not value:
        return None
    v = str(value).strip()
    for canonical, variants in CANONICAL_GENRES.items():
        if v in variants:
            return canonical
    return v.lower()


def _map_author_to_id(author: str | None) -> str | None:
    if not author:
        return None
    return AUTHOR_MAP.get(author)


def normalize_records(
    media_meta: List[Dict[str, Any]],
    bad_meta: List[Dict[str, Any]],
) -> pd.DataFrame:
    """
    For now we only use bad_meta (JSON),
    media_meta is kept for future real file-based extraction.
    """
    df = pd.DataFrame(bad_meta)

    if df.empty:
        return df

    # normalize fields
    df["created_at_norm"] = df["created_at"].apply(_normalize_date)
    df["genre_norm"] = df["genre"].apply(_normalize_genre)
    df["author_id"] = df["author"].apply(_map_author_to_id)

    # derived features
    if "filesize_bytes" in df.columns:
        df["filesize_mb"] = df["filesize_bytes"] / (1024 * 1024)

    return df