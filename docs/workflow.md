# Project Workflow and Linux Administration

## 1. Project Overview

This project is a simple CSV-based Data Engineering pipeline developed on Ubuntu Linux.

The application reads service event records, validates them, ignores incomplete or invalid records, and generates a summary report for each service.

The main output file is:

`output/daily_summary.csv`

The project uses:

- Ubuntu Linux for the development environment.
- Python and Anaconda for data processing.
- Git and GitHub for version control.
- Docker for containerization.

The purpose of the project is to practice a basic development and operations workflow.

---

## 2. Linux Environment Setup

### 2.1 System Information

The following commands were used to inspect the Linux environment:

```bash
hostnamectl
hostname -I
cat /etc/os-release
uname -r
df -h
free -h
uptime
```

The recorded system information was:

| Item | Value |
|---|---|
| Hostname | ubuntu-el |
| Operating System | Ubuntu 26.04.1 LTS |
| Kernel | 7.0.0-48-generic |
| Architecture | x86_64 |
| System Python | Python 3.14.4 |
| Git | 2.53.0 |

### 2.2 Project Directory

The project was created inside the user's Home directory.

The working directory shown during project development was:

`~/Project/git-linux-project`

The GitHub repository name required by the assignment is:

`git-linux-data-pipeline`

The following commands were used to inspect the project structure:

```bash
pwd
ls -la
tree
find . -maxdepth 3 -type f
```

The main directories are:

- `data`: Input CSV data.
- `src`: Python source code.
- `output`: Generated reports.
- `docs`: Project documentation.

### 2.3 Python and Git

Python and Git versions were checked using:

```bash
python3 --version
git --version
```

The recorded versions were:

- Python 3.14.4
- Git 2.53.0

On Ubuntu, Git and Python virtual environment support can be installed using:

```bash
sudo apt update
sudo apt install -y git python3 python3-venv
```

---

## 3. Python Environment Management

### 3.1 Python Virtual Environment

A Python virtual environment was created to separate project dependencies from the system Python installation.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The environment can be deactivated using:

```bash
deactivate
```

The `.venv` directory is excluded from Git.

### 3.2 Anaconda Installation

Anaconda was installed successfully on Ubuntu.

The installation was performed using the Linux installer.

Conda initialization was enabled, and the shell configuration was reloaded.

```bash
source ~/.bashrc
conda --version
```

The recorded Conda version was:

`26.5.3`

### 3.3 Conda Environment Creation

A separate Conda environment was created for the project:

```bash
conda create -n data-pipeline python=3.12 -y
```

The environment was activated:

```bash
conda activate data-pipeline
```

The Python version was checked:

```bash
python --version
```

The environment was successfully verified with:

`Python 3.12.16`

The available Conda environments were checked using:

```bash
conda env list
```

The `data-pipeline` environment appeared in the environment list and was marked as active.

### 3.4 Proxy Configuration

During package installation, network access to external repositories required the Windows host's v2rayN proxy.

The proxy was configured in the Conda configuration file:

`~/.condarc`

The configuration used was:

```yaml
proxy_servers:
  http: http://10.0.2.2:10808
  https: http://10.0.2.2:10808
```

The settings were inspected using:

```bash
conda config --show proxy_servers
```

After correcting the proxy configuration, Conda successfully retrieved package metadata and created the Python 3.12 environment.

No passwords, private keys, or access tokens were stored in the project documentation.

---

## 4. File Permissions

File permissions were inspected using:

```bash
ls -l
```

The following permission commands were used:

```bash
chmod 640 data/events.csv
chmod 750 src
```

A private sample file was also created:

```bash
touch data/private_sample.txt
chmod 600 data/private_sample.txt
```

### Permission Explanation

Linux permissions control access for three categories:

- Owner
- Group
- Others

The permission examples mean:

| Permission | Explanation |
|---|---|
| 640 | Owner can read and write; group can read; others have no access. |
| 750 | Owner has full permissions; group can read and execute; others have no access. |
| 600 | Only the owner can read and write. |

