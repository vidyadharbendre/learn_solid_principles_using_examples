import pytest

from src.common.errors import NotSupportedError, ValidationError
from src.ocp.phase1_problem import calculate_area as calc_v1
from src.ocp.phase3_factory import calculate_area as calc_v3


def test_phase1_invalid_circle() -> None:
    with pytest.raises(ValidationError):
        calc_v1("circle", radius=0)


def test_phase3_unsupported_shape() -> None:
    with pytest.raises(NotSupportedError):
        calc_v3("triangle", side=3)
