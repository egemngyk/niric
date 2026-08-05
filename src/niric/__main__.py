import typer
from pathlib import Path

from niric.core import Config, Initializer, Scanner, Parser, Validator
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
def init(path: Path = typer.Argument(default=None)):
    """
    Initialize Niric workspace and core services.
    """
    if path is None:
        path = Path.cwd() / "niric"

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

    if result.status == InitStatus.SUCCESS:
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

    workspace = require_workspace()
    if workspace is None:
        return

    console.info(f"Active workspace: {workspace}")
    scanner = Scanner(workspace)
    scanned = scanner.scan_all()

    console.info("Workspace contents:")
    for category, files in scanned.items():
        console.info(f"  - {category}: {len(files)} file(s)")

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

    scanner = Scanner(workspace)
    modules = scanner.scan_modules()
    binds = scanner.scan_binds()
    themes = scanner.scan_themes()
    scripts = scanner.scan_scripts()
    console.debug(f"Found {len(modules+binds)} modules, {len(themes)} themes, and {len(scripts)} scripts")
    
    workspace_logger.info(f"Found {len(modules+binds)} modules, {len(themes)} themes, and {len(scripts)} scripts")
    global_logger.info(f"Found {len(modules+binds)} modules, {len(themes)} themes, and {len(scripts)} scripts at {workspace}")
    
    parser = Parser()
    parsed_modules = parser.parse_modules(modules+binds)
    parsed_themes = parser.parse_themes(themes)
    parsed_scripts = parser.parse_scripts(scripts)

    console.debug(f"Parsed {len(parsed_modules)} modules, {len(parsed_themes)} themes, and {len(parsed_scripts)} scripts")
    workspace_logger.info(f"Parsed {len(parsed_modules)} modules, {len(parsed_themes)} themes, and {len(parsed_scripts)} scripts")

    validator = Validator()
    result = validator.validate(parsed_modules, parsed_themes, parsed_scripts)

    if result.has_debugs:
        for debug in result.debugs:
            path = str(debug[0]).strip(":").removeprefix(str(workspace)).strip("/")
            console.debug(f"{path} \n        {debug[1]}")

            workspace_logger.debug(f"{path}: {debug[1]}")
            global_logger.debug(f"{debug[0]}: {debug[1]}")

    if result.has_warnings:
        for warning in result.warnings:
            path = str(warning[0]).strip(":").removeprefix(str(workspace)).strip("/")
            console.warning(f"{path} \n       {warning[1]}")

            workspace_logger.warning(f"{path}: {warning[1]}")
            global_logger.warning(f"{warning[0]}: {warning[1]}")

    if result.has_errors:
        for error in result.errors:
            path = str(error[0]).strip(":").removeprefix(str(workspace)).strip("/")
            console.error(f"{path} \n        {error[1]}")

            workspace_logger.error(f"{path}: {error[1]}")
            global_logger.error(f"{error[0]}: {error[1]}")
        
        return

    console.success("All metadata files parsed and validated successfully")

    console.warning("Build system not implemented yet")

if __name__ == "__main__":
    app()