import sqlite3
import pandas as pd

# pull the data back out of the database with sql
conn = sqlite3.connect("ing_finance.db")
q = pd.read_sql("SELECT * FROM quarterly ORDER BY period", conn)
a = pd.read_sql("SELECT * FROM annual ORDER BY year", conn)
conn.close()

# cost/income ratio per quarter
q["cost_income_ratio_pct"] = round(q["operating_expenses_mln"] / q["total_income_mln"] * 100, 1)

# growth vs the same quarter a year earlier (4 rows back)
q["income_yoy_pct"] = round(q["total_income_mln"].pct_change(4) * 100, 1)
q["expenses_yoy_pct"] = round(q["operating_expenses_mln"].pct_change(4) * 100, 1)
q["net_result_yoy_pct"] = round(q["net_result_mln"].pct_change(4) * 100, 1)
q["fee_income_yoy_pct"] = round(q["fee_income_mln"].pct_change(4) * 100, 1)

# jaws = income growth minus cost growth, positive means c/i improves
q["jaws_pct_points"] = q["income_yoy_pct"] - q["expenses_yoy_pct"]

# 2027 target band from the capital markets day, for the target line in power bi
a["ci_target_low"] = 52.0
a["ci_target_high"] = 54.0

q.to_csv("output/quarterly_metrics.csv", index=False)
a.to_csv("output/annual_vs_target.csv", index=False)

print(q[["period", "cost_income_ratio_pct", "income_yoy_pct", "expenses_yoy_pct", "jaws_pct_points"]])
print("files for power bi are in the output folder")
