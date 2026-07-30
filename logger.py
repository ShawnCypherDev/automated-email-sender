"""
This file here imports the logger, which will make my code cleaner and scalable,
if or when I decide to expand this project
"""
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("email_sender.log"),
        logging.StreamHandler(),
    ]
)

logger = logging.getLogger("AutomatedEmailSender")