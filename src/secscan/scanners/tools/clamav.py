
from __future__ import annotations
from typing import Sequence
from pathlib import Path
import os
import pwd
import logging

from secscan.scanners.tools.tool import Tool, ToolResult

logger = logging.getLogger('secscan')

class ClamAVTool(Tool):


    def __init__(self, level: str):
        super().__init__(level)

    @property
    def name(self) -> str:
        return "clamav"

    def run_tool(self, runner) -> ToolResult:
        # Run the virus scanner
       
        # Set the command for the level

        sudo_user = os.environ.get("SUDO_USER")
        sudo_user_path = Path(pwd.getpwnam(sudo_user).pw_dir)
        downloads = str(sudo_user_path / "Downloads")

        timeout_seconds: int

        match self.level:
            case 'quick':
                cmd: Sequence[str] = ["clamscan", "-r", "--infected", "--no-summary", "/tmp", "/var/tmp", "/dev/shm", downloads]
                timeout_seconds = 160
            case 'interactive':
                cmd: Sequence[str] = ["clamscan", "-r", "--infected", "--no-summary", "/tmp", "/var/tmp", "/dev/shm", downloads]
                timeout_seconds = 1000
            case 'full':
                cmd: Sequence[str] = ["clamscan", "-r", "--infected", "--no-summary", '--exclude-dir="^/sys', '--exclude-dir="^/proc', '--exclude-dir="^/dev', '--exclude-dir="^/run']
                timeout_seconds = 3600

        logger.debug(f"Running the command: {cmd}")
        r = runner.run_cmd(list(cmd), timeout=timeout_seconds)
        return ToolResult(
            tool=self.name,
            level=self.level,
            command=list(cmd),
            returncode=r.returncode,
            stdout=r.stdout,
            stderr=r.stderr,
            duration_s=r.duration_s,
        )

