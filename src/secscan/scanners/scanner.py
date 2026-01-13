
import logging
from pathlib import Path
from secscan.scanners.state import full_scan_status
from secscan.scanners.tool_control import ToolControl
from secscan.scanners.runners.command import CommandRunner

logger = logging.getLogger('secscan')

class Scanner:

    
    def __init__(self, level:str, log_root: Path):
        self.level = level
        self.log_root = log_root
        self.tool_control = ToolControl(self.level)
        self.runner = CommandRunner()

    def run_scan(self) -> int:
        try:

            if self.level == 'quick':
                due = full_scan_status(self.log_root)
                self.level = 'full' if due else 'quick'
            
            logger.debug(f"Running scan level: {self.level}")
            
            tools = self.tool_control.get_tools()

            any_failed = False

            for tool in tools:
                logger.debug(f"Running tool: {tool.name}")
                result = tool.run_tool(self.runner)

                if result.returncode != 0:
                    any_failed = True
                    logger.debug(f"❌ Tool failed: {tool.name} (returncode={result.returncode}, stderr={result.stderr}, stdout={result.stdout})")

            return 1 if any_failed else 0
        
        except Exception:
            logger.exception("❌ Scanner Crashed!")
            return 2

