# config/logging_config.py

import os
from loguru import logger
from config.settings import settings


def setup_logging():
    os.makedirs(settings.LOG_DIR, exist_ok=True)

    logger.remove()

    logger.add(
        os.path.join(settings.LOG_DIR, "app.log"),
        rotation="10 MB",
        level=settings.LOG_LEVEL,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
        enqueue=True,
    )

    logger.add(
        lambda msg: print(msg, end=""),
        level=settings.LOG_LEVEL
    )

    return logger