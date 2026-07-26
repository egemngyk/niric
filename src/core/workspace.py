from pathlib import Path

from .config import Config


class WorkspaceManager:
    """
    Niric workspace management class.
    """

    def __init__(self, config: Config):
        self.config = config


    def initialize(self):
        """
        Creates required Niric directories.
        """

        directories = [
            self.config.output_path,
            self.config.cache_path,
        ]

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)


        # Empty files
        files = [
            self.config.active_file,
            self.config.history_file,
            self.config.build_cache_file,
            self.config.build_log_path,
        ]

        for file in files:
            file.touch(exist_ok=True)


    def is_ready(self) -> bool:
        return (
            self.config.output_path.exists()
            and self.config.cache_path.exists()
        )