For files, execute permission allows a file to be run as a program.

For directories, execute permission allows users to access and traverse the directory.

---

## 5. Archive Creation

A compressed archive of the input data was created using:

```bash
tar -czf input-data.tar.gz data/
```

The archive contents were listed using:

```bash
tar -tzf input-data.tar.gz
```

The archive was stored in the project directory as:

`input-data.tar.gz`

This provides a compressed copy of the input data for storage or transfer.

---

## 6. Network Configuration and Connectivity

### 6.1 Network Interfaces

The network interfaces were inspected using:

```bash
ip addr show
```

The routing table was inspected using:

```bash
ip route
```

The recorded network configuration included:

| Item | Value |
|---|---|
| Main interface | enp0s3 |
| IPv4 address | 192.168.1.13/24 |
| Default gateway | 192.168.1.1 |
| Docker bridge address | 172.17.0.1 |

The default route was shown through the `enp0s3` interface.

### 6.2 Connectivity Checks

The gateway and an external destination can be checked using:

```bash
ping -c 4 192.168.1.1
ping -c 4 google.com
```

The network route can be inspected using:

```bash
traceroute google.com
```

These commands are used to check local network connectivity, external connectivity, and the route to a remote destination.

### 6.3 Proxy Access for External Services

External package repositories and Docker Hub required proxy access during the setup process.

The Windows host's v2rayN HTTP proxy was accessed from Ubuntu using:

`10.0.2.2:10808`

The Docker Registry connection was checked using:

```bash
curl -I -x http://10.0.2.2:10808 \
  https://registry-1.docker.io/v2/
```

The Registry returned HTTP `401 Unauthorized`, which is an expected response for an unauthenticated request.

The Docker authentication endpoint was also checked through the proxy. The token request returned HTTP `200`.

After proxy configuration, the Python base image was downloaded successfully:

```bash
sudo docker pull python:3.12-slim
```

The Docker image build then completed successfully.

The proxy configuration was also applied to the Docker service using a systemd drop-in file.

The Docker service environment was inspected with:

```bash
sudo systemctl show --property=Environment docker
```

The proxy configuration was necessary because direct access to Docker Hub returned HTTP `403 Forbidden`.

---

## 7. System Health Monitoring

System health was inspected using:

```bash
df -h
free -h
uptime
top
```

The following values were recorded during one system check.

### 7.1 Disk Usage

| Filesystem | Total Size | Used | Available | Usage |
|---|---:|---:|---:|---:|
| `/` | 40 GB | 14 GB | 25 GB | 36% |
| `/data` | 25 GB | Approximately 2.4 MB | Approximately 25 GB | 1% |
| `/backup` | 9.8 GB | Approximately 2.2 MB | Approximately 9.3 GB | 1% |

### 7.2 Memory Usage

| Resource | Recorded Value |
|---|---:|
| Total RAM | 3.3 GiB |
| Used RAM | 1.2 GiB |
| Free RAM | 456 MiB |
| Available RAM | 2.0 GiB |
| Total Swap | 3.8 GiB |
| Used Swap | 0 |

### 7.3 Uptime

The recorded uptime information included:

- Uptime: 28 minutes
- Logged-in users: 3
- Load average: 0.02, 0.01, 0.02

These values represent the system state at the time of inspection.

The available disk space and memory were sufficient for the project.

---

## 8. Python CSV Processing

The main application is located at:

`src/process_logs.py`

It accepts an input CSV path and an output CSV path as command-line arguments.

Example:

```bash
python src/process_logs.py data/events.csv output/daily_summary.csv
```

The input CSV contains the following columns:

```text
event_time,service,level,duration_ms,status_code
```

The application performs the following operations:

1. Reads the CSV file.
2. Checks that required fields are present.
3. Ignores incomplete records.
4. Ignores non-numeric, negative, or invalid duration values.
5. Counts total valid events for each service.
6. Counts ERROR events for each service.
7. Calculates the average duration for each service.
8. Writes the summary to `output/daily_summary.csv`.

The output columns are:

```text
service,total_events,error_events,avg_duration_ms
```

