# Media Metadata Pipeline (MMP)

A compact yet realistic Data Engineering pet project that processes and analyzes metadata of media files 
(audio / video / images) stored on NAS-like storage.

The project includes Python-based ETL, 
DuckDB as a lightweight analytical store, 
Airflow orchestration. 
Great Expectations for data quality, and Jupyter notebooks for analytics.

---

# Architecture Overview

# **Source Layer (Raw Data)**
- `data/raw/media/` -  raw media files (audio/video/image)
- `data/raw/metadata_bad.json` -  metadata with inconsistent formats and missing fields

# **ETL Layer (Python, `etl/`)**
- `extract.py` - reads files and extracts basic metadata (EXIF / ID3 / simple video info)
- `transform.py` - normalizes dates, genres, authors and derives additional fields
- `quality_score.py` - computes a simple "quality score" for each media file
- `load.py` - loads cleaned data into DuckDB (PostgreSQL optional later)

# **Storage Layer**
- `db/duckdb/media_catalog.duckdb` - main analytical dataset (curated media catalog)
- (optional) `db/init.sql` - schema for PostgreSQL if added later

# **Orchestration Layer (Airflow)**
- `airflow/dags/media_metadata_pipeline.py` - core Airflow DAG:
  - `extract_metadata`
  - `normalize_metadata`
  - `load_to_db`
  - (optional) `run_quality_checks`
  - (optional) `produce_report`

# **Data Quality Layer (Great Expectations)**
- `expectations/` - configuration and expectation suites:
  - date format validation 
  - genre allowed values 
  - uniqueness checks for IDs 
  - duration/size range checks

### **Analytics Layer**
- `notebooks/` - Jupyter notebooks with exploratory analysis:
  - file distribution by type 
  - top-N largest media files 
  - failed DQ entries 
  - activity heatmap by creation date 

---

# Project Status

- [x] Development environment configured (Python venv + requirements)
- [x] Git repository initialized and pushed to GitHub
- [x] Base architecture and folder structure defined
- [ ] Minimal ETL implemented (extract / transform / load into DuckDB)
- [ ] Airflow DAG created
- [ ] Data Quality layer added (Great Expectations)
- [ ] Analytics notebook completed

---

## Notes

This project is designed to mimic real-world Data Engineering workflows while staying lightweight and easy to reproduce. 
DuckDB keeps things simple, Airflow adds realism, and Great Expectations brings data quality structure which
often found in production pipelines.
