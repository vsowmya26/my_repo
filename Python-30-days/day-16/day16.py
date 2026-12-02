# # Filesystem inspection
from pathlib import Path

script_dir = Path(__file__).resolve().parent
total_file_count = 0
log_dir = script_dir / "logs"
print(log_dir)
if log_dir.exists() and log_dir.is_dir():
    print(f"Log Directory Exists:  True\n")
    print(f"Log files:")
    for file in log_dir.glob("*.log"):
        print(file.name)
        total_file_count += 1
else:
    print(f"Log Directory Exists:  False")

print(f"Script Directory: {script_dir}")
print(f"Total Log Files: {total_file_count}")

# Task 2: Directory creation
from pathlib import  Path

script_dir = Path(__file__).resolve().parent
base_dir = Path(script_dir/"diagnostics")

create_dir = [
    Path(base_dir /"reports"),
    Path(base_dir /"backups")
]

if not base_dir.exists():
    base_dir.mkdir(parents=True, exist_ok=True)
    print("Diagnostics directory created")
else:
    print("Diagnostics directory already exists")

for dir in create_dir:
        dir.mkdir(parents=True, exist_ok=True)
        print(f"Directory created/verified: {dir}")

# Task 3: Copy log files using shutil
from pathlib import Path
import shutil

log_dir = Path(__file__).resolve().parent / "logs"
destination_dir = Path(__file__).resolve().parent / "diagnostics" / "backups"
total_files_copied = 0
destination_dir.mkdir(parents=True, exist_ok=True)
print("Backup Started")

for file in log_dir.glob("*.log"):
    shutil.copy2(file, destination_dir)
    total_files_copied += 1
    print(f"Copied: {file.name}")

if total_files_copied > 0:
    print("Backup completed")
else:
    print("No log files found to copy")

print(f"Total files copied: {total_files_copied}")

for file in destination_dir.glob("*.log"):
    print(f"Backup: {file.name}")
    print(f"Size: {file.stat().st_size} bytes")

# Task 4: Disk usage monitoring
import shutil

usage = shutil.disk_usage("C:/")
disk_utilisation = (usage.used / usage.total) * 100
print(f"Disk Utilisation: {disk_utilisation:.2f}%")

print(f"Total: {usage.total/1024**3:.2f} GB")
print(f"Used: {usage.used/1024**3:.2f} GB")
print(f"Free: {usage.free/1024**3:.2f} GB")

if disk_utilisation >= 85:
    print("CRITICAL: Disk usage exceeds 85%")
elif disk_utilisation >= 70:
    print("WARNING: Disk usage exceeds 70%")
else:
    print("HEALTHY: Disk usage is within acceptable limits")

# Task 5: Archive log backups
import shutil
from pathlib import Path
archive_dir = Path(__file__).resolve().parent / "diagnostics" 
 
if not archive_dir.exists():
    archive_dir.mkdir(parents=True, exist_ok=True)
archive_path =shutil.make_archive(base_name=str(archive_dir/"logs_backup"), format="zip", root_dir=archive_dir / "backups")

if Path(archive_path).exists():
    print(f"Archive created at: {archive_path}") 