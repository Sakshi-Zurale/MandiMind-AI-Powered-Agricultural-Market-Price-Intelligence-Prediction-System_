@echo off
cd /d %~dp0
if not exist .venv python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt
python import_csv.py data\imports\mandi_prices_2026-12-03.csv
python import_csv.py data\imports\mandi_prices.csv
streamlit run streamlit_app.py
