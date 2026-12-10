import csv
import os
import math
import argparse


def ignore_row(row):
    cols = ["event_time", "service", "level", "duration_ms", "status_code"]
    return any(not row.get(col, "").strip() for col in cols)


def invalide_duration(row):
    duration = row.get("duration_ms", "")

    try:
        duration = float(duration)
    except (ValueError, TypeError):
        return True

    if not math.isfinite(duration) or duration < 0:
        return True

    return False


def process_large_file(input_file, output_file):

    summary = {}

    if not os.path.exists(input_file):
        print("Input file does not exist.")
        return

    with open(input_file, "r", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if ignore_row(row):
                continue

            if invalide_duration(row):
                continue

            service = row["service"].strip()
            level = row["level"].strip().upper()
            duration = float(row["duration_ms"])

            if service not in summary:
                summary[service] = {
                    "total_events": 0,
                    "error_events": 0,
                    "sum_durations": 0
                }

            summary[service]["total_events"] += 1

            if level == "ERROR":
                summary[service]["error_events"] += 1

            summary[service]["sum_durations"] += duration

    if not summary:
        print("Input file is empty or contains no valid rows.")
        return

    os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)

    fieldnames = [
        "service",
        "total_events",
        "error_events",
        "avg_duration_ms"
    ]

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for service in sorted(summary):

            data = summary[service]

            avg_duration = (
                data["sum_durations"] / data["total_events"]
            )

            writer.writerow({
                "service": service,
                "total_events": data["total_events"],
                "error_events": data["error_events"],
                "avg_duration_ms": avg_duration
            })

    print("Streaming summary created successfully.")
    print("Output:", output_file)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("input", help="Input CSV file path")
    parser.add_argument("output", help="Output CSV file path")

    args = parser.parse_args()

    process_large_file(args.input, args.output)


if __name__ == "__main__":
    main()
