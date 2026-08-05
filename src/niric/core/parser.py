from pathlib import Path
from collections import defaultdict

from niric.core import Config
from niric.models import Module, Theme, Script


class Parser:
    """
    High-level parser manager.
    """

    def __init__(self, config: Config):
        self.module_parser = ModuleParser(config)
        self.theme_parser = ThemeParser(config)
        self.script_parser = ScriptParser(config)

    def parse_modules(self, files: list[Path]) -> list[Module]:
        return self._parse(files, self.module_parser)

    def parse_themes(self, files: list[Path]) -> list[Theme]:
        return self._parse(files, self.theme_parser)

    def parse_scripts(self, files: list[Path]) -> list[Script]:
        return self._parse(files, self.script_parser)

    def _parse(self, files: list[Path], parser) -> list[Module | Theme | Script]:
        return [parser.parse(file) for file in files]


class BaseParser:
    """
    Base parser for all Niric source files.
    """

    COMMENT_PREFIX = "//"

    def __init__(self, config: Config):
        self.config = config

    def parse(self, file: Path):
        raise NotImplementedError

    def _read_file(self, file: Path) -> tuple[dict[str, list[str]], str]:
        metadata = defaultdict(list)
        

        with file.open("r", encoding="utf-8") as f:
            for line in f:

                line = line.strip()

                if not line.startswith(f"{self.COMMENT_PREFIX} @"):
                    continue

                try:
                    key, value = line[len(self.COMMENT_PREFIX)+2:].split(":", 1)
                except ValueError:
                    continue

                metadata[key.strip()].append(value.strip())

        content: list[str] = []

        with file.open("r", encoding="utf-8") as f:
            for line in f:
                if line.startswith(f"{self.COMMENT_PREFIX} @"):
                    continue    

                content.append(line)
        content = "".join(content).strip()

        return dict(metadata), content

    def _first(
        self,
        metadata: dict[str, list[str]],
        key: str,
        default: str = "",
    ) -> str:
        return metadata.get(key, [default])[0]

    def _list(
        self,
        metadata: dict[str, list[str]],
        key: str,
    ) -> list[str]:
        return metadata.get(key, [])


class ModuleParser(BaseParser):
    """
    Parses module files.
    """

    def parse(self, file: Path) -> Module:
        metadata, content = self._read_file(file)

        return Module(
            name=self._first(metadata, "name", file.stem),
            path=file,
            content=content,

            description=self._first(metadata, "description"),
            version=self._first(metadata, "version"),
            author=self._first(metadata, "author"),

            enabled=self._first(metadata, "enabled", "true"),

            tags=self._list(metadata, "tag"),

            requires=self._list(metadata, "require"),
        )

class ThemeParser(BaseParser):
    """
    Parses theme files.
    """

    def parse(self, file: Path) -> Theme:
        metadata, content = self._read_file(file)

        return Theme(
            name=self._first(metadata, "name", file.stem),
            path=file,
            content=content,

            description=self._first(metadata, "description"),
            version=self._first(metadata, "version"),
            author=self._first(metadata, "author"),

            enabled=self._first(metadata, "enabled", "true"),

            tags=self._list(metadata, "tag"),
        )


class ScriptParser(BaseParser):
    """
    Parses script files.
    """

    def parse(self, file: Path) -> Script:
        metadata, content = self._read_file(file)

        return Script(
            name=self._first(metadata, "name", file.stem),
            path=file,
            content=content,

            description=self._first(metadata, "description"),
            version=self._first(metadata, "version"),
            author=self._first(metadata, "author"),

            enabled=self._first(metadata, "enabled", "true"),

            tags=self._list(metadata, "tag"),

            shell=self._first(metadata, "shell", "bash"),
        )