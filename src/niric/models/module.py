from dataclasses import dataclass, field
from pathlib import Path

@dataclass(slots=True)
class SourceModule:
    """
    In-memory representation of a Niric module.
    """

    name: str
    path: Path
    content: str

    description: str = ""
    version: str = ""
    author: str = ""
    
    enabled: str = True

    tags: list[str] = field(default_factory=list)

@dataclass(slots=True)
class Module(SourceModule):
    requires: list[str] = field(default_factory=list)

@dataclass(slots=True)
class Theme(SourceModule):
    pass

@dataclass(slots=True)
class Script(SourceModule):
    shell: str = ""
    