The application uses Python's standard library, including `csv`, `os`, `math`, and `argparse`.

---

## 9. Optional Feature: Streaming CSV Processing

An additional implementation was added for large CSV files:

`src/process_logs_streaming.py`

The original implementation stores valid rows in memory before generating the summary.

The streaming implementation processes records one by one and maintains aggregated statistics for each service.

It maintains:

- Total events.
- Error events.
- Sum of event durations.

The average duration is calculated after processing the input file.

Run the streaming version using:

```bash
python src/process_logs_streaming.py \
  data/events.csv \
  output/daily_summary_streaming.csv
```

### Memory Comparison

A large CSV dataset containing 500,000 rows was used for the memory comparison.

Linux `/usr/bin/time -v` was used to measure the maximum resident memory.

Example commands:

```bash
/usr/bin/time -v -o output/original_memory.txt \
  python src/process_logs.py \
  data/large_events.csv \
  output/large_summary_original.csv
```

```bash
/usr/bin/time -v -o output/streaming_memory.txt \
  python src/process_logs_streaming.py \
  data/large_events.csv \
  output/large_summary_streaming.csv
```

The `Maximum resident set size` field can be compared in the two measurement files.

The streaming implementation uses less memory because it does not keep all valid input records in a list.

---

## 10. Git Version Control

Git was used to track source code and documentation changes.

The required repository name is:

`git-linux-data-pipeline`

The main branch is:

`main`

The two working branches are:

- `feature/log-processor`
- `docs/project-guide`

### 10.1 Git Configuration

Git user information can be configured using:

```bash
git config user.name "Your Name"
git config user.email "you@example.com"
```

The repository status can be inspected using:

```bash
git status
```

### 10.2 .gitignore

The `.gitignore` file excludes unnecessary local files and directories, including:

- `.venv/`
- `venv/`
- `__pycache__/`
- Python compiled files
- Temporary files
- `.env` files

Virtual environments and sensitive local configuration files should not be committed.

### 10.3 Branching

The feature branch is used for application development:

```bash
git switch -c feature/log-processor
```

The documentation branch is used for README and workflow changes:

```bash
git switch main
git switch -c docs/project-guide
```

Changes are staged and committed using meaningful messages:

```bash
git add src/
git commit -m "feat: add log processing"
```

Documentation changes can be committed using:

```bash
git add README.md docs/workflow.md
git commit -m "docs: update project documentation"
```

---

## 11. Git Stash

Git stash temporarily saves uncommitted changes without creating a commit.

A temporary change can be created and stashed using:

```bash
git switch feature/log-processor

echo "Temporary change for stash practice" > stash-demo.txt

git stash push -u -m "temporary log changes"
```

The saved changes can be inspected using:

```bash
git stash list
git stash show -p
```

After switching branches, the changes can be restored:

```bash
git switch docs/project-guide
git switch feature/log-processor
git stash pop
```

The `-u` option includes untracked files in the stash.

---

## 12. Inspecting Git Changes

The following commands are used to inspect changes and commit history.

### git diff

Displays changes in tracked files that have not been staged:

```bash
git diff
```

### git diff --staged

Displays changes that have been staged and are ready to be committed:

```bash
git diff --staged
```

### git log

Displays the commit history:

```bash
git log --oneline --graph --all
```

### git show

Displays the details and changes of a specific commit:

```bash
git show HEAD
```

These commands help review changes before committing and understand the project history.

---

## 13. Git Merge and Conflict Resolution

### 13.1 Fast-Forward Merge

A fast-forward merge is possible when the target branch has not received new commits since the feature branch was created.

Example:

```bash
git switch main
git merge feature/log-processor
```

Git can move the `main` branch pointer forward without creating a separate merge commit.

### 13.2 Merge Conflict

A merge conflict can occur when two branches modify the same part of a file differently.

For this exercise, the same README title can be changed on two separate branches.

Git marks the conflicting sections using markers such as:

```text
<<<<<<< HEAD
Title from the current branch
=======
Title from the other branch
>>>>>>> docs/project-guide
```

