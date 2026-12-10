# Linux System Administration and Network Checks

## File Permissions

- Checked file permissions using `ls -l`.
- Set `data/events.csv` permission to `640`.
- Set `src` directory permission to `750`.
- Created `data/private_sample.txt` with permission `600`.

### File and Directory Permissions

File permissions control reading, writing, and executing file contents.

Directory permissions control listing directory contents, creating or deleting entries, and accessing files inside the directory.

## Archive Creation

Created a compressed archive using:

```bash
tar -czf input-data.tar.gz data/
```

Listed archive contents using:

```bash
tar -tzf input-data.tar.gz
```

## Network Status

- Network interface: enp0s3
- IP address: 192.168.1.13
- Default gateway: 192.168.1.1
- Gateway ping: Successful
- Destination ping (`google.com`): Successful
- Traceroute: Installed
- Traceroute test: Successfully traced the route to google.com. 

## System Health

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

## Conclusion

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
| Original implementation | 242344 KB |
| Streaming implementation | 15788 KB |

The original implementation stores all valid rows in a list. Therefore, its memory consumption increases with the number of input rows.

The streaming implementation processes rows individually and stores only aggregated statistics for each service. This reduces memory usage when processing large CSV files.

## Git Change Inspection

The following Git commands were used to inspect and compare project changes.

### 1. git diff

This command displays changes in tracked files that have not been staged yet.

Example:
```bash
git diff
```

### 2. git diff --staged

This command displays changes that have been added to the staging area and are ready to be committed.

Example:
```bash
git diff --staged
```

### 3. git log --oneline --graph

This command displays the commit history in a compact graphical format, including branches and merge history.

Example:
```bash
git log --oneline --graph --all
```

### 4. git show

This command displays details of a specific commit, including its changes.

Example:
```bash
git show HEAD
```

These commands help inspect modifications before committing and understand the project's Git history.

## Difference Between Git Revert and Git Reset

Both `git revert` and `git reset` are used to undo changes in Git, but they work differently.

### 1. git revert

The `git revert` command undoes the changes introduced by a specific commit by creating a new commit.

- It does not delete the previous commit from history.
- It is safer when working with shared branches.
- It preserves the project history.

Example:

```bash
git revert HEAD
```

This creates a new commit that reverses the changes introduced by the latest commit.

### 2. git reset

The `git reset` command moves the current branch pointer to an earlier commit.

It has three main modes:

- `--soft`: Moves HEAD but keeps changes staged.
- `--mixed`: Moves HEAD and unstages changes, but keeps them in the working directory. This is the default mode.
- `--hard`: Moves HEAD and discards staged and unstaged changes.

Example:

```bash
git reset --soft HEAD~1
```

This moves the branch back one commit while keeping the changes staged.

### Main Differences

| Feature | git revert | git reset |
|---|---|---|
| Creates a new commit | Yes | No |
| Preserves previous history | Yes | No, it moves the branch pointer |
| Suitable for shared branches | Yes | Generally no |
| Can discard local changes | No, not by itself | Yes, with `--hard` |

**Conclusion:** `git revert` is generally safer for undoing commits in shared repositories because it preserves history. `git reset` is more suitable for modifying local, unpublished commit history.

## Git Remote and Branch Tracking

Git Remote allows a local repository to communicate with repositories hosted on platforms such as GitHub.

### 1. Checking Remote Repositories

The following command displays configured remote repositories:

```bash
git remote -v
```

In this project, `origin` refers to the GitHub repository.

### 2. Origin and Upstream

- `origin`: The remote repository owned by the user.
- `upstream`: The original repository from which a project was forked.

If the project is created directly in the user's GitHub account rather than forked, an upstream remote is not required.

### 3. Remote Branch Tracking

Remote branch tracking connects a local branch to its corresponding remote branch.

The following commands show branch tracking information:

```bash
git branch -vv
git push -u origin main
```

The `-u` option sets the upstream tracking branch for future push and pull operations.

### 4. Difference Between Fetch, Pull, and Push

**git fetch**

Downloads new commits and remote branch information without automatically merging them into the current local branch.

```bash
git fetch origin
```

**git pull**

Downloads changes from a remote branch and integrates them into the current local branch.

```bash
git pull origin main
```

**git push**

Uploads local commits to a remote repository.

```bash
git push origin main
```

### Summary

- `fetch`: Downloads remote changes without merging.
- `pull`: Downloads and integrates remote changes.
- `push`: Uploads local commits to the remote repository.