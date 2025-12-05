"""
extract.py
Responsible for reading raw media files and dirty metadata JSON.
Returns Python structures (lists/dicts) ready for transformation.
"""

from pathlib import Path
from typing import List, Dict, Any
import json
from pathlib import Path
from typing import List, Dict, Any


RAW_MEDIA_DIR = Path("data/raw/media")
DIRTY_METADATA = Path("data/raw/metadata_bad.json")


def extract_media_files() -> List[Dict[str, Any]]:
    """
    Placeholder: will scan RAW_MEDIA_DIR, detect file types, 
    and extract basic metadata (audio/image/video).
    """
    return []  # TODO: implement real metadata extraction


def extract_dirty_json() -> List[Dict[str, Any]]:
    """
    Read metadata_bad.json and return as list of dicts.
    """
    if not DIRTY_METADATA.exists():
        return []

    with DIRTY_METADATA.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return [data]

    return []


if __name__ == "__main__":
    print("Extract module test:")
    print("media:", extract_media_files())
    print("dirty:", extract_dirty_json())