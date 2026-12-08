import sys
import csv
from datetime import datetime, time

THRESHOLD = time(8, 15)

reader = csv.reader(sys.stdin)
for row in reader:
    if not row or row[0] == "event_id" or len(row) != 5:
        continue

    event_id, student_id, event_type, department, event_time = row
    if event_type.strip() != "check-in":
        continue

    try:
        ts = datetime.fromisoformat(event_time.strip().replace("Z", "+00:00"))
    except ValueError:
        sys.stderr.write(f"Malformed timestamp: {event_time!r}\n")
        continue

    if ts.time().replace(tzinfo=None) > THRESHOLD:
        print(f"{student_id}\t{department}\t{event_time.strip()}")