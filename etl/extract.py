"""
extract.py
Responsible for reading raw media files and dirty metadata JSON.
Returns Python structures (lists/dicts) ready for transformation.
"""

from pathlib import Path
from typing import List, Dict, Any


RAW_MEDIA_DIR = Path("data/raw/media")
DIRTY_METADATA = Path("data/raw/metadata_dirty.json")


def extract_media_files() -> List[Dict[str, Any]]:
    """
    Placeholder: will scan RAW_MEDIA_DIR, detect file types, 
    and extract basic metadata (audio/image/video).
    """
    return []  # TODO: implement real metadata extraction


def extract_dirty_json() -> List[Dict[str, Any]]:
    """
    Placeholder: read metadata_dirty.json and return as list of dicts.
    """
    return []  # TODO: implement JSON reading


if __name__ == "__main__":
    print("Extract module test:")
    print("media:", extract_media_files())
    print("dirty:", extract_dirty_json())