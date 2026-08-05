import os
from pathlib import Path

# pyrefly: ignore [missing-import]
from niric import __version__


class Config:
    """
    Central configuration and path manager for Niric.
    """

    VERSION: str = __version__

    # System Paths
    NIRI_CONFIG_DIR: Path = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "niri"

    NIRI_TARGET_FILE: Path = NIRI_CONFIG_DIR / "config.kdl"

    DEFAULT_WORKSPACE_NAME = Path.cwd() / "niric"

    # Directory and File Names
    DIR_MODULES: str = "modules"
    DIR_BINDS: str = "binds"
    DIR_THEMES: str = "themes"
    DIR_SCRIPTS: str = "scripts"
    DIR_OUTPUT: str = "output"
    DIR_CACHE: str = "cache"

    NIRIC_CONFIG_FILE_NAME: str = ".niric"
    ACTIVE_LINK_NAME: str = "active.kdl"
    HISTORY_FILE: str = "history.json"
    BUILD_CACHE_FILE: str = "build.kdl"
    BUILD_LOG_FILE: str = "build.log"

    # Git & Build Constants
    DEFAULT_COMMIT_MSG_PREFIX: str = "build: auto-generated configuration"
    SUPPORTED_FILE_EXTENSIONS: tuple = (".kdl",)
    SUPPORTED_KDL_EXTENSIONS: tuple = SUPPORTED_FILE_EXTENSIONS
    SUPPORTED_SCRIPT_EXTENSIONS: tuple = (".sh", ".py")
    SUPPORTED_SHELLS: list = ["bash", "sh", "zsh", "fish", "py"]

    def __init__(self, workspace_path: Path | str):
        """
        Calculates dynamic sub-paths based on the provided workspace path.
        """
        self.workspace_root = Path(workspace_path).resolve()

    @property
    def niric_config_file(self) -> Path:
        return self.workspace_root / self.NIRIC_CONFIG_FILE_NAME

    @property
    def modules_path(self) -> Path:
        return self.workspace_root / self.DIR_MODULES

    @property
    def binds_path(self) -> Path:
        return self.workspace_root / self.DIR_BINDS

    @property
    def themes_path(self) -> Path:
        return self.workspace_root / self.DIR_THEMES

    @property
    def scripts_path(self) -> Path:
        return self.workspace_root / self.DIR_SCRIPTS

    @property
    def output_path(self) -> Path:
        return self.workspace_root / self.DIR_OUTPUT

    @property
    def active_file(self) -> Path:
        return self.output_path / self.ACTIVE_LINK_NAME

    @property
    def history_file(self) -> Path:
        return self.output_path / self.HISTORY_FILE

    @property
    def cache_path(self) -> Path:
        return self.workspace_root / self.DIR_CACHE

    @property
    def build_cache_file(self) -> Path:
        return self.cache_path / self.BUILD_CACHE_FILE

    @property
    def build_log_file(self) -> Path:
        return self.cache_path / self.BUILD_LOG_FILE

    def is_valid_workspace(self) -> bool:
        """Validates if the workspace is initialized with a .niric file."""
        valid: bool = True
        
        if not self.niric_config_file.exists():
            valid = False
        
        if not self.niric_config_file.is_file():
            valid = False

        if not self.modules_path.exists():
            valid = False
        
        if not self.binds_path.exists():
            valid = False
        
        if not self.themes_path.exists():
            valid = False
        
        if not self.scripts_path.exists():
            valid = False
        
        if not self.output_path.exists():
            valid = False
        
        return valid

    def to_dict(self) -> dict:
        """
        Generates a full dictionary representation of the Config attributes and defaults for .niric file creation.
        """
        return {
            "version": self.VERSION,
            "paths": {
                "niri_target_file": str(self.NIRI_TARGET_FILE),

                "modules_dir": self.DIR_MODULES,
                "binds_dir": self.DIR_BINDS,
                "themes_dir": self.DIR_THEMES,
                "scripts_dir": self.DIR_SCRIPTS,
                "output_dir": self.DIR_OUTPUT,
                "cache_dir": self.DIR_CACHE,
            },
            "files": {
                "niric_config": self.NIRIC_CONFIG_FILE_NAME,
                "active_link": self.ACTIVE_LINK_NAME,
                "history_file": self.HISTORY_FILE,
                "build_cache_file": self.BUILD_CACHE_FILE,
                "build_log_file": self.BUILD_LOG_FILE,
            },
            "git": {
                "auto_commit": True,
                "default_commit_msg_prefix": self.DEFAULT_COMMIT_MSG_PREFIX,
            },
            "settings": {
                "active_theme": None,
                "auto_reload": True,
                "supported_file_extensions": list(self.SUPPORTED_FILE_EXTENSIONS),
            },
        }