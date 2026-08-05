from pathlib import Path

from niric.core import Console, Logger, WorkspaceTarget

console = Console(debug=True)

GLOBAL_LOG_PATH = Path(Path.home() / ".local" / "niric" / "logs" / "niric.log")
GLOBAL_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
GLOBAL_LOG_PATH.touch(exist_ok=True)

global_logger = Logger(log_file=GLOBAL_LOG_PATH)

target = WorkspaceTarget()