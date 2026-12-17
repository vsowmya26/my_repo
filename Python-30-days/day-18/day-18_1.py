import logging
from logging.handlers import RotatingFileHandler

servers = [
    {"name": "web-01", "cpu": 45, "disk": 60},
    {"name": "web-02", "cpu": 85, "disk": 90},
    {"name": "db-01", "cpu": 95, "disk": 96},
    {"name": "app-01", "cpu": 30, "disk": 40}
]


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - "
    "%(filename)s:%(lineno)d - %(message)s"
)

parent_logger = logging.getLogger("production_monitor")
child_logger = logging.getLogger("production_monitor.cpu")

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
        logger.critical("High CPU usage on %s: %s%%", server["name"], server["cpu"])
        alert_generated = True
    elif server["cpu"] > 80:
            logger.warning("CPU usage warning on %s: %s%%", server["name"], server["cpu"])
            alert_generated = True
    if server["disk"] > 85:
        logger.error("Disk space critical on %s: %s%%", server["name"], server["disk"])
        alert_generated = True
    if not alert_generated:
        logger.info(" %s  CPU: %s%%, Disk: %s%%", server["name"], server["cpu"], server["disk"])
