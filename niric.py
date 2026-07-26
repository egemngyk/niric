from typer import Typer

# pyrefly: ignore [missing-import]
from src.core.config import Config
# pyrefly: ignore [missing-import]
from src.core.workspace import WorkspaceManager
# pyrefly: ignore [missing-import]
from src.core.logger import Logger
# pyrefly: ignore [missing-import]
from src.core.console import Console


app = Typer(
    name="niric",
    help="Niri Configuration Compiler"
)


def create_context():
    """
    Initialize Niric core services.
    """

    config = Config()

    workspace = WorkspaceManager(config)
    workspace.initialize()

    logger = Logger(
        log_file=config.build_log_path
    )

    console = Console()

    return {
        "config": config,
        "workspace": workspace,
        "logger": logger,
        "console": console
    }


context = create_context()


@app.command()
def version():
    """
    Show Niric version.
    """

    context["console"].info(
        "Niric v0.0.0-dev"
    )


@app.command()
def build():
    """
    Build Niri configuration.
    """

    console = context["console"]
    logger = context["logger"]

    console.info(
        "Starting build"
    )

    logger.info(
        "Build command started"
    )

    console.warning(
        "Build system not implemented yet"
    )


@app.command()
def validate():
    """
    Validate configuration.
    """

    console = context["console"]
    logger = context["logger"]

    console.info(
        "Starting validation"
    )

    logger.info(
        "Validation command started"
    )

    console.warning(
        "Validator not implemented yet"
    )


@app.command()
def watch():
    """
    Watch configuration changes.
    """

    context["console"].warning(
        "Watcher not implemented yet"
    )


if __name__ == "__main__":
    app()