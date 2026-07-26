from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Build:
    """
    Metadata model for a completed or in-progress build.
    """
    commit_hash: str                  # Git commit hash
    message: str                      # Git commit or build message
    timestamp: datetime               # Build time
    module_count: int = 0             # Number of modules in the build
    status: str = "SUCCESS"           # "SUCCESS" or "FAILED"
    duration: float = 0.0             # Build duration in seconds (milliseconds precision)

    @property
    def short_hash(self) -> str:
        """Git commit hash first 7 characters"""
        return self.commit_hash[:7] if self.commit_hash else "unknown"
