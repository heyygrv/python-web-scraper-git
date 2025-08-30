import time
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


def ensure_dir(path):
    import os
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def save_csv(items: List[Dict], path: str):
    import csv
    ensure_dir(path)
    keys = []
    if items:
        keys = list(items[0].keys())
    else:
        keys = ["text", "href"]

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for row in items:
            writer.writerow(row)


def polite_sleep(seconds: float):
    try:
        time.sleep(float(seconds))
    except Exception:
        logger.exception("polite sleep failed")
