from pathlib import Path

from niric.models.init import InitResult, InitStatus
from niric.core.config import Config
from niric.core.workspace import WorkspaceManager

class Initializer:
    def check(self, path: Path) -> InitResult:
        if path.exists():
            config = Config(path)

            if config.is_valid_workspace():
                return InitResult(
                    status=InitStatus.ALREADY_EXISTS,
                )

            return InitResult(
                status=InitStatus.INVALID_WORKSPACE,
            )

        return InitResult(
            status=InitStatus.OK,
        )

    def initialize(self, path: Path) -> InitResult:
        config = Config(path)

        WorkspaceManager(config).initialize()

        return InitResult(
            status=InitStatus.SUCCESS,
        )