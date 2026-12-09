# BitSec Server Monitoring Project

A Python-based server report analyzer developed as part of my DevOps engineering learning journey.

The project demonstrates how a simple Python application can be containerized, secured, scheduled, tested, and integrated into a CI workflow using open-source DevOps tools.

## Project Overview

The application reads server status reports, identifies offline servers, analyzes the results, and generates reports.

It is a **scheduled report analyzer**, not a real-time monitoring agent. Docker containers are executed automatically every five minutes using Linux Cron.

## Architecture

```text
Server Status Reports
         |
         v
   Python Analyzer
         |
         v
  Docker Container
         |
         v
  Cron Scheduling
         |
         v
 Generated Reports
```

The development workflow is supported by GitHub Actions:

```text
GitHub Repository
        |
        v
 GitHub Actions
        |
        v
 Automated Tests
        |
        v
 Pull Request Checks
        |
        v
 Protected Main Branch
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Report processing and analysis |
| Linux | Application environment and scheduling |
| Docker | Application containerization |
| Docker Compose | Container configuration |
| Cron | Scheduled execution |
| Git & GitHub | Version control and collaboration |
| GitHub Actions | Continuous Integration |
| Trivy | Container image vulnerability scanning |

## Key Features

- Reads and processes server status reports.
- Detects offline servers.
- Calculates server availability from report data.
- Generates timestamped analysis reports.
- Handles missing files and directories.
- Uses Docker bind mounts to preserve generated reports.
- Protects input data using read-only mounts.
- Runs containers as a non-root user.
- Applies container security restrictions and resource limits.
- Executes automatically every five minutes through Cron.
- Uses GitHub Actions to run automated tests and validate pull requests.

## Container Security

Security was incorporated into the container configuration rather than treated as an afterthought.

Implemented controls include:

- Non-root application user.
- Read-only container filesystem.
- Dropped Linux capabilities.
- `no-new-privileges` security option.
- CPU and memory limits.
- Read-only access to input data.
- Trivy vulnerability scanning.

The image was rebuilt after vulnerability remediation and subsequently returned a scan result of zero detected vulnerabilities at that time.

## CI Workflow

GitHub Actions automates the testing process.

The workflow supports:

1. Running automated tests.
2. Checking proposed changes through pull requests.
3. Preventing changes from being merged into the protected main branch when required checks fail.

A deliberate bug was introduced to test this process. The pipeline correctly failed the pull request checks. After fixing the issue and pushing the correction, the checks passed.

## Running the Project

### Prerequisites

- Linux environment
- Python 3
- Git
- Docker Engine
- Docker Compose

### Clone the repository

```bash
git clone https://github.com/FelixChatira/bitsec-devops-journey.git
```

```bash
cd bitsec-devops-journey/02-python/file-handling
```

### Run using Docker Compose

```bash
docker compose up --build
```

The Compose configuration builds and runs the analyzer. Generated reports are preserved through the configured volume or bind mount.

To stop the service:

```bash
docker compose down
```

### Inspect container output

```bash
docker compose logs
```

## Challenges and Lessons Learned

During development, I encountered:

- File path and directory structure confusion.
- Linux file permission issues.
- Docker bind mount configuration problems.
- YAML syntax errors in GitHub Actions.
- Container image vulnerabilities.
- Cron scheduling and absolute-path issues.
- Slow internet affecting dependency installation.

These challenges reinforced the importance of understanding permissions, inspecting logs, testing configurations, and troubleshooting systematically.

## What This Project Demonstrates

This project provided practical experience with:

- Python automation.
- Linux administration and scheduling.
- Docker and container orchestration fundamentals.
- Container security.
- Continuous Integration.
- GitHub pull request workflows.
- Automated testing.
- Troubleshooting and operational practices.

## Project Status

<badge>Completed learning milestone</badge>

This project established a foundation for the next stage of my DevOps journey: **AquaWatch**, followed by deeper practical work with Terraform, Ansible, and Kubernetes.

## Repository

[BitSec DevOps Journey – GitHub](https://github.com/FelixChatira/bitsec-devops-journey)

---

*Built as a hands-on learning project focused on understanding the DevOps lifecycle, not just learning individual tools.*
