import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

output = Path(__file__).resolve().parent.parent / "data/raw/society_meter_readings.csv"
output.parent.mkdir(parents=True, exist_ok=True)

start = date(2026, 1, 1)
total_records = 200000
flats = 100

with output.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "flat_id", "units_kwh"])

    for i in range(total_records):
        current_date = start + timedelta(days=i // flats)
        flat_id = f"A{101 + (i % flats)}"
        units = round(random.uniform(2.0, 30.0), 1)

        writer.writerow([
            current_date.strftime("%d/%m/%Y"),
            flat_id,
            units
        ])

print("200000 rows generated successfully!")