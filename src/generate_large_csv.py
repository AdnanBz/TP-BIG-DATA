import csv
import random
from datetime import datetime, timedelta

DEPARTMENTS = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology"]
EVENT_TYPES = ["check-in", "open-course", "library-entry"]
N_ROWS = 10000

random.seed(42)
base = datetime(2026, 11, 10, 7, 0, 0)

with open("data/campus_events_large.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["event_id", "student_id", "event_type", "department", "event_time"])
    for i in range(1, N_ROWS + 1):
        ts = base + timedelta(minutes=random.randint(0, 240))
        writer.writerow([
            i,
            f"S{random.randint(100, 999)}",
            random.choice(EVENT_TYPES),
            random.choice(DEPARTMENTS),
            ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
        ])

print(f"Wrote {N_ROWS} rows to data/campus_events_large.csv")