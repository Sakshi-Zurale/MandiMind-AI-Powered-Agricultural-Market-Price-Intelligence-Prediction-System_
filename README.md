# MandiMind (KrushiAI Module 3)
Windows: double-click `start_windows.bat`.
Daily import: `python import_csv.py data\imports\new_file.csv` (can be scheduled in Task Scheduler). Tests: `python -m pytest`.
Limits: two reporting dates (3 and 10 Dec), so only a week-on-week comparison, no forecasts yet (forecasts need 120+ observations per series). Price unit unconfirmed.
Assistant is keyword-based English, with crop and place names spelled as in the data. No live API was verified.
