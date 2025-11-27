# Media Metadata Pipeline (MMP)

A lightweight ETL/ELT pipeline for automated extraction, cleanup, and normalization of media metadata.  
Designed for reliability, reproducibility, and integration with NAS-based storage environments.

---

# Features

- **Metadata extraction** from video, audio, and image files 
- **Normalization & cleanup** of inconsistent metadata fields 
- **ETL workflow** with modular processing stages 
- **DuckDB / SQLite** for fast local analytical queries 
- **Storage-agnostic design** (NAS, local FS, cloud) 
- **CLI utility** for batch processing 
- **Built for automation** (cron / systemd / CI)

---

#  Tech Stack

- **Python 3.12+**
- **DuckDB / SQLite**
- **Pandas**
- **ffprobe / mediainfo**
- **Pathlib & standard library tools**

---

# Project structrure

MMP/
 mmp/ # Core pipeline modules
  /extract/ #Raw metadata extraction
  /transform/ #Cleanup, normalization, enrichment
  /load/ #Loaders for DB/Files/API
  /utils/ #Helpers & common tools
 data/ #sample metadata & test files
 notebooks/ #jupyter notebooks
 Requirements.txt #Python dependencies
 Readme.md #Projext docemuntation

---

# Installation

```bash
git clone git@github.com:V31L4R/media-metadata-pipeline.git
cd media-metadata-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

---

# Usage

Basic execution:
python -m mmp run /path/to/media/folder

Extract metadata only:
python -m mmp extract /path/to/media

Run transformation:
python -m mmp transform data/raw/*.json

---

# License

MIT License
Do whatever you want - just don't break the pipeline.


