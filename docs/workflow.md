# Linux System Administration and Network Checks

## 1. File Permissions

- Checked file permissions using `ls -l`.
- Set `data/events.csv` permission to `640`.
- Set `src` directory permission to `750`.
- Created `data/private_sample.txt` with permission `600`.

### File and Directory Permissions

File permissions control reading, writing, and executing file contents.

Directory permissions control listing directory contents, creating or deleting entries, and accessing files inside the directory.

## 2. Archive Creation

Created a compressed archive using:

```bash
tar -czf input-data.tar.gz data/
```

Listed archive contents using:

```bash
tar -tzf input-data.tar.gz
```

## 3. Network Status

- Network interface: enp0s3
- IP address: 192.168.1.13
- Default gateway: 192.168.1.1
- Gateway ping: Successful
- Destination ping (`google.com`): Successful
- Traceroute: Installed
- Traceroute test: Successfully traced the route to google.com. 

## 4. System Health

System health was checked using `df -h`, `free -h`, `uptime`, and `top`.

### Disk Usage (`df -h`)

- Root filesystem (`/`): 40 GB total, 14 GB used, 25 GB available (36% usage).
- Data filesystem (`/data`): 25 GB total, approximately 2.4 MB used (1% usage).
- Backup filesystem (`/backup`): 9.8 GB total, approximately 2.2 MB used (1% usage).

### Memory Usage (`free -h`)

- Total RAM: 3.3 GiB
- Used RAM: 1.4 GiB
- Free RAM: 465 MiB
- Available RAM: 2.0 GiB
- Total Swap: 3.8 GiB
- Used Swap: 72 KiB

### System Uptime (`uptime`)

- System uptime: 51 minutes
- Logged-in users: 3
- Load average: 0.14, 0.15, 0.09

### Running Processes (`top`)

- Total tasks: 226
- Running tasks: 1
- Sleeping tasks: 225
- Stopped tasks: 0
- Zombie tasks: 0
- CPU idle: 96.3%

## 5. Conclusion

File permissions were checked and configured. The input data was archived successfully. Network connectivity and system resource usage were also checked. The system was running normally during the check. Disk space and available memory were sufficient. CPU usage was low, and no zombie processes were detected.

## Optional Feature: Streaming CSV Processing

A second log processing script named `process_logs_streaming.py` was added.

Unlike the original implementation, which stores all valid CSV rows in a list, the streaming version processes each row individually.

For each valid row, it updates the corresponding service statistics:
- Total events
- Error events
- Sum of durations

The average duration is calculated after all rows have been processed.

### Memory Usage

The original implementation stores all valid rows in memory, so its memory usage grows with the input file size.

The streaming implementation does not store all rows. It only maintains aggregated statistics for each service, reducing memory consumption for large CSV files.

### Comparison

Both scripts were executed using the same input CSV file. Their summary outputs were compared to verify that they produce equivalent results.

## Memory Usage Comparison

A CSV file containing 500,000 rows was generated to compare the memory consumption of the two implementations.

The maximum resident memory was measured using the Linux `/usr/bin/time -v` command.

| Implementation | Maximum resident memory |
|---|---:|
| Original implementation | [Insert value in KB] |
| Streaming implementation | [Insert value in KB] |

The original implementation stores all valid rows in a list. Therefore, its memory consumption increases with the number of input rows.

The streaming implementation processes rows individually and stores only aggregated statistics for each service. This reduces memory usage when processing large CSV files.
