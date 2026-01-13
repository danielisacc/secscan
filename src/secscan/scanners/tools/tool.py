
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Sequence, Literal



@dataclass(frozen=True)
class ToolResult:
    tool: str
    level: ScanLevel
    command: Sequence[str]
    returncode: int
    stdout: str
    stderr: str
    duration_s: float


class Tool(ABC):
    """
    Base interface for all scan tools.
    Tools are executed by the Scanner (orchestrator).
    """

    def __init__(self, level: str):
        self.level = level

    @property
    @abstractmethod
    def name(self) -> str:
        """Short stable tool name used in reporting/logging."""
        raise NotImplementedError

    @abstractmethod
    def run_tool(self, runner) -> ToolResult:
        """
        Execute the tool using the provided command runner.
        Must return a ToolResult (never print directly).
        """
        raise NotImplementedError
