import logging
import os
import sys


_DEFAULT_LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s - %(message)s"
_DEFAULT_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def _parse_log_level(level_str: str) -> int:
    """Return a logging level int from a string, defaulting to INFO on invalid input."""
    normalized = (level_str or "").strip().upper()
    mapping = {
        "CRITICAL": logging.CRITICAL,
        "ERROR": logging.ERROR,
        "WARNING": logging.WARNING,
        "WARN": logging.WARNING,
        "INFO": logging.INFO,
        "DEBUG": logging.DEBUG,
        "NOTSET": logging.NOTSET,
        "TRACE": logging.DEBUG,  # Map TRACE to DEBUG if provided
    }
    return mapping.get(normalized, logging.INFO)


def setup_logging(default_level: str | None = None) -> logging.Logger:
    """Configure root logger to log to stdout with a concise formatter.

    Respects LOG_LEVEL env var if present. Returns the configured root logger.
    """
    level_str = os.getenv("LOG_LEVEL", default_level or "INFO")
    level = _parse_log_level(level_str)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    # Clear existing handlers to avoid duplicate logs in reloads
    for handler in list(root_logger.handlers):
        root_logger.removeHandler(handler)

    stream_handler = logging.StreamHandler(stream=sys.stdout)
    stream_handler.setLevel(level)
    formatter = logging.Formatter(fmt=_DEFAULT_LOG_FORMAT, datefmt=_DEFAULT_DATE_FORMAT)
    stream_handler.setFormatter(formatter)
    root_logger.addHandler(stream_handler)

    # Make third-party libraries a bit quieter unless explicitly overridden
    logging.getLogger("discord").setLevel(max(logging.WARNING, level))

    root_logger.debug("Logging initialized", extra={"effective_level": logging.getLevelName(level)})
    return root_logger


def get_logger(name: str) -> logging.Logger:
    """Convenience helper to get a named logger."""
    return logging.getLogger(name)

def masked(value: str | None) -> str:
    return "<set>" if value else "<missing>"
