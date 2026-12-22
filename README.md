# Automated File Backup System

## Project Overview

The Automated File Backup System is a beginner-friendly Python project that automatically creates backups of files stored in a source folder.

It copies files into a separate backup directory, creates timestamp-based backup folders, and maintains a log of backup activities.

## Objectives

- Automate the process of file backup.
- Understand file and directory handling in Python.
- Learn how to copy files using Python.
- Implement basic error handling.
- Maintain backup activity logs.

## Technologies Used

- Python 3
- OS Module
- Shutil Module
- Datetime Module
- Visual Studio Code

## Features

- Automatically copies files from the source folder.
- Creates separate backup folders with timestamps.
- Maintains previous backups.
- Detects an empty source folder.
- Handles file-copying errors.
- Generates a backup activity log.
- Displays backup status and file counts.

## Project Structure

```text
automated-file-backup/
│
├── source/
│   ├── document1.txt
│   └── document2.txt
│
├── backups/
│   └── backup_timestamp/
│
├── logs/
│   └── backup.log
│
├── backup.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Install Python 3 on your system.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Place the files you want to back up inside the `source` folder.
5. Open the terminal in the project directory.

## Execution

Run the following command:

```bash
python backup.py
```

The program automatically creates a timestamped backup folder and copies the source files into it.

## Sample Output

```text
===== BACKUP REPORT =====
Date and Time: [Current Date and Time]
Files Backed Up: 2
Failed Files: 0
Backup Location: backups\backup_timestamp
Backup Status: SUCCESS

Backup process completed!
```

## Learning Outcomes

Through this project, I learned:

- Python file handling.
- Creating and managing directories.
- Copying files using the Shutil module.
- Working with date and time.
- Implementing exception handling.
- Creating and maintaining log files.
- Automating basic backup operations.

## Future Improvements

- Schedule automatic backups.
- Support backup of subdirectories.
- Add backup restoration functionality.
- Implement backup compression.
- Add backup verification.

## Conclusion

The Automated File Backup System demonstrates how Python can be used to automate basic file management tasks. It provides a simple introduction to backup automation, error handling, and logging, which are useful concepts in system administration and DevOps.