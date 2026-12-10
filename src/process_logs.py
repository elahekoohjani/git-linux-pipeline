import csv 
import os
import math
import argparse

""" make program gets the path from terminal """

parser = argparse.ArgumentParser()

parser.add_argument("input", help="Input CSV file path")
parser.add_argument("output", help="Output CSV file path")

args = parser.parse_args()

INFILE = args.input
OUTFILE = args.output

# Read log file and save important information in list
def save_logs():
    rows = []

    if not os.path.exists(INFILE):
        print("Input file does not exist.")
        return None
    
    with open(INFILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if ignore_row(row) :
                continue
            if invalide_duration(row) :
                continue

            rows.append(row)

    if not rows:
        print("Input file is empty or contains no valid rows.")
        return None
    
    return rows
            
# detect incomplete row
def ignore_row(row):
    cols = ["event_time", "service", "level", "duration_ms", "status_code"]

    return any(not row.get(col, "").strip() for col in cols)

# detect invalide duration_ms
def invalide_duration(row):
    """ invalide values = non-numeric values, none, negative numbers or infinite """
    duration = row.get("duration_ms", "")
    try:
        duration = float(duration)
    except (ValueError, TypeError):
        return True
        
    if not math.isfinite(duration) or duration < 0:
        return True

    return False

# create daily summary
def create_summary(rows):
    summary = []
    services = set()

    for row in rows:        
        service = row.get("service", "").strip()
        services.add(service)

    # calculate each service's total events, error events and average duration 
    for service in services:

        total_events = 0
        error_events = 0
        sum_durations = 0

        for row in rows:
            service_name = row.get("service", "").strip()
            if service == service_name:
                total_events += 1

                level = row.get("level", "")
                duration_ms = float(row["duration_ms"])

                if level.strip().upper() == "ERROR":
                    error_events += 1

                sum_durations += duration_ms

        avg_duration_ms = sum_durations/total_events
        summary_row = {
            "service":service,
            "avg_duration_ms":avg_duration_ms,
            "total_events":total_events,
            "error_events":error_events,
        }
        summary.append(summary_row)

    if not summary:
        print("No data found")
        return
    
    fieldnames = ["service", "total_events", "error_events", "avg_duration_ms"]

    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    
    with open(OUTFILE, "w", newline= "", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary)

    print("Daily summary created successfully.")
    print("Output: ", OUTFILE)
    print("Total files: ", len(summary))


def main():
    rows = save_logs()
    
    if rows is not None:
        create_summary(rows)

if __name__ == "__main__":
    main()