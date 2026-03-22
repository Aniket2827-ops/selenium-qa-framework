# utils/logger.py
# ─────────────────────────────────────────────────────────────
# WHY LOGGING?
# print() disappears when tests run in CI. A proper logger writes
# timestamped entries to a file AND the console. When a test fails
# at 2 AM in a Jenkins build, the log tells you EXACTLY what happened.
# ─────────────────────────────────────────────────────────────

import logging
import os
from datetime import datetime


def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger for the given module name.
    Logs go to both the console and a timestamped file in /reports.
    """
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger  # Avoid adding duplicate handlers on re-import

    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler — writes to reports/test_run_<timestamp>.log
    os.makedirs("reports", exist_ok=True)
    log_filename = f"reports/test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    file_handler = logging.FileHandler(log_filename)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
