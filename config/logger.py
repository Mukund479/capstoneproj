import logging
from logging.handlers import RotatingFileHandler

def setup_logger():
    logger = logging.getLogger("pipeline")

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        handler = RotatingFileHandler(
            "logs/pipeline.log",
            maxBytes=1000000,
            backupCount=5
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger
