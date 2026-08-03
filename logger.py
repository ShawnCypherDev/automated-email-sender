# ==========================================================================================
# SHAWNCYPHERDEV • Automated Email Sender
# Version: v2.1.0
# ==========================================================================================

import logging
from os import makedirs
from os.path import join

LOGS_PATH = "logs"
makedirs(LOGS_PATH, exist_ok=True)
LOG_DB = join(LOGS_PATH, "email_sender.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler(LOG_DB),
        logging.StreamHandler() # Sends logs to the console (terminal).
    ]
)
logger = logging.getLogger(__name__)