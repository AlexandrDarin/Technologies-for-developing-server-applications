import logging
import sys
from app.core.config import settings

def setup_logger():
    """Настройка логирования"""
    logger = logging.getLogger("todo_api")
    
    level = logging.DEBUG if settings.debug else logging.INFO
    logger.setLevel(level)
    
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
    )
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger

logger = setup_logger()