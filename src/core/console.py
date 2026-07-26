from enum import Enum


class Color(Enum):
    RESET = "\033[0m"

    GRAY = "\033[90m"
    CYAN = "\033[36m"
    YELLOW = "\033[33m"
    RED = "\033[31m"


class Console:
    """
    Niric terminal output renderer.
    """

    def _print(self, level: str, message: str, color: Color):
        print(f"{color.value}[{level}]{Color.RESET.value} {message}")

    def debug(self, message: str):
        self._print("DEBUG", message, Color.GRAY)

    def info(self, message: str):
        self._print("INFO", message, Color.CYAN)

    def warning(self, message: str):
        self._print("WARN", message, Color.YELLOW)

    def error(self, message: str):
        self._print("ERROR", message, Color.RED)