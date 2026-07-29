import typer
from pathlib import Path

from niric.core import Config, Initializer
from niric.models import InitStatus

from niric.cli_helpers import require_workspace, build_logger, confirm
from niric.globals import console, global_logger, target


app = typer.Typer(
    name="niric",
    help="Niri Configuration Compiler"
)

DEFAULT_WORKSPACE = Config.DEFAULT_WORKSPACE_NAME

@app.command()
def version():
    """
    Show Niric version.
    """
    console.info(f"Niric v{Config.VERSION}")

@app.command()
def init(path: Path = typer.Argument(DEFAULT_WORKSPACE)):
    """
    Initialize Niric workspace and core services.
    """

    console.debug(f"Initializing Niric workspace at {path}")

    initializer = Initializer()
    result = initializer.check(path)
    
    if result.status == InitStatus.ALREADY_EXISTS:
        console.warning("Workspace already exists")
        return
    
    if result.status == InitStatus.INVALID_WORKSPACE:
        console.warning(f"Folder '{path}' exists but is not a Niric workspace")

        if not confirm("Do you want to create a new Niric workspace in this folder? (y/n): "):
            console.info("Aborting")
            return
        
    result = initializer.initialize(path)

    if result.status == InitStatus.OK:
        global_logger.success(f"Niric workspace initialized at {path}")

        workspace_logger = build_logger(path)
        workspace_logger.info("Workspace initialized")

        console.success(f"Niric workspace initialized at {path}")
        target.set(path)

@app.command()
def set(path: Path):
    """
    Set target workspace for Niri configuration.
    """
    global_logger.success(f"Workspace set to {path}")
    console.success(f"Workspace set to {path}")
    target.set(path)

@app.command()
def status():
    """
    Show Niric workspace status.
    """

    require_workspace()

@app.command()
def build():
    """
    Build Niri configuration.
    """

    workspace = require_workspace()
    
    if workspace is None:
        return

    workspace_logger = build_logger(workspace)

    console.info("Starting build")

    workspace_logger.info("Build command started")

    console.warning("Build system not implemented yet")

if __name__ == "__main__":
    app()