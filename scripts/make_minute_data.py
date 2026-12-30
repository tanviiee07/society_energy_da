import csv
import random

random.seed(42)

with open("data/processed/meter_minute_readings.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["flat_id", "minute", "watts"])
    for _ in range(200000):
        writer.writerow([f"A{random.randint(101, 110)}",
                         random.randint(0, 1439),
                         random.randint(100, 3000)])

print("Saved 200000 rows")