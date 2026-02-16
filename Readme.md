# 🔐 File Integrity Monitor (SHA-256 Based)

A simple Python-based File Integrity Monitoring (FIM) tool that detects:

- ✅ Modified files
- ➕ New files
- ❌ Deleted files

It uses SHA-256 hashing to track file changes between scans.

---

## 📌 Features

- Recursive directory scanning
- SHA-256 file hashing
- JSON-based hash database
- Automatic integrity report generation
- Baseline creation on first run

---

## 🛠 How It Works

1. First run:
   - Creates a baseline hash database (`hash_database.json`)
2. Subsequent runs:
   - Compares current hashes with stored baseline
   - Generates `integrity_report.txt`
   - Updates hash database

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/file-integrity-monitor.git
cd file-integrity-monitor
```

No external dependencies required.

---

## ▶ Usage

```bash
python file_integrity_monitor.py
```

Enter the directory path when prompted.

---

## 📄 Output Example

```
FILE SYSTEM INTEGRITY REPORT
Scan Time: 2026-02-16 10:00:00

Modified Files:
 - /home/user/test.txt

New Files:
 + /home/user/new_file.txt

Deleted Files:
 x /home/user/old_file.txt
```

---

## 📦 Requirements

- Python 3.6+

(Standard library only — no external packages required)

---

## ⚠ Limitations

- Does not detect real-time changes (manual scan only)
- Does not handle symbolic links separately
- Hash database stored locally

---

## 📜 License

MIT License

---

## 👤 Author

Your Name  
Cybersecurity Enthusiast | Python Developer
