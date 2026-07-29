from pathlib import Path

from niric.core import Config, Logger
from niric.globals import console, target

def require_workspace() -> Path | None:
    workspace = target.get()

    if workspace is None:
        console.error("No workspace is set.")
        return None

    if not workspace.exists():
        console.error("Workspace does not exist.")
        return None

    if not workspace.is_dir():
        console.error("Workspace is not a directory.")
        return None

    if not Config(workspace).is_valid_workspace():
        console.error("Workspace is not a valid Niric workspace.")
        return None

    return workspace

def build_logger(workspace: Path) -> Logger:
    config = Config(workspace)
    return Logger(config.build_log_path)

def confirm(message: str) -> bool:
    return console.ask(message, default="y").lower() == "y"