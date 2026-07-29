import os
import json
from pathlib import Path

from .config import Config


class WorkspaceManager:
    """
    Niric workspace management and initialization class.
    """

    def __init__(self, config: Config):
        self.config = config

    def initialize(self) -> bool:
        """
        Creates required Niric directories and default .niric config file.
        """
        # 1. Create user directories
        user_directories = [
            self.config.modules_path,
            self.config.binds_path,
            self.config.themes_path,
            self.config.scripts_path,
        ]
        for directory in user_directories:
            directory.mkdir(parents=True, exist_ok=True)

        # 2. Create system output and cache directories
        system_directories = [
            self.config.output_path,
            self.config.cache_path,
        ]
        for directory in system_directories:
            directory.mkdir(parents=True, exist_ok=True)

        # 3. Create default .niric config file from Config.to_dict()
        if not self.config.niric_config_file.exists():
            default_settings = self.config.to_dict()
            with open(self.config.niric_config_file, "w", encoding="utf-8") as f:
                json.dump(default_settings, f, indent=4)

        return True


    def is_initialized(self) -> bool:
        """
        Checks if workspace is initialized with a .niric file.
        """
        return self.config.niric_config_file.exists() and self.config.niric_config_file.is_file()


class WorkspaceTarget:
    """
    Manage the active Niric workspace.
    """

    _CACHE_FILE = (
        Path(Path.home() / ".local" / "niric" / "target.tmp")
    )

    @staticmethod
    def is_valid(path: str | Path) -> bool:
        """
        Check whether the given path is a valid Niric workspace.
        """
        path = Path(path)

        return path.exists() and Config(path).is_valid_workspace()

    @staticmethod
    def set(path: str | Path) -> bool:
        """
        Save the active workspace.

        Returns:
            True if the workspace was saved successfully,
            otherwise False.
        """
        path = Path(path)

        if not WorkspaceTarget.is_valid(path):
            return False

        WorkspaceTarget._CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        WorkspaceTarget._CACHE_FILE.write_text(str(path))

        return True

    @staticmethod
    def get() -> Path | None:
        """
        Get the active workspace.
        """
        if not WorkspaceTarget._CACHE_FILE.exists():
            return None

        path = WorkspaceTarget._CACHE_FILE.read_text().strip()

        if not path:
            return None

        return Path(path)