from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Any


@dataclass
class BuildContext:
    """
    Build process main state model.
    """
    # Input Data
    workspace_root: Path
    commit_message: Optional[str] = None
    
    # Process Data (Scanner & Resolver)
    modules: List[Any] = field(default_factory=list)      # Scanned modules
    binds: List[Any] = field(default_factory=list)        # Scanned binds
    active_theme: Optional[Any] = None                    # Active theme
    
    # Output Data (Builder)
    generated_config: str = ""                            # Compiled KDL text
    
    # Process Log / Status
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        """Quick check if there are any errors"""
        return len(self.errors) == 0
