
# from datetime import datetime
# # # Get the current date and time
# current_time = datetime.now()
# print(current_time)

# # Format a timestamp using strftime()
# formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
# print(formatted_time)

# # Convert a string into a datetime object using strptime()
# log_time = "2026-12-02 10:30:00"

# parsed_time = datetime.strptime(log_time, "%Y-%m-%d %H:%M:%S")
# print(parsed_time)

# # Calculate time differences using timedelta()
# from datetime import datetime, timedelta

# # current_time = datetime.now()
# old_time = current_time - timedelta(hours=2)

# print(old_time)

# Task 1: SRE server timestamp generator
# from datetime import datetime

# current_time = datetime.now()

# print("Server Monitoring Timestamp")
# print("---------------------------")
# print(f"Current Timestamp: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
# print(f"Year: {current_time.year}")
# print(f"Month: {current_time.month}")
# print(f"Day: {current_time.day}")
# print(f"Hour: {current_time.hour}")
# print(f"Minute: {current_time.minute}")

# Task 2: Server Downtime Calculator
# from datetime import datetime, timedelta

# outage_start = "2026-12-02 10:15:00"
# outage_end = "2026-12-02 12:45:00"

# start_time = datetime.strptime(outage_start, '%Y-%m-%d %H:%M:%S')
# end_time = datetime.strptime(outage_end, '%Y-%m-%d %H:%M:%S')
# if end_time < start_time:
#     print("Invalid outage timestamps")

# total_downtime = end_time - start_time
# total_seconds = total_downtime.total_seconds()

# hours = int(total_seconds // 3600)
# minutes = int((total_seconds % 3600) // 60)

# print("Server Monitoring Timestamp")
# print("---------------------------")
# print(f"Outage Start: {datetime.strptime(outage_start, '%Y-%m-%d %H:%M:%S')}")
# print(f"Outage End: {datetime.strptime(outage_end, '%Y-%m-%d %H:%M:%S')}")
# print(f"Total Downtime: {hours} hours {minutes} minutes")
# print(f"Total Downtime in Minutes: {int(total_downtime.total_seconds() / 60)}")

# Task 3: Stale Log File Detection
# from pathlib import Path
# from datetime import datetime, timedelta
# import os

# log_file_path = log_file_path = Path(os.getcwd()) / "day-16" / "logs" 
# current_time = datetime.now()

# print("Production Log Monitoring Report")
# print("--------------------------------")
# for log_file in log_file_path.glob("*.log"):
#     file_modified_time = datetime.fromtimestamp(log_file.stat().st_mtime)
#     file_age = current_time - file_modified_time
  

#     if file_age > timedelta(hours=24):
#         print(f"{log_file.name}: STALE")
#     else:
#         print(f"{log_file.name}: ACTIVE")

# Task 4: SSL Certificate Expiry Monitoring
# from datetime import datetime

# certificate_expiry = "2026-12-20"
# certificate_expiry = datetime.strptime(certificate_expiry, "%Y-%m-%d").date()
# current_date = datetime.now().date()  

# days_remaining_for_expiry = (certificate_expiry - current_date).days

# print("SSL Certificate Monitoring")
# print("--------------------------------------") 
# print(f"Certificate Expiry Date: {certificate_expiry.strftime('%Y-%m-%d')}")
# print(f"Days Remaining for Expiry: {days_remaining_for_expiry}")
# if days_remaining_for_expiry < 0:
#     print("Certificate Status: EXPIRED")
# elif days_remaining_for_expiry <= 6:
#     print("Certificate Status: CRITICAL")
# elif days_remaining_for_expiry <= 29:
#     print("Certificate Status: WARNING")
# else:
#     print("Certificate Status: HEALTHY")

# Task 5: Production SRE Capstone
# from datetime import datetime, timedelta
# from pathlib import Path

# current_time = datetime.now()
# report_path = Path(__file__).resolve().parent / "production_logs.txt"
# with open(f"{report_path}", "w") as log_file:
#     log_file.write("PRODUCTION SERVER TIME HEALTH REPORT\n====================================\n")
#     log_file.write(f"Report Generated: {current_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
#     log_file.write("SERVER DOWNTIME\n----------------\n")

#     outage_start = "2026-12-02 10:15:00"
#     outage_end = "2026-12-02 12:45:00"
#     start_time = datetime.strptime(outage_start, '%Y-%m-%d %H:%M:%S')
#     end_time = datetime.strptime(outage_end, '%Y-%m-%d %H:%M:%S')
#     if end_time < start_time:
#         log_file.write("Invalid outage timestamps\n")
#     else:
#         outage_duration = end_time - start_time
#         log_file.write(f"Outage Duration: {outage_duration.total_seconds() // 3600:.0f} hours {(outage_duration.total_seconds() % 3600) // 60:.0f} minutes\n")
#         log_file.write("\nLOG MONITORING\n")
#         log_file.write("--------------\n")

#     log_file_path = Path(__file__).resolve().parent / "logs"
#     if log_file_path.is_dir():
#         if not any(log_file_path.glob("*.log")):
#             log_file.write("No log files found in the directory.\n")
#         else:
#             for file in log_file_path.glob("*.log"):
#                 file_modified_time = datetime.fromtimestamp(file.stat().st_mtime)
#                 file_age = current_time - file_modified_time
#                 if file_age > timedelta(hours=24):
#                     log_file.write(f"{file.name}: STALE\n")
#                 else:
#                     log_file.write(f"{file.name}: ACTIVE\n")
#     else:
#         log_file.write("Log directory does not exist.\n")

#     log_file.write("\nSSL CERTIFICATE MONITORING\n")
#     log_file.write("--------------------------\n")
#     cert_expiry = "2026-12-20"
#     cert_expiry_date = datetime.strptime(cert_expiry, "%Y-%m-%d").date()
#     days_remaining = (cert_expiry_date - current_time.date()).days
#     log_file.write(f"Certificate Expiry Date: {cert_expiry_date.strftime('%Y-%m-%d')}\n")
#     log_file.write(f"Days Remaining for Expiry: {days_remaining}\n")
#     if cert_expiry_date < current_time.date():
#         log_file.write("Certificate Status: EXPIRED\n")
#     else:
#         if days_remaining <= 6:
#             log_file.write("Certificate Status: CRITICAL\n")
#         elif days_remaining <= 29:
#             log_file.write("Certificate Status: WARNING\n")
#         else:
#             log_file.write("Certificate Status: HEALTHY\n")



# Task 6: Production Log Retention

# You have three log files. Write a Python script that:
# 1. Finds all .log files in a directory.
# 2. Identifies files older than 7 days using st_mtime.
# 3. Prints the filename and its age in days.
# 4. Classifies each file as STALE or ACTIVE.
# 5. Does not delete anything yet.
# Hint: Use Path.glob(), file.stat().st_mtime, datetime.fromtimestamp(), and timedelta.

from datetime import datetime, timedelta 
from pathlib import Path
import os

scrit_dir = Path(__file__).resolve().parent

log_dir = scrit_dir / "logs"

for file in log_dir.glob("*.log"):
    file_modified_time = datetime.fromtimestamp(file.stat().st_mtime)
    file_age = datetime.now() - file_modified_time

    if file_age > timedelta(days=7):
        status = "STALE"
    else:
        status = "ACTIVE"

    print(f"{file.name}: {file_age.days} days old - {status}")