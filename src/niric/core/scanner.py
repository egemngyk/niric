from pathlib import Path
from niric.core import Config


class Scanner:

    def __init__(self, config: Config | Path):
        if isinstance(config, Path):
            self.config = Config(config)
        else:
            self.config = config

    def scan_modules(self) -> list[Path]:
        return self._scan(self.config.modules_path, self.config.SUPPORTED_KDL_EXTENSIONS)

    def scan_binds(self) -> list[Path]:
        return self._scan(self.config.binds_path, self.config.SUPPORTED_KDL_EXTENSIONS)

    def scan_themes(self) -> list[Path]:
        return self._scan(self.config.themes_path, self.config.SUPPORTED_KDL_EXTENSIONS)

    def scan_scripts(self) -> list[Path]:
        return self._scan_scripts(self.config.scripts_path, self.config.SUPPORTED_SCRIPT_EXTENSIONS)

    def scan_all(self) -> dict[str, list[Path]]:
        return {
            "modules": self.scan_modules(),
            "binds": self.scan_binds(),
            "themes": self.scan_themes(),
            "scripts": self.scan_scripts(),
        }

    def _scan(self, directory: Path, extensions: tuple[str, ...]) -> list[Path]:
        files: list[Path] = []
        for extension in extensions:
            for file in directory.rglob(f"*{extension}"):
                if self._ignored(file):
                    continue

                files.append(file)

        return sorted(files)

    def _scan_scripts(self, directory: Path, extensions: tuple[str, ...]) -> list[Path]:
        files: list[Path] = []
        for extension in extensions:
            if extension == "all":
                for file in directory.rglob("*"):
                    if not file.is_file():
                        continue

                    if self._ignored(file):
                        continue

                    files.append(file)
            else:
                for file in directory.rglob(f"*{extension}"):
                    if not file.is_file():
                        continue

                    if self._ignored(file):
                        continue

                    files.append(file)

        return sorted(files)

    def _ignored(self, file: Path) -> bool:
        name = file.name

        if name.startswith("."):
            return True

        if name.startswith("#"):
            return True

        if name.endswith("~"):
            return True

        if name.endswith(".tmp"):
            return True

        if name.endswith(".swp"):
            return True

        if name.endswith(".bak"):
            return True

        return False