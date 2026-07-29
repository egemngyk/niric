from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass
class Module:
    """
    In-memory representation of a module file.
    """
    name: str                                   # Module name (e.g. "layout")
    path: Path                                  # File path (e.g. "modules/layout.kdl")
    content: str = ""                           # KDL text inside the file
    requires: List[str] = field(default_factory=list) # Required modules (@require)
    optional_requires: List[str] = field(default_factory=list) # Optional modules (@optional)
    enabled: bool = True                        # Module enabled state (@enabled)
    
    @property
    def is_empty(self) -> bool:
        """Checks if the module content is empty"""
        return not self.content.strip()
