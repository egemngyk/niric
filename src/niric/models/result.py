from dataclasses import dataclass, field
from typing import Any, List, Optional

@dataclass
class Result:
    """
    Standart communication model for all niric components.
    """
    success: bool
    message: str
    payload: Optional[Any] = None
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    @classmethod
    def ok(cls, message: str, payload: Any = None) -> "Result":
        """Creates a successful result object"""
        return cls(success=True, message=message, payload=payload)

    @classmethod
    def fail(cls, message: str, errors: Optional[List[str]] = None) -> "Result":
        """Creates a failed result object"""
        return cls(success=False, message=message, errors=errors or [])
    