"""Base interfaces for ring models."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import numpy as np


@dataclass(frozen=True)
class RingGeometry:
    radius: float


class RingModel(Protocol):
    """Interface for ring models used by solvers."""

    geometry: RingGeometry

    def assemble_stiffness(self, n_elems: int) -> np.ndarray:
        """Return the material stiffness matrix."""

    def assemble_geometric_stiffness(self, n_elems: int) -> np.ndarray:
        """Return the geometric stiffness matrix."""
