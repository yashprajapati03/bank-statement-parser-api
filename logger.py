"""
Configure the application logger.
"""

import logging
import os

LOG_FOLDER = "logs"


os.makedirs(LOG_FOLDER, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename=os.path.join(LOG_FOLDER, "app.log"),
    filemode="a",
)

logger = logging.getLogger(__name__)
