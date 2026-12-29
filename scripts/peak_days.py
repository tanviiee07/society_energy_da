import csv
import statistics
from collections import defaultdict
from pathlib import Path

base = Path(__file__).resolve().parent.parent
input_file = base / "data/raw/society_meter_readings.csv"
output_file = base / "reports/peak_days.txt"

daily = defaultdict(list)

with open(input_file, newline="") as f:
    for row in csv.DictReader(f):
        daily[row["flat_id"]].append(
            (row["date"], float(row["units_kwh"]))
        )

output_file.parent.mkdir(exist_ok=True)

with open(output_file, "w") as f:
    for flat, records in sorted(daily.items()):
        values = [value for _, value in records]

        mean = statistics.mean(values)
        std = statistics.stdev(values)

        for day, value in records:
            if value > mean + 2 * std:
                f.write(f"{flat}: {day} - {value:.2f} kWh\n")

print("Peak days report created!")