"""Phase 1: OCP-violating area calculation (branching approach).

This module intentionally violates the Open/Closed Principle (OCP) by using
conditional branching on `shape_type`. Adding a new shape requires modifying
`calculate_area`, making it fragile as the system grows.

This is the "before" state used to motivate Phase 2 (ABC) and Phase 3 (Factory).
"""

from __future__ import annotations

from dataclasses import dataclass
from math import pi

from src.common.errors import NotSupportedError, ValidationError
from src.common.logging import get_logger

logger = get_logger(__name__)


@dataclass(frozen=True)
class AreaResult:
    """Represents the output of an area calculation.

    Attributes:
        shape_type: Logical identifier of the shape (e.g., "circle", "rectangle").
        area: Computed area in square units.
    """

    shape_type: str
    area: float


def calculate_area(shape_type: str, **kwargs: float) -> AreaResult:
    """Calculate area using conditional branching (intentional OCP violation).

    This function intentionally violates the Open/Closed Principle. Supporting a
    new shape requires modifying this function, which becomes risky for teams as
    the number of shapes and callers increases.

    Args:
        shape_type: Identifier of the shape (e.g., "circle", "rectangle").
        **kwargs: Shape-specific parameters.

    Returns:
        An `AreaResult` containing the normalized `shape_type` and computed area.

    Raises:
        ValidationError: If required parameters are missing or invalid.
        NotSupportedError: If the given shape type is unsupported.
    """
    normalized_shape = shape_type.strip().lower()
    logger.debug(
        "Calculating area: shape_type=%s normalized=%s params=%s",
        shape_type,
        normalized_shape,
        kwargs,
    )

    if normalized_shape == "circle":
        radius = _require_positive(kwargs, "radius", shape_name="circle")
        result = AreaResult(shape_type="circle", area=pi * radius**2)
        logger.debug("Area computed: %s", result)
        return result

    if normalized_shape == "rectangle":
        width = _require_positive(kwargs, "width", shape_name="rectangle")
        height = _require_positive(kwargs, "height", shape_name="rectangle")
        result = AreaResult(shape_type="rectangle", area=width * height)
        logger.debug("Area computed: %s", result)
        return result

    logger.warning("Unsupported shape_type=%s params=%s", normalized_shape, kwargs)
    raise NotSupportedError(f"Unsupported shape_type: {shape_type}")


def _require_positive(params: dict[str, float], key: str, *, shape_name: str) -> float:
    """Extract and validate a required positive float parameter.

    Args:
        params: Parameter dictionary (typically **kwargs from the public API).
        key: Required parameter key.
        shape_name: Shape label used to craft helpful error messages.

    Returns:
        The validated value as a float.

    Raises:
        ValidationError: If key is missing or the value is not > 0.
    """
    if key not in params:
        raise ValidationError(f"{shape_name} requires '{key}'")

    try:
        value = float(params[key])
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{shape_name} requires '{key}' as a number") from exc

    if value <= 0:
        raise ValidationError(f"{shape_name} requires '{key}' > 0")

    return value