The conflict is resolved manually by editing the file, choosing the desired content, and removing all conflict markers.

After resolving the conflict:

```bash
git add README.md
git commit -m "merge: resolve README conflict"
```

The final file should no longer contain conflict markers.

---

## 14. HEAD, Revert, and Reset

### 14.1 HEAD

`HEAD` refers to the current commit checked out in the working directory.

It can be inspected using:

```bash
git status
git log --oneline -5
git show HEAD
```

### 14.2 git revert

`git revert` creates a new commit that reverses the changes introduced by an earlier commit.

Example:

```bash
git revert HEAD
```

It preserves the existing commit history and is generally safer for shared branches.

### 14.3 git reset

`git reset` moves the current branch pointer to an earlier commit.

Its main modes are:

- `--soft`: Keeps changes staged.
- `--mixed`: Keeps changes in the working directory but unstages them.
- `--hard`: Discards staged and unstaged changes.

Example:

```bash
git reset --soft HEAD~1
```

### Main Difference

| Feature | git revert | git reset |
|---|---|---|
| Creates a new commit | Yes | No |
| Preserves previous commit history | Yes | Moves the branch pointer |
| Suitable for shared branches | Yes | Generally no |
| Can discard local changes | No, not by itself | Yes, with `--hard` |

For shared project history, `git revert` is the safer way to reverse a commit.

---

## 15. Git Commit Amend

The `git commit --amend` command modifies the most recent commit.

It was used as a practice operation on a separate branch rather than on a published commit.

Example:

```bash
git switch -c practice/amend

echo "Amend practice" > amend-demo.txt
git add amend-demo.txt
git commit -m "add temporary file"

git log -1 --oneline

git commit --amend -m "docs: demonstrate commit amend"

git log -1 --oneline
```

Amending a commit creates a new commit object, so the commit hash changes.

This operation should not be used on published commits unless the consequences of rewriting history are understood.

---

## 16. Git Remote and Branch Tracking

Remote repositories allow local Git repositories to communicate with GitHub.

Check configured remotes:

```bash
git remote -v
```

### origin and upstream

- `origin` refers to the user's own GitHub repository.
- `upstream` refers to the original repository when the project has been forked.

If the repository was created directly in the user's GitHub account and was not forked, an `upstream` remote is not required.

### Branch Tracking

A local branch can track its corresponding remote branch:

```bash
git push -u origin main
git branch -vv
```

The `-u` option configures the tracking relationship for future push and pull commands.

### Fetch, Pull, and Push

`git fetch` downloads remote changes without merging them:

```bash
git fetch origin
```

`git pull` downloads and integrates remote changes:

```bash
git pull origin main
```

`git push` uploads local commits to the remote repository:

```bash
git push origin main
```

---

## 17. GitHub Authentication and Pull Requests

GitHub authentication must use a secure method.

Supported methods include:

- SSH authentication.
- HTTPS authentication using a Personal Access Token.

A Personal Access Token must be entered securely when requested.

Tokens, passwords, and private SSH keys must never be included in:

- Repository files.
- Git commits.
- Repository URLs.
- Screenshots.
- Documentation.

The documentation branch is:

`docs/project-guide`

For the documentation Pull Request:

- Base repository: the user's own GitHub repository.
- Base branch: `main`.
- Compare branch: `docs/project-guide`.

After reviewing the changes, the Pull Request can be merged into `main`.

---

## 18. Docker Containerization

Docker was installed and used to package the Python application.

The Dockerfile uses the official Python 3.12 slim image.

The Dockerfile contains:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY src/ ./src/
COPY data/ ./data/

RUN mkdir -p output

