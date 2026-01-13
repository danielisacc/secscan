
import logging

from secscan.scanners.tools.tool import Tool
from secscan.scanners.tools.ports import PortsTool
from secscan.scanners.tools.firewall import FirewallTool
from secscan.scanners.tools.clamav import ClamAVTool
from secscan.scanners.tools.rkhunter import RKHunterTool
from secscan.scanners.tools.chkrootkit import ChkrootkitTool

logger = logging.getLogger('secscan')

class ToolControl:
    

    def __init__(self, level):
        self.level = level
        self.tools_dict = {
            'quick': [
                PortsTool(level),
                FirewallTool(level),
                ClamAVTool(level),
            ],
            'interactive': [
                PortsTool(level),
                FirewallTool(level),
                ClamAVTool(level),
                ChkrootkitTool(level),
            ],
            'full': [
                PortsTool(level),
                FirewallTool(level),
                ClamAVTool(level),
                ChkrootkitTool(level),
                RKHunterTool(level),
            ]
        }

    def get_tools(self) -> dict[Tool]:
        logger.debug(f"✅ Tools sent over by ToolControl!")
        return self.tools_dict[self.level]
