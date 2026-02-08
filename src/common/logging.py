"""Baseline structured logger utilities.

This module provides a minimal, dependency-free structured logging setup
using Python's standard `logging` library. Logs are emitted as JSON to
stdout and support optional correlation IDs for request or workflow tracing.

Typical usage:
    logger = get_logger(__name__)
    logger.info("Something happened", extra={"correlation_id": cid})
"""

from __future__ import annotations

import json
import logging
import os
import sys
import uuid
from typing import Any, Dict, Optional


class JsonFormatter(logging.Formatter):
    """Format log records as JSON.

    This formatter converts log records into a JSON payload suitable for
    log aggregation systems. It supports an optional `correlation_id`
    attribute on the log record for tracing across services or workflows.
    """

    def format(self, record: logging.LogRecord) -> str:
        """Format a log record as a JSON string.

        Args:
            record: The log record to format.

        Returns:
            A JSON-formatted string representing the log record.
        """
        payload: Dict[str, Any] = {
            "level": record.levelname,
            "name": record.name,
            "message": record.getMessage(),
        }

        correlation_id = getattr(record, "correlation_id", None)
        if correlation_id:
            payload["correlation_id"] = correlation_id

        return json.dumps(payload, ensure_ascii=False)


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """Create or return a configured structured logger.

    This function ensures a consistent logging configuration across the
    repository. Loggers are configured once per name and reused on
    subsequent calls to avoid duplicate handlers.

    Log level resolution order:
    1. Explicit `level` argument
    2. `LOG_LEVEL` environment variable
    3. Default to `"INFO"`

    Args:
        name: Logger name, typically `__name__`.
        level: Optional log level override (e.g., "DEBUG", "INFO").

    Returns:
        A configured `logging.Logger` instance emitting JSON-formatted logs.
    """
    logger = logging.getLogger(name)

    # Prevent duplicate handlers if this logger was already configured.
    if logger.handlers:
        return logger

    resolved_level = (level or os.getenv("LOG_LEVEL", "INFO")).upper()
    logger.setLevel(resolved_level)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logger.addHandler(handler)

    # Prevent logs from propagating to the root logger.
    logger.propagate = False
    return logger


def new_correlation_id() -> str:
    """Generate a new correlation ID.

    This utility can be used to tag logs belonging to the same request,
    job, or workflow. The returned value is safe to log and transport
    across system boundaries.

    Returns:
        A new correlation ID as a hex string.
    """
    return uuid.uuid4().hex
