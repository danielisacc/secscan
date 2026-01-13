import logging as lg
from pathlib import Path
import sys  # optional, only if you want stdout


class LoggingSetup:
    def __init__(self, interactive: bool, debug: bool = False, app_log_path: Path | None = None):
        self.interactive = interactive
        self.debug = debug
        self.app_log_path = app_log_path

    def configure_logger(self) -> lg.Logger:
        logger = lg.getLogger("secscan")
        logger.setLevel(lg.DEBUG)
        logger.propagate = False
        logger.handlers.clear()

        # Console handler (defaults to stderr; use sys.stdout if you prefer)
        console = lg.StreamHandler(sys.stdout)  # or lg.StreamHandler(sys.stdout)

        if self.debug:
            console.setLevel(lg.DEBUG)
        else:
            console.setLevel(lg.INFO if self.interactive else lg.WARNING)

        console.setFormatter(lg.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        ))
        logger.addHandler(console)

        # Optional file handler (full diagnostics)
        if self.app_log_path is not None:
            file_handler = lg.FileHandler(self.app_log_path, encoding="utf-8")
            file_handler.setLevel(lg.DEBUG)
            file_handler.setFormatter(lg.Formatter(
                fmt="%(asctime)s | %(levelname)s | %(name)s | %(filename)s:%(lineno)d | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            ))
            logger.addHandler(file_handler)

        return logger


if __name__ == '__main__':
    logger = LoggingSetup(interactive=False, debug=True).configure_logger()
    logger.info("✅ Logger Configured!")
