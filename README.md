# SpaceX Falcon 9 First Stage Landing Prediction — Space Y Capstone

## Project Overview
Repository prepared from the **Space Y** perspective (analyzing Falcon 9 first-stage landing outcomes and reusability economics) for the IBM Data Science Capstone submission.

## Folder Structure
- `notebooks/` — Completed/corrected IBM Capstone Jupyter notebooks (`1` to `7`).
- `dash/` — Plotly Dash application (`spacex-dash-app.py`), `spacex_launch_dash.csv` (56 rows), `README_DASH.txt`, and `requirements.txt`.
- `data/` — Cleaned dashboard CSV and summary tables generated from `spacex_launch_dash.csv`.
- `outputs/` — Summary tables and charts generated from `spacex_launch_dash.csv` (56 rows).

## Scope Note
Metrics in `data/` and `outputs/` come strictly from `spacex_launch_dash.csv` (**56 launch rows**: 24 successes, 32 failures; 42.86% overall rate in that file). Full notebook outputs must be executed in your Jupyter/local environment.

## Running the Dash App
```bash
pip install -r dash/requirements.txt
python dash/spacex-dash-app.py
```
Open `http://127.0.0.1:8050`.
