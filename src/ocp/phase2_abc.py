"""Phase 2: OCP with ABC (Open/Closed via polymorphism).

This module demonstrates an OCP-friendly design where new shapes can be added by
creating new `Shape` implementations without modifying existing area-computation
logic.

Key idea:
- The `Shape` abstraction is closed for modification.
- New shapes are open for extension via new classes implementing `Shape`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from math import pi
from typing import Iterable

from src.common.errors import ValidationError
from src.common.logging import get_logger

logger = get_logger(__name__)


class Shape(ABC):
    """Abstract base class for shapes that can compute area."""

    @abstractmethod
    def area(self) -> float:
        """Compute the area of the shape.

        Returns:
            Area of the shape.

        Raises:
            ValidationError: If shape state is invalid.
        """
        raise NotImplementedError


@dataclass(frozen=True)
class Circle(Shape):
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
class Rectangle(Shape):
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


def total_area(shapes: Iterable[Shape]) -> float:
    """Compute the total area of multiple shapes.

    This function is OCP-friendly: adding new shapes does not require changes here
    as long as they implement the `Shape` interface.

    Args:
        shapes: Iterable of `Shape` objects.

    Returns:
        Sum of all shape areas.

    Raises:
        ValidationError: If any shape has invalid internal state.
    """
    total = 0.0
    count = 0

    for shape in shapes:
        total += shape.area()
        count += 1

    logger.debug("Computed total area for %d shapes: %s", count, total)
    return total
