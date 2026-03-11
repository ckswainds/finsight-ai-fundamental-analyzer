import logging
import logging.handlers
import os
from datetime import datetime
from .constants import ROOT_DIR, DATA_DIR

# Create logs directory
LOGS_DIR = os.path.join(ROOT_DIR, "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Log file paths
LOG_FILE = os.path.join(LOGS_DIR, "app.log")
ERROR_LOG_FILE = os.path.join(LOGS_DIR, "error.log")
DEBUG_LOG_FILE = os.path.join(LOGS_DIR, "debug.log")

# Log format with essential information
LOG_FORMAT = logging.Formatter(
    fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Detailed format for debugging
DEBUG_FORMAT = logging.Formatter(
    fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s | [%(filename)s:%(pathname)s]",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def setup_logger(name: str, level=logging.INFO):
    """
    Setup a production-level logger with multiple handlers.
    
    Args:
        name: Logger name (typically __name__)
        level: Logging level (default: INFO)
    
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Prevent duplicate handlers
    if logger.hasHandlers():
        return logger
    
    # Console Handler - INFO level for user visibility
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(LOG_FORMAT)
    
    # File Handler - Rotating file to prevent large log files
    # Max size: 10MB, backup count: 5 files
    file_handler = logging.handlers.RotatingFileHandler(
        LOG_FILE,
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=5
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(LOG_FORMAT)
    
    # Error File Handler - Only errors and critical messages
    error_handler = logging.handlers.RotatingFileHandler(
        ERROR_LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(LOG_FORMAT)
    
    # Debug File Handler - All messages including debug
    debug_handler = logging.handlers.RotatingFileHandler(
        DEBUG_LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    debug_handler.setLevel(logging.DEBUG)
    debug_handler.setFormatter(DEBUG_FORMAT)
    
    # Add handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(debug_handler)
    
    return logger


def get_logger(name: str):
    """
    Get or create a logger instance.
    
    Args:
        name: Logger name (typically __name__)
    
    Returns:
        Logger instance
    """
    return setup_logger(name)


# Root logger configuration for all modules
def configure_root_logging(level=logging.INFO):
    """
    Configure root logging for the entire application.
    
    Args:
        level: Logging level for the application
    """
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    
    # Prevent duplicate handlers
    if root_logger.hasHandlers():
        root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(LOG_FORMAT)
    root_logger.addHandler(console_handler)
    
    # Main log file
    file_handler = logging.handlers.RotatingFileHandler(
        LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(LOG_FORMAT)
    root_logger.addHandler(file_handler)
    
    # Error log file
    error_handler = logging.handlers.RotatingFileHandler(
        ERROR_LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(LOG_FORMAT)
    root_logger.addHandler(error_handler)
    
    # Debug log file
    debug_handler = logging.handlers.RotatingFileHandler(
        DEBUG_LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    debug_handler.setLevel(logging.DEBUG)
    debug_handler.setFormatter(DEBUG_FORMAT)
    root_logger.addHandler(debug_handler)
    
    root_logger.info(f"Logging initialized at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


# Initialize logging on import
configure_root_logging()

