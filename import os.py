import os
import hashlib
import json
from datetime import datetime

HASH_DB = "hash_database.json"
REPORT_FILE = "integrity_report.txt"


def calculate_hash(file_path):
    """Generate SHA-256 hash for a file"""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                sha256.update(chunk)
        return sha256.hexdigest()
    except (PermissionError, FileNotFoundError):
        return None


def scan_directory(directory):
    """Scan directory and generate hash for each file"""
    file_hashes = {}

    for root, _, files in os.walk(directory):
        for name in files:
            file_path = os.path.join(root, name)
            file_hash = calculate_hash(file_path)
            if file_hash:
                file_hashes[file_path] = file_hash

    return file_hashes


def load_old_hashes():
    """Load previous hash database"""
    if os.path.exists(HASH_DB):
        with open(HASH_DB, "r") as f:
            return json.load(f)
    return {}


def save_hashes(hashes):
    """Save current hash database"""
    with open(HASH_DB, "w") as f:
        json.dump(hashes, f, indent=4)


def compare_hashes(old, new):
    """Compare old and new hashes"""
    modified = []
    new_files = []
    deleted = []

    for file in new:
        if file not in old:
            new_files.append(file)
        elif old[file] != new[file]:
            modified.append(file)

    for file in old:
        if file not in new:
            deleted.append(file)

    return modified, new_files, deleted


def generate_report(modified, new_files, deleted):
    """Generate integrity report"""
    with open(REPORT_FILE, "w") as report:
        report.write("FILE SYSTEM INTEGRITY REPORT\n")
        report.write(f"Scan Time: {datetime.now()}\n\n")

        report.write("Modified Files:\n")
        for f in modified:
            report.write(f" - {f}\n")

        report.write("\nNew Files:\n")
        for f in new_files:
            report.write(f" + {f}\n")

        report.write("\nDeleted Files:\n")
        for f in deleted:
            report.write(f" x {f}\n")

    print("Report generated:", REPORT_FILE)


def main():
    directory = input("Enter directory path to monitor: ").strip()

    if not os.path.isdir(directory):
        print("Invalid directory path.")
        return

    print("Scanning directory...")
    current_hashes = scan_directory(directory)
    old_hashes = load_old_hashes()

    if not old_hashes:
        save_hashes(current_hashes)
        print("Baseline created. No previous data to compare.")
        return

    modified, new_files, deleted = compare_hashes(old_hashes, current_hashes)
    generate_report(modified, new_files, deleted)
    save_hashes(current_hashes)

    print("Scan completed.")


if __name__ == "__main__":
    main()
