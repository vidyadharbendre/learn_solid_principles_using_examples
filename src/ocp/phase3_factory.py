"""Phase 3: OCP with Factory (Open/Closed via registration).

This module demonstrates an OCP-friendly design using a factory + registry of
builders. Adding new shapes is done by registering a builder function, without
modifying existing factory or calculation logic.

Key idea:
- Closed for modification: `ShapeFactory.create()` and `calculate_area()` stay stable.
- Open for extension: new shapes are added by registering new builders.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import pi
from typing import Callable, Dict, Mapping, Protocol

from src.common.errors import NotSupportedError, ValidationError
from src.common.logging import get_logger

logger = get_logger(__name__)


class Shape(Protocol):
    """Protocol for shapes that can compute area."""

    def area(self) -> float:
        """Return the computed area."""
        ...


@dataclass(frozen=True)
class Circle:
    """Circle shape implementation.

    Attributes:
        radius: Radius of the circle. Must be > 0.
    """

    radius: float

    def area(self) -> float:
        """Compute circle area.

        Returns:
            Area of the circle.

        Raises:
            ValidationError: If `radius` is <= 0.
        """
        if self.radius <= 0:
            raise ValidationError("radius must be > 0")
        return pi * self.radius**2


@dataclass(frozen=True)
class Rectangle:
    """Rectangle shape implementation.

    Attributes:
        width: Width of the rectangle. Must be > 0.
        height: Height of the rectangle. Must be > 0.
    """

    width: float
    height: float

    def area(self) -> float:
        """Compute rectangle area.

        Returns:
            Area of the rectangle.

        Raises:
            ValidationError: If `width` or `height` is <= 0.
        """
        if self.width <= 0 or self.height <= 0:
            raise ValidationError("width and height must be > 0")
        return self.width * self.height


ShapeBuilder = Callable[[Mapping[str, float]], Shape]


def _normalize_shape_type(shape_type: str) -> str:
    """Normalize a shape identifier for registry lookups."""
    return shape_type.strip().lower()


def build_circle(params: Mapping[str, float]) -> Circle:
    """Build a Circle from parameters.

    Args:
        params: Mapping containing "radius".

    Returns:
        A constructed `Circle`.

    Raises:
        ValidationError: If required parameters are missing or invalid.
    """
    if "radius" not in params:
        raise ValidationError("missing required param: radius")

    try:
        radius = float(params["radius"])
    except (TypeError, ValueError) as exc:
        raise ValidationError("radius must be a number") from exc

    return Circle(radius=radius)


def build_rectangle(params: Mapping[str, float]) -> Rectangle:
    """Build a Rectangle from parameters.

    Args:
        params: Mapping containing "width" and "height".

    Returns:
        A constructed `Rectangle`.

    Raises:
        ValidationError: If required parameters are missing or invalid.
    """
    for key in ("width", "height"):
        if key not in params:
            raise ValidationError(f"missing required param: {key}")

    try:
        width = float(params["width"])
        height = float(params["height"])
    except (TypeError, ValueError) as exc:
        raise ValidationError("width and height must be numbers") from exc

    return Rectangle(width=width, height=height)


class ShapeFactory:
    """Factory for creating shapes via registered builders."""

    def __init__(self) -> None:
        self._builders: Dict[str, ShapeBuilder] = {}

    def register(self, shape_type: str, builder: ShapeBuilder, *, overwrite: bool = False) -> None:
        """Register a builder for a given shape type.

        Args:
            shape_type: Logical shape identifier (e.g., "circle").
            builder: Callable that builds a `Shape` from a param mapping.
            overwrite: If True, replace an existing registration.

        Raises:
            ValidationError: If `shape_type` is invalid or builder is not callable.
            ValidationError: If `shape_type` is already registered and overwrite=False.
        """
        normalized = _normalize_shape_type(shape_type)
        if not normalized:
            raise ValidationError("shape_type must be non-empty")
        if not callable(builder):
            raise ValidationError("builder must be callable")

        if not overwrite and normalized in self._builders:
            raise ValidationError(f"shape_type already registered: {normalized}")

        logger.debug("Registering shape_type=%s overwrite=%s", normalized, overwrite)
        self._builders[normalized] = builder

    def create(self, shape_type: str, params: Mapping[str, float]) -> Shape:
        """Create a shape instance using a registered builder.

        Args:
            shape_type: Logical shape identifier.
            params: Parameter mapping to pass to the builder.

        Returns:
            A shape instance implementing `Shape`.

        Raises:
            NotSupportedError: If the `shape_type` has no registered builder.
            ValidationError: If `params` are invalid for the builder.
        """
        normalized = _normalize_shape_type(shape_type)

        try:
            builder = self._builders[normalized]
        except KeyError as exc:
            logger.warning("Unsupported shape_type=%s params=%s", normalized, dict(params))
            raise NotSupportedError(f"Unsupported shape_type: {shape_type}") from exc

        logger.debug("Creating shape_type=%s params=%s", normalized, dict(params))
        return builder(params)


def default_factory() -> ShapeFactory:
    """Return a factory pre-registered with built-in shapes."""
    factory = ShapeFactory()
    factory.register("circle", build_circle)
    factory.register("rectangle", build_rectangle)
    return factory


def calculate_area(shape_type: str, **kwargs: float) -> float:
    """Calculate area using the default shape factory.

    Args:
        shape_type: Logical shape identifier (e.g., "circle", "rectangle").
        **kwargs: Shape parameters.

    Returns:
        Computed area.

    Raises:
        ValidationError: If parameters are missing/invalid.
        NotSupportedError: If the shape type is unsupported.
    """
    factory = default_factory()
    shape = factory.create(shape_type, kwargs)
    return shape.area()