
from datetime import datetime, timedelta
from pathlib import Path
import logging

logger = logging.getLogger('secscan')
INTERVAL = 30

def full_scan_status(log_root: Path) -> bool:
    now = datetime.now()
    interval = timedelta(days=INTERVAL)

    try:
        candidates = list(log_root.glob("full_*.log"))
        if not candidates:
            logger.info("No previous full scan logs found; full scan is due.")
            return True  # <-- must return here

        latest = max(candidates, key=lambda p: p.stat().st_mtime)
        last_time = datetime.fromtimestamp(latest.stat().st_mtime)
        age = now - last_time
        due = age >= interval  # <-- use timedelta, not int

        logger.debug(f"Latest full scan log: {latest} (age={age}, due={due})")
        return due

    except Exception:
        logger.exception(
            f"Failed to evaluate full scan schedule in {log_root}; defaulting to due=True"
        )
        return True
