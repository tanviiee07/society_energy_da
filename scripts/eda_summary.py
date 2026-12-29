import csv
import statistics
from collections import defaultdict
from pathlib import Path

base = Path(__file__).resolve().parent.parent

data_file = base / "data/processed/readings_monthly.csv"
report_file = base / "reports/eda_summary.txt"

monthly = defaultdict(list)

with open(data_file, newline="") as f:
    for row in csv.DictReader(f):
        monthly[row["month"]].append(
            (row["flat_id"], float(row["avg_daily_kwh"]))
        )

report_file.parent.mkdir(exist_ok=True)

with open(report_file, "w") as f:
    for month, flats in sorted(monthly.items()):
        highest = max(flats, key=lambda x: x[1])
        lowest = min(flats, key=lambda x: x[1])
        society_mean = statistics.mean(v for _, v in flats)

        f.write(f"Month: {month}\n")
        f.write(f"Highest: {highest[0]} ({highest[1]:.2f})\n")
        f.write(f"Lowest: {lowest[0]} ({lowest[1]:.2f})\n")
        f.write(f"Society mean: {society_mean:.2f}\n\n")

print("EDA report created!")