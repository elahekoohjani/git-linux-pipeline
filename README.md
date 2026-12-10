## Project Documentation

This project processes service event logs stored in CSV files.

The Python application validates input records, ignores incomplete or invalid rows, and generates a summary for each service.

### Project Files

- `data/events.csv`: Sample input data.
- `src/process_logs.py`: Main log processing script.
- `src/process_logs_streaming.py`: Memory-efficient streaming implementation.
- `output/daily_summary.csv`: Generated summary.
- `docs/workflow.md`: Linux and Git workflow documentation.
- `Dockerfile`: Container configuration.

### Python Environment

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Run the Application

```bash
python src/process_logs.py data/events.csv output/daily_summary.csv
```

For large CSV files:

```bash
python src/process_logs_streaming.py data/events.csv output/daily_summary_streaming.csv
```

