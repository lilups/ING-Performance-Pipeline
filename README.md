# ING Performance Pipeline
SQL -> Python | Dmitrii Zhiliakov

Small end-to-end version of a finance reporting workflow: ING's published
quarterly figures stored in a SQL database, pulled out and processed with
Python (pandas).

All figures come from ING's official press releases (source noted per row
in the data files). FY totals can differ from quarter sums by ~1 mln,
ING notes this rounding in its own releases.

## Run
```
pip install pandas
python build_database.py    # loads the csv files into ing_finance.db
python etl_analysis.py      # sql -> metrics -> output/ csv files
```
Run from this folder. Safe to rerun anytime.

## What the analysis computes
- cost/income ratio per quarter
- growth vs same quarter last year (income, expenses, net result, fees)
- jaws = income growth minus cost growth (positive = c/i improving)
- annual c/i vs the 52-54% target band for 2027

The story in the data: jaws were negative through Q1-Q3 2025 (costs
outgrowing income, c/i worsening to 54.6%), then turned positive in
Q4 2025 (+7.2) and Q1 2026 (+2.7) as cost discipline kicked in.