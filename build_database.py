import sqlite3
import pandas as pd

# load the csv files
quarterly = pd.read_csv("data/ing_quarterly.csv")
annual = pd.read_csv("data/ing_annual.csv")

# put them into a sqlite database, same idea as the sql storage at ING
conn = sqlite3.connect("ing_finance.db")
quarterly.to_sql("quarterly", conn, if_exists="replace", index=False)
annual.to_sql("annual", conn, if_exists="replace", index=False)
conn.close()

print("database ready:", len(quarterly), "quarters,", len(annual), "years")
