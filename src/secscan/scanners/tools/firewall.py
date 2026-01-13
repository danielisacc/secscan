
from __future__ import annotations

from typing import Sequence

from secscan.scanners.tools.tool import Tool, ToolResult


class FirewallTool(Tool):


    def __init__(self, level:str):
        super().__init__(level)

    @property
    def name(self) -> str:
        return "firewall"

    def run_tool(self, runner) -> ToolResult:
        # Prefer UFW if present (Ubuntu/Debian)
        cmd: Sequence[str] = ["ufw", "status", "verbose"]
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

