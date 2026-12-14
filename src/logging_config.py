import logging
from pathlib import Path


# Get the project's root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Create a logs directory
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Define the log file
LOG_FILE = LOG_DIR / "cryptids_api.log"


def setup_logging():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
        ],
    )
