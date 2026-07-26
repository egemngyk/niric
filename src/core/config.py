from pathlib import Path
import os

class Config:
    """
    Niric projesi için merkezi yapılandırma ve yol yöneticisi.
    """
    
    # Varsayılan Sistem Yolları
    NIRI_CONFIG_DIR: Path = Path("/home/egemen/.config/niri")
    NIRI_TARGET_FILE: Path = NIRI_CONFIG_DIR / "config.kdl"

    NIRIC_WORKSPACE_DIR: Path = Path("/home/egemen/data/yazilim/py/niric/sandbox")
    
    # Klasör / Dosya İsim Sabitleri
    DIR_MODULES: str = "modules"
    DIR_BINDS: str = "binds"
    DIR_THEMES: str = "themes"
    DIR_SCRIPTS: str = "scripts"
    DIR_OUTPUT: str = "output"
    DIR_CACHE: str = "cache"
    
    OUTPUT_FILE_NAME: str = "config.kdl"      # Üretilen nihai dosya
    ACTIVE_LINK_NAME: str = "active.kdl"

    HISTORY_FILE: str = "history.json"

    BUILD_CACHE_FILE: str = "build.kdl"
    BUILD_LOG_FILE: str = "build.log"
    
    # Git & Build Sabitleri
    DEFAULT_COMMIT_MSG_PREFIX: str = "build: auto-generated configuration"
    SUPPORTED_FILE_EXTENSIONS: tuple = (".kdl",)

    def __init__(self, workspace_path: Path | str | None = None):
        """
        Workspace yoluna göre dinamik alt yolları hesaplar.
        """

        if workspace_path is None:
            workspace_path = self.NIRIC_WORKSPACE_DIR

        self.workspace_root = Path(workspace_path).resolve()
        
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
    def build_log_path(self) -> Path:
        return self.cache_path / self.BUILD_LOG_FILE

    def is_valid_workspace(self) -> bool:
        """Validates if the workspace folder has a valid Niric structure."""
        required = [
            self.modules_path,
            self.binds_path,
            self.themes_path,
            self.scripts_path,
        ]

        return all(
            path.exists() and path.is_dir()
            for path in required
        )