CMD ["python", "src/process_logs.py", "data/events.csv", "output/daily_summary.csv"]
```

### 18.1 Docker Image Build

The initial image download encountered HTTP `403 Forbidden` errors from Docker Hub.

The issue was addressed by configuring the Windows host's v2rayN proxy for the Ubuntu environment and Docker service.

After the proxy was configured, the base image was downloaded:

```bash
sudo docker pull python:3.12-slim
```

The application image was built successfully:

```bash
sudo docker build -t log-processor:1.0 .
```

The image name and tag are:

`log-processor:1.0`

### 18.2 Running the Container with a Volume

The output directory was created on the host:

```bash
mkdir -p output
```

The container was run using:

```bash
sudo docker run --rm \
  -v "$(pwd)/output:/app/output" \
  log-processor:1.0
```

The volume maps the host output directory to `/app/output` inside the container.

The application completed successfully and generated:

`output/daily_summary.csv`

The terminal output confirmed:

```text
Summary created successfully.
Output: output/daily_summary.csv
```

The generated file was checked on the host using:

```bash
ls -l output/
cat output/daily_summary.csv
```

### 18.3 Named Container

A named container was also created to inspect its state and logs:

```bash
sudo docker run --name log-processor-container \
  -v "$(pwd)/output:/app/output" \
  log-processor:1.0
```

The container completed successfully with exit code `0`.

### 18.4 Docker Inspection Commands

The following Docker commands were executed.

#### docker images

```bash
sudo docker images
```

Lists the Docker images available on the local machine, including their repository names, tags, IDs, and sizes.

#### docker ps -a

```bash
sudo docker ps -a
```

Lists all containers, including running and stopped containers.

The project container appeared with an `Exited (0)` status, indicating that the application finished successfully.

#### docker logs

```bash
sudo docker logs log-processor-container
```

Displays the output produced by the container.

The logs confirmed that the summary report was created successfully.

#### docker inspect

```bash
sudo docker inspect log-processor-container
```

Displays detailed information about a container, including its configuration, command arguments, mounts, network settings, and execution state.

These commands were used to verify the image, container, execution result, and output generation.

---

## 19. Simple DevOps Lifecycle

The project follows a simple manual DevOps lifecycle.

### 19.1 Development

The Python application and supporting files are developed and maintained in the Linux environment.

The input CSV is processed and validated by the application.

### 19.2 Version Control

Git tracks source code and documentation changes.

The work is separated into feature and documentation branches.

Meaningful commits provide a history of the development process.

### 19.3 Review and Integration

Changes are inspected using Git diff and log commands.

Branches are merged into the main branch after reviewing their changes.

Merge conflicts are resolved manually when necessary.

### 19.4 Build

Docker builds a container image using the Dockerfile:

```bash
sudo docker build -t log-processor:1.0 .
```

The image is tagged with version `1.0`.

### 19.5 Verification

The container is executed manually:

```bash
sudo docker run --rm \
  -v "$(pwd)/output:/app/output" \
  log-processor:1.0
```

The generated CSV report is checked to verify that the application completed successfully.

Docker logs and container inspection commands are also used to review the execution.

### 19.6 Release

The Docker image is versioned as:

`log-processor:1.0`

The image can be published to a container registry when required.

Automated CI/CD is not implemented in this project. The development, build, verification, and release workflow is performed manually.

---

## 20. Security and Repository Hygiene

The following practices are used to keep the repository clean and secure:

- Python virtual environments are excluded from Git.
- Temporary and compiled Python files are ignored.
- `.env` files are excluded from version control.
- Passwords, tokens, and private keys are not committed.
- Git commits use meaningful messages.
- Destructive Git commands are avoided unless their effects are understood.

---

## 21. Conclusion

This project demonstrates a basic Data Engineering and DevOps workflow using Linux, Python, Anaconda, Git, GitHub, and Docker.

The Linux environment was inspected, file permissions were configured, input data was archived, and system resources and network settings were reviewed.

The Python application processes CSV event data and generates service-level summary reports.

An additional streaming implementation demonstrates memory-efficient processing for large CSV files.

Anaconda was installed successfully, and the `data-pipeline` Conda environment was created and verified with Python 3.12.16.

Docker was successfully used to build the application image, run the container, generate the output CSV file, and inspect the image and container using Docker commands.

The project demonstrates the basic stages of development, version control, containerization, verification, and release without requiring an automated CI/CD system.