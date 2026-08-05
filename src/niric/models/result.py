from dataclasses import dataclass, field


@dataclass(slots=True)
class Result:
    """
    Base result model shared by Niric components.
    """

    debugs: list[str] = field(default_factory=list)

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def success(self) -> bool:
        return not self.errors

    @property
    def has_errors(self) -> bool:
        return bool(self.errors)

    @property
    def has_warnings(self) -> bool:
        return bool(self.warnings)

    @property
    def has_debugs(self) -> bool:
        return bool(self.debugs)

    def merge(self, other: "Result") -> "Result":
        self.debugs.extend(other.debugs)
        self.errors.extend(other.errors)
        self.warnings.extend(other.warnings)

        return self


@dataclass(slots=True)
class ValidatorResult(Result):
    """Validation result returned by Validator."""