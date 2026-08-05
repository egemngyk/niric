from enum import Enum


class Color(Enum):
    RESET = "\033[0m"

    GRAY = "\033[90m"
    GREEN = "\033[32m"
    CYAN = "\033[36m"
    LIGHT_BLUE = "\033[94m"
    YELLOW = "\033[33m"
    RED = "\033[31m"


class Console:
    """
    Niric terminal output renderer.
    """

    def __init__(self, debug: bool = False):
        self.debug_enabled = debug

    def _print(self, level: str, message: str, color: Color):
        print(f"{color.value}[{level}]{Color.RESET.value} {message}")

    def debug(self, message: str):
        if self.debug_enabled:
            self._print("DEBUG", message, Color.GRAY)

    def ask(self, message: str, default: str = "y") -> str:
        return input(f"{Color.LIGHT_BLUE.value}[ASK{Color.RESET.value}] {Color.RESET.value} {message}")

    def info(self, message: str):
        self._print("INFO", message, Color.CYAN)

    def success(self, message: str):
        self._print("SUCCESS", message, Color.GREEN)

    def warning(self, message: str):
        self._print("WARN", message, Color.YELLOW)

    def error(self, message: str):
        self._print("ERROR", message, Color.RED)