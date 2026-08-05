import logging
from pathlib import Path


class Logger:

    def __init__(self, log_file: Path):
        self.logger = logging.getLogger("niric")

        self.logger.setLevel(logging.DEBUG)

        if self.logger.handlers:
            return

        handler = logging.FileHandler(log_file, encoding="utf-8")
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        handler.setFormatter(formatter)

        self.logger.addHandler(handler)

    def success(self, message: str):
        self.logger.info(message)

    def debug(self, message: str):
        self.logger.debug(message)


    def info(self, message: str):
        self.logger.info(message)


    def warning(self, message: str):
        self.logger.warning(message)


    def error(self, message: str):
        self.logger.error(message)