import re
from dataclasses import dataclass, field

from niric.core import Config
from niric.models import Module, Theme, Script, ValidatorResult

# Semantic Versioning Regex
SEMVER_PATTERN = re.compile(
    r"^(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?"
    r"(?:\+[0-9A-Za-z.-]+)?$"
)

class Validator:
    """
    Validates parsed Niric source files.
    """

    def __init__(self):
        self.module_validator = ModuleValidator()
        self.theme_validator = ThemeValidator()
        self.script_validator = ScriptValidator()

    def validate(self, modules: list[Module], themes: list[Theme], scripts: list[Script]) -> ValidatorResult:
        context = ValidationContext()

        result = ValidatorResult()

        result.merge(self._validate_modules(modules, context))
        result.merge(self._validate_themes(themes, context))
        result.merge(self._validate_scripts(scripts, context))

        return result

    def _validate_modules(self, modules: list[Module], context: ValidationContext) -> ValidatorResult:
        result = ValidatorResult()
        for module in modules:
            result.merge(self._validate(module, context))

        return result

    def _validate_themes(self, themes: list[Theme], context: ValidationContext) -> ValidatorResult:
        result = ValidatorResult()
        for theme in themes:
            result.merge(self._validate(theme, context))

        return result

    def _validate_scripts(self, scripts: list[Script], context: ValidationContext) -> ValidatorResult:
        result = ValidatorResult()
        for script in scripts:
            result.merge(self._validate(script, context))

        return result

    def _validate(self, item: Module | Theme | Script, context: ValidationContext) -> ValidatorResult:
        match item:
            case Module():
                return self.module_validator.validate(item, context)
            case Theme():
                return self.theme_validator.validate(item, context)
            case Script():
                return self.script_validator.validate(item, context)
            case _:
                raise TypeError(f"Unsupported item type: {type(item).__name__}")

@dataclass(slots=True)
class ValidationContext:
    """
    Validation context passed between validators.
    """
    names: set[str] = field(default_factory=set)
    enabled_theme_count: int = 0

class BaseValidator:
    """
    Base validator for all Niric items.
    """

    def validate(self, item: Module | Theme | Script, context: ValidationContext) -> ValidatorResult:
        result = ValidatorResult()

        self._check_existence(item, result)
        self._check_type(item, result)

        if result.errors:
            return result

        if item.enabled.lower() == "false":
            result.debugs.append([item.path, "disabled, skipping validation."])
            return result

        self._check_uniqueness(item, result, context)
        self._check_duplicate(item, result, context)

        self._validate(item, result, context)

        return result

    def _validate(self, item: Module | Theme | Script, result: ValidatorResult, context: ValidationContext) -> None:
        raise NotImplementedError

    def _check_existence(self, item: Module | Theme | Script, result: ValidatorResult) -> None:
        if not item.enabled.strip():
            result.errors.append([item.path, "metadata 'enabled' cannot be empty."])

        if not item.name.strip():
            result.errors.append([item.path, "metadata 'name' cannot be empty."])

        if not item.content.strip():
            result.warnings.append([item.path, "empty content, file will be skipped in build."])

    def _check_uniqueness(self, item: Module | Theme | Script, result: ValidatorResult, context: ValidationContext) -> None:
        if item.name in context.names:
            result.errors.append([item.path, "metadata name '{item.name}' is already in use."])
            return

        context.names.add(item.name)

    def _check_type(self, item: Module | Theme | Script, result: ValidatorResult) -> None:
        if item.enabled.lower() not in {"true", "false"}:
            result.errors.append([item.path, "metadata 'enabled' must be 'true' or 'false'."])

        if not SEMVER_PATTERN.fullmatch(item.version):
            result.errors.append([item.path, f"invalid semantic version '{item.version}'."])

    def _check_duplicate(self, item: Module | Theme | Script, result: ValidatorResult, context: ValidationContext) -> None:
        seen = set()

        for tag in item.tags:
            if tag in seen:
                result.warnings.append([item.path, f"tag '{tag}' is duplicated."])
            else:
                seen.add(tag)
        
class ModuleValidator(BaseValidator):
    def _validate(self, item: Module, result: ValidatorResult, context: ValidationContext) -> None:
        # Duplicate requires
        seen = set()

        for req in item.requires:
            if req in seen:
                result.warnings.append([item.path, f"dependency '{req}' is duplicated."])
            else:
                seen.add(req)

class ThemeValidator(BaseValidator):
    def _validate(self, item: Theme, result: ValidatorResult, context: ValidationContext) -> None:
        # Theme only enabled one at a time
        if item.enabled.lower() != "true":
            return

        context.enabled_theme_count += 1

        if context.enabled_theme_count > 1:
            result.errors.append([item.path, "only one theme can be enabled at a time."])
            
class ScriptValidator(BaseValidator):
    def _validate(self, item: Script, result: ValidatorResult, context: ValidationContext) -> None:
        # Check Existence
        if item.shell not in Config.SUPPORTED_SHELLS:
            result.errors.append([item.path, f"unsupported shell '{item.shell}'. "
                f"Supported shells: {', '.join(Config.SUPPORTED_SHELLS)}."])