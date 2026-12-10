import csv

with open("data/large_events.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "event_time", "service", "level",
        "duration_ms", "status_code"
    ])

    for i in range(500000):
        service = ["api", "worker", "database"][i % 3]
        level = "ERROR" if i % 10 == 0 else "INFO"

        writer.writerow([
            "2026-12-10 10:00:00",
            service,
            level,
            100 + (i % 900),
            500 if level == "ERROR" else 200
        ])

print("Large CSV created.")
