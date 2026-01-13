
# runners/command.py
import subprocess
import time
import logging
from dataclasses import dataclass
from typing import Sequence

logger = logging.getLogger('secscan')

@dataclass
class CommandResult:
    command: Sequence[str]
    returncode: int
    stdout: str
    stderr: str
    duration_s: float


class CommandRunner:
    def run_cmd(self, command: Sequence[str], timeout: int | None = None) -> CommandResult:
        logger.debug(f"Running command: {' '.join(command)}\ttimeout_set_to={timeout}")
        start = time.monotonic()

        try:
            proc = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False
            )

            duration = time.monotonic() - start

            logger.debug(
                f"Command finished: {' '.join(command)} "
                f"(rc={proc.returncode}, {duration:.2f}s)"
            )

            if proc.returncode != 0:
                logger.warning(
                    f"Command returned non-zero exit code {proc.returncode}: "
                    f"{' '.join(command)}"
                )

            rc = proc.returncode
            out = proc.stdout
            err = proc.stderr
        
            return CommandResult(
                command=list(command),
                returncode=rc,
                stdout=out,
                stderr=err,
                duration_s=duration,
            )
        
        except subprocess.TimeoutExpired as e:
            duration = time.monotonic() - start
            logger.error(
                f"Command timed out after {timeout}s: {' '.join(command)}"
            )

            return CommandResult(
                command=list(command),
                returncode=124,
                stdout=e.stdout or "",
                stderr=f"Timeout after {timeout}s",
                duration_s=duration,
            )

        except FileNotFoundError:
            duration = time.monotonic() - start
            logger.error(
                f"Command not found: {command[0]}"
            )

            return CommandResult(
                command=list(command),
                returncode=127,
                stdout="",
                stderr=f"Command not found: {command[0]}",
                duration_s=duration,
            )

        except Exception:
            duration = time.monotonic() - start
            logger.exception(
                f"Unexpected error while running: {' '.join(command)}"
            )

            return CommandResult(
                command=list(command),
                returncode=1,
                stdout="",
                stderr="Unexpected error (see diagnostics log)",
                duration_s=duration,
            )
