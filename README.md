# 🚀 DevOps Automation Engine

A Python-based automation engine that executes tasks automatically based on configuration files. This project simulates a mini DevOps automation system where tasks can be scheduled or triggered by events (such as file changes).

---

## 📋 Table of Contents

1. [Project Description](#1-project-description)
2. [How to Install and Run](#2-how-to-install-and-run)
3. [Configuration File Format](#3-configuration-file-format)
4. [Example Commands](#4-example-commands)
5. [Screenshots & Terminal Outputs](#5-screenshots--terminal-outputs)
6. [Code Architecture](#6-code-architecture)
7. [Error Handling](#7-error-handling)
8. [Functionality](#8-functionality)
9. [Code Quality](#9-code-quality)
10. [Extensibility](#10-extensibility)
11. [Deliverables](#11-deliverables)

---

## 1. Project Description

This automation engine allows users to:
- **Execute tasks at specific times** (scheduler)
- **React to changes in files or directories** (file monitoring)
- **Perform operations** like sending emails, printing messages, and cleaning folders
- **Configure everything without modifying code** (JSON-based configuration)

### Features Implemented

| Feature | Status | Description |
|---------|--------|-------------|
| CLI Interface | ✅ | start, stop, status, tasks, reload, help, exit |
| Config-based Workflow | ✅ | JSON configuration file |
| Task Scheduler | ✅ | Interval-based (every X minutes) & Daily scheduling |
| File Monitoring | ✅ | Detect new, modified, and removed files |
| Email Notifications | ✅ | SMTP emails for events |
| Logging System | ✅ | All actions logged with timestamps |

### Libraries Used (Pure Python - No External Frameworks)

| Library | Purpose |
|---------|---------|
| `json` | Parse configuration files |
| `os` | File system operations |
| `time` | Scheduling and delays |
| `threading` | Background task execution |
| `datetime` | Timestamps and time handling |
| `hashlib` | File change detection (MD5 hashing) |
| `smtplib` | Email sending via SMTP |

---

## 2. How to Install and Run

### Prerequisites
- Python 3.6 or higher
- No external packages needed (uses only Python built-in libraries)

### Installation Steps

```bash
# Clone the repository
git clone https://github.com/itsalishbach/automation-engine.git
cd automation-engine

# Or if you have the project locally
cd ~/Documents/automation-project
