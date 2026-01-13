
from __future__ import annotations
from typing import Sequence
import logging

from secscan.scanners.tools.tool import Tool, ToolResult

logger = logging.getLogger('secscan')

class PortsTool(Tool):


    def __init__(self, level: str):
        super().__init__(level)

    @property
    def name(self) -> str:
        return "ports"

    def run_tool(self, runner) -> ToolResult:
        # Check the ports listening on the system
       
        # Set the command for the level
        match self.level:
            case 'quick' | 'interactive':
                cmd: Sequence[str] = ["ss", "-tuln"]
            case 'full':
                cmd: Sequence[str] = ["ss", "-tulpn"]

        logger.debug(f"Running the command: {cmd}")
        r = runner.run_cmd(list(cmd), timeout=30)
        return ToolResult(
            tool=self.name,
            level=self.level,
            command=list(cmd),
            returncode=r.returncode,
            stdout=r.stdout,
            stderr=r.stderr,
            duration_s=r.duration_s,
        )

