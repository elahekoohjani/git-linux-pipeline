# Git Linux Data Pipeline

## 1. Project Overview

This project is a simple Data Engineering pipeline developed on Ubuntu Linux.

The purpose of the project is to process service event logs stored in a CSV file, validate the input records, and generate a summary report for each service.

The application ignores incomplete records and records with invalid `duration_ms` values. It calculates:

- Total number of valid events for each service.
- Number of ERROR events for each service.
- Average event duration for each service.

The generated report is saved as:

`output/daily_summary.csv`

The project demonstrates basic Linux administration, Python programming, Git version control, GitHub collaboration, Docker containerization, and DevOps concepts.

## 2. Prerequisites and Environment

The project was developed and executed in the following environment:

| Tool | Version / Configuration |
|---|---|
| Operating System | Ubuntu 26.04.1 LTS |
| Linux Kernel | 7.0.0-48-generic |
| System Python | Python 3.14.4 |
| Conda Environment Python | Python 3.12.16 |
| Anaconda / Conda | Conda 26.5.3 |
| Git | 2.53.0 |
| Docker | Docker Engine installed |
| Docker Base Image | python:3.12-slim |

The application uses Python's standard library, so no additional Python packages are required for the main CSV processing program.

To check the installed versions:

```bash
python3 --version
git --version
docker --version
conda --version
uname -r
cat /etc/os-release
```

## 3. Project Structure

The main project structure is:

```text
git-linux-project/
├── data/
│   └── events.csv
├── src/
│   ├── process_logs.py
│   └── process_logs_streaming.py
├── output/
│   └── daily_summary.csv
├── docs/
│   └── workflow.md
├── Dockerfile
├── .gitignore
├── README.md
└── input-data.tar.gz
```

### File Description

- `data/events.csv`: Input CSV file containing service event records.
- `src/process_logs.py`: Main Python application for reading, validating, and summarizing CSV records.
- `src/process_logs_streaming.py`: Optional streaming implementation for processing large CSV files row by row.
- `output/daily_summary.csv`: Generated summary report.
- `docs/workflow.md`: Documentation of Linux commands, Git workflow, networking, Docker, and DevOps.
- `Dockerfile`: Instructions for building the Docker image.
- `.gitignore`: Specifies files and directories that should not be tracked by Git.
- `README.md`: Project overview and usage instructions.
- `input-data.tar.gz`: Compressed archive of the input data.

## 4. Python Environment Setup

Two Python environment options are available.

### Option 1: Anaconda

Anaconda was installed successfully, and a Conda environment named `data-pipeline` was created with Python 3.12.

Create the environment:

```bash
conda create -n data-pipeline python=3.12 -y
```

Activate it:

```bash
conda activate data-pipeline
```

Check the Python version:

```bash
python --version
```

The installed environment was verified with Python 3.12.16.

To deactivate:

```bash
conda deactivate
```

### Option 2: Python Virtual Environment

Alternatively, a standard Python virtual environment can be used.

Create it:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Check the Python version:

```bash
python --version
```

Deactivate it:

```bash
deactivate
```

The `.venv` directory is excluded from Git using `.gitignore`.

## 5. Running the Main Application

Activate the Python environment before running the application.

The main script accepts two command-line arguments:

1. Input CSV file path.
2. Output CSV file path.

Run the application from the project root directory:

```bash
python src/process_logs.py data/events.csv output/daily_summary.csv
```

The application performs the following operations:

1. Reads the input CSV file.
2. Checks records for missing required fields.
3. Ignores records with non-numeric, negative, or invalid duration values.
4. Counts total valid events for each service.
5. Counts ERROR events for each service.
6. Calculates the average duration for each service.
7. Writes the summary to the output CSV file.

The generated CSV contains these columns:

```text
service,total_events,error_events,avg_duration_ms
```

## 6. Example Input and Expected Output

Example input:

```csv
event_time,service,level,duration_ms,status_code
2026-11-20 10:15:00,api,INFO,120,200
2026-11-20 10:16:00,worker,ERROR,850,500
2026-11-20 10:17:00,api,WARNING,310,404
```

Expected output for these three records:

```csv
service,total_events,error_events,avg_duration_ms
api,2,0,215.0
worker,1,1,850.0
```

The actual output depends on the records in `data/events.csv`.

The project input dataset contains at least 20 sample records, as required by the assignment.

## 7. Optional Feature: Streaming Processing

An additional implementation is available for processing larger CSV files:

`src/process_logs_streaming.py`

The original implementation stores valid records before generating the summary.

The streaming implementation processes the CSV file row by row and maintains aggregated statistics for each service.

Run it using:

```bash
python src/process_logs_streaming.py data/events.csv output/daily_summary_streaming.csv
```

This approach reduces memory consumption when processing large input files.

The memory comparison was performed using a large sample CSV file and Linux memory measurement commands. The comparison output files were stored in the `output` directory.

## 8. Docker

The application is packaged using Docker and the official Python 3.12 slim image.

### Dockerfile

The Dockerfile uses the following instructions:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY src/ ./src/
COPY data/ ./data/

RUN mkdir -p output

CMD ["python", "src/process_logs.py", "data/events.csv", "output/daily_summary.csv"]
```

The input and output paths are passed as command-line arguments because the Python application expects them.

### Build the Docker Image

Run from the project root directory:

```bash
sudo docker build -t log-processor:1.0 .
```

The image was built successfully.

### Run the Container

Create the host output directory:

```bash
mkdir -p output
```

Run the application with a volume:

```bash
sudo docker run --rm \
  -v "$(pwd)/output:/app/output" \
  log-processor:1.0
```

The volume connects the host's `output` directory to `/app/output` inside the container.

The generated report is therefore available on the host machine.

Check the output:

```bash
ls -l output/
cat output/daily_summary.csv
```

The container execution completed successfully, and the output file was generated.

### Inspect Docker Resources

The following commands were also executed:

```bash
sudo docker images
sudo docker ps -a
sudo docker logs log-processor-container
sudo docker inspect log-processor-container
```

The named container completed with exit code `0`, and its logs confirmed successful summary generation.

Remove the named container when it is no longer needed:

```bash
sudo docker rm log-processor-container
```

## 9. Git and GitHub

Git was used to track source code and documentation changes.

The required repository name is:

`git-linux-data-pipeline`

The main branch is `main`.

The working branches are:

- `feature/log-processor`: Application development.
- `docs/project-guide`: Project documentation.

The project workflow includes commits, branch switching, stash, diff inspection, fast-forward merging, conflict resolution, revert, amend, remote configuration, and Pull Requests.

Detailed Git instructions are documented in `docs/workflow.md`.

## 10. Limitations and Future Improvements

The current project has some limitations:

- The application expects the specified CSV column names.
- Validation rules are limited to required fields and duration values.
- The output is generated as a CSV file.
- The application does not currently support a database.
- Docker image publishing to a remote registry is not configured.
- Automated CI/CD is not implemented.

Possible future improvements include:

- Supporting additional input formats.
- Adding configurable validation rules.
- Supporting more summary statistics.
- Publishing Docker images to a container registry.
- Automating the build and deployment process.

## 11. Conclusion

This project demonstrates a basic data processing pipeline using Python, Linux, Git, GitHub, and Docker.

The Python application reads and validates CSV event records and generates service-level summaries.

An additional streaming implementation demonstrates a more memory-efficient approach for large input files.

Anaconda and a Conda environment were installed and configured successfully. Docker was used to build and run the application in a container, and the generated CSV report was verified on the host machine.

The project provides practical experience with basic Data Engineering and DevOps concepts without requiring a complex deployment platform.