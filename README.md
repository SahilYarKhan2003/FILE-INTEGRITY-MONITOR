# File Integrity Monitor

## Internship Details

- **Intern ID:** CITS3861
- **Full Name:** Sahil Yar Khan
- **Number of Weeks:** 6 Weeks
- **Project Name:** File Integrity Monitor
- **Project Domain:** Cyber Security
- **Organization:** CodTech IT Solutions

## Project Scope

The scope of this task is to develop a Python-based File Integrity Monitor (FIM) that detects changes made to files inside a monitored directory.

The application generates SHA-256 hashes for files and compares them with previously stored hash values to detect new, modified, deleted, and unchanged files.

The system also maintains an activity log containing timestamps and detected file integrity events.

## Project Description

The File Integrity Monitor is a Python-based cybersecurity application designed to monitor files for unauthorized or unexpected modifications.

The application scans files inside the `monitored_files` directory and calculates a SHA-256 hash for each file.

The generated hashes are compared with previously stored hash values in `hashes.json`.

Based on the comparison, the application identifies files as:

- New File
- Modified File
- Unchanged File
- Deleted File

Every detected event is displayed in the terminal and recorded in `logs/monitor.log` to maintain an audit trail.

## Objectives

- Understand the concept of File Integrity Monitoring.
- Generate SHA-256 hashes for files.
- Detect newly created files.
- Detect modifications made to existing files.
- Detect deleted files.
- Identify unchanged files.
- Store file hashes using JSON.
- Maintain security event logs.
- Gain practical experience with cybersecurity monitoring concepts.

## Features

- SHA-256 file hashing.
- Detection of new files.
- Detection of modified files.
- Detection of deleted files.
- Detection of unchanged files.
- Storage of file hashes using JSON.
- Timestamp-based activity logging.
- Persistent audit log generation.
- Exception handling for file and JSON errors.
- Simple command-line interface.

## Tools and Technologies Used

- Python
- Visual Studio Code
- SHA-256 Hashing
- JSON
- Logging
- File System Operations

## Python Libraries Used

- `hashlib`
- `os`
- `json`
- `logging`
- `datetime`

All libraries used in this task are included with Python.

## Project Structure

```text
File-Integrity-Monitor-Python/
│
├── monitor.py
├── hash_utils.py
├── config.json
├── hashes.json
├── requirements.txt
├── README.md
│
├── monitored_files/
│
├── logs/
│   └── monitor.log
│
├── Screenshots/
│   ├── 01_file_integrity_monitor_execution.png
│   └── 02_file_integrity_monitor_audit_log.png
│
└── File_Integrity_Monitor_Documentation.pdf