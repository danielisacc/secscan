
from __future__ import annotations
from typing import Sequence
from pathlib import Path
import os
import pwd
import logging

from secscan.scanners.tools.tool import Tool, ToolResult

logger = logging.getLogger('secscan')

class ChkrootkitTool(Tool):


    def __init__(self, level: str):
        super().__init__(level)

    @property
    def name(self) -> str:
        return "chkrootkit"

    def run_tool(self, runner) -> ToolResult:
        # Run the root kit scanner   
        timeout_seconds: int = 3600
        cmd: Sequence[str] = ["chkrootkit"]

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

