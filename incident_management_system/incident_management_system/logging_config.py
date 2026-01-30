import logging
logger = logging.getLogger(__name__)
from .settings import env


DJANGO_LOG_LEVEL = env('DJANGO_LOG_LEVEL')


class ColoredFormatter(logging.Formatter):
    # ANSI escape codes
    COLORS = {
        "DEBUG": "\033[36m",    # Cyan
        "INFO": "\033[32m",     # Green
        "WARNING": "\033[33m",  # Yellow
        "ERROR": "\033[31m",    # Red
        "CRITICAL": "\033[41m", # Red background
    }
    RESET = "\033[0m"

    def format(self, record):
        color = self.COLORS.get(record.levelname, self.RESET)
        message = super().format(record)
        return f"{color}{message}{self.RESET}"


LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    "formatters": {
        "simple": {
            "format": "[{levelname} - {asctime}]\n[{filename} {lineno} - {funcName}()]\n[{pathname}]\n{message}",
            "style": "{",
        },
        "colored": {
            "()": "incident_management_system.logging_config.ColoredFormatter",
            "format": "[{levelname} - {asctime}]\n[{filename} {lineno} - {funcName}()]\n[{pathname}]\n{message}",
            "style": "{",
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'colored',
        },  
        'file': {
            'class': 'logging.FileHandler',
            'filename': 'logs/incident_management_system.log',
            'formatter': 'simple',
        },
    },
    'loggers': {
        '': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
        },
    },
}