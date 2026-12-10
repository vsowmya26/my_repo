# Task 1 – Basic logging
# import logging

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# logging.debug("Checking server metrics")
# logging.info("Monitoring script started")
# logging.warning("Disk utilization reached 85%")
# logging.error("Database connection failed")
# logging.critical("Production application is down")


# Task 2 – Production server monitoring
# import logging
# from logging.handlers import RotatingFileHandler
# servers = [
#     {"name": "web-01", "cpu": 45, "disk": 60},
#     {"name": "web-02", "cpu": 85, "disk": 90},
#     {"name": "db-01", "cpu": 95, "disk": 96},
#     {"name": "app-01", "cpu": 30, "disk": 40}
# ]


# # Task 3 – Production logging to a file
# formatter = logging.Formatter(
#     "%(asctime)s - %(levelname)s - %(message)s"
# )



# logger = logging.getLogger("production_monitor")
# logger.setLevel(logging.INFO)




# if not logger.handlers:
#     console_handler = logging.StreamHandler()
#     file_handler = logging.FileHandler(
#     "c:/Users/navee/Documents/Github_sowmya/my_repo/Python-30-days/day-18/production_monitor.log",
#     mode="a"
# )
#     logger.addHandler(console_handler)
#     logger.addHandler(file_handler)

# console_handler.setFormatter(formatter)
# file_handler.setFormatter(formatter)


# # Task 4 – Exception logging
# try:
#     with open("c:/Users/navee/Documents/Github_sowmya/my_repo/Python-30-days/day-18/production_config.json", "r") as file:
#          config = file.read()
#          logger.info("Configuration file loaded successfully")
# except FileNotFoundError as e:
#      logger.exception("Configuration file not found")
     
# print("Production monitoring continues...")



# for server in servers:
#     alert_generated = False
#     if server["cpu"] > 90:
#         logger.critical(f"High CPU usage on {server['name']}: {server['cpu']}%")
#         alert_generated = True
#     elif server["cpu"] > 80:
#             logger.warning(f"CPU usage warning on {server['name']}: {server['cpu']}%")
#             alert_generated = True
#     if server["disk"] > 85:
#         logger.error(f"Disk space critical on {server['name']}: {server['disk']}%")
#         alert_generated = True
#     if not alert_generated:
#         logger.info(f" {server['name']}  CPU: {server['cpu']}%, Disk: {server['disk']}%")
        


# Task 5 – Rotating log files
import logging
from logging.handlers import RotatingFileHandler

servers = [
    {"name": "web-01", "cpu": 45, "disk": 60},
    {"name": "web-02", "cpu": 85, "disk": 90},
    {"name": "db-01", "cpu": 95, "disk": 96},
    {"name": "app-01", "cpu": 30, "disk": 40}
]


formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)



logger = logging.getLogger("production_monitor")
logger.setLevel(logging.INFO)




if not logger.handlers:
    console_handler = logging.StreamHandler()
    file_handler = RotatingFileHandler(
    filename="c:/Users/navee/Documents/Github_sowmya/my_repo/Python-30-days/day-18/production_monitor.log",
    maxBytes=1024,
    backupCount=3
    )
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)



try:
    with open("c:/Users/navee/Documents/Github_sowmya/my_repo/Python-30-days/day-18/production_config.json", "r") as file:
         config = file.read()
         logger.info("Configuration file loaded successfully")
except FileNotFoundError as e:
     logger.exception("Configuration file not found")
     
print("Production monitoring continues...")



for server in servers:
    alert_generated = False
    if server["cpu"] > 90:
        logger.critical(f"High CPU usage on {server['name']}: {server['cpu']}%")
        alert_generated = True
    elif server["cpu"] > 80:
            logger.warning(f"CPU usage warning on {server['name']}: {server['cpu']}%")
            alert_generated = True
    if server["disk"] > 85:
        logger.error(f"Disk space critical on {server['name']}: {server['disk']}%")
        alert_generated = True
    if not alert_generated:
        logger.info(f" {server['name']}  CPU: {server['cpu']}%, Disk: {server['disk']}%")


# Temporary test to generate enough logs
for i in range(100):
    logger.info(
        f"Test log entry {i}: Production monitoring is running successfully"
    )