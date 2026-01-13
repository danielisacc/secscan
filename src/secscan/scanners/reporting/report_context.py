
from pathlib import Path
from datetime import datetime as dt
import tempfile as tf
import logging
import os

logger = logging.getLogger("secscan")

class ReportContext:


    def __init__(self, is_full:bool):
        logger.debug("✅ Initializing Report Context")
        self.is_full = is_full

        # Generate the log root
        self.log_root = self.generate_log_root()
        logger.debug(f"✅ Log Root Generated at {self.log_root}")

        # Decide what this run's filename will be
        self.final_log_path = self.generate_log_name()
        logger.debug(f"✅ Final Log Path Generated at {self.final_log_path}")

        # Create a tempfile
        self.temp_log_path = self.generate_temp_file()
        logger.debug(f"✅ Temporary File Path Generated at {self.temp_log_path}")
        logger.debug("✅ Report Context Established")

    def _get_log_root(self) -> Path:
        # os.geteuid doesn't exist on Windows; guard it
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            return Path("/var/log/secscan")
        else:
            return Path.home() / ".local" / "state" / "secscan" / "logs"


    def generate_log_root(self) -> Path:
        log_root = self._get_log_root()
        log_root.mkdir(parents=True, exist_ok=True)
        return log_root


    def generate_log_name(self) -> Path:
        timestamp = dt.now().strftime("%Y-%m-%d_%H-%M-%S")

        if self.is_full:
            filename = f"full_{timestamp}.log"
        else:
            filename = f"{timestamp}.log"

        log_path = self.log_root / filename
        return log_path


    def generate_temp_file(self) -> Path:
        temp_file = tf.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False,
            dir=self.log_root,
            prefix="tmp_",
            suffix=".log",
        )

        temp_log_path = Path(temp_file.name)
        temp_file.close()

        return temp_log_path



if __name__ == "__main__":
    report = ReportContext(is_full=True)
