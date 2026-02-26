"""Euler-Bernoulli ring model (placeholder)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .base import RingGeometry


@dataclass(frozen=True)
class EulerBernoulliRing:
    geometry: RingGeometry

    def assemble_stiffness(self, n_elems: int) -> np.ndarray:
        # TODO: implement EB ring element stiffness assembly
        return np.zeros((n_elems, n_elems))

    def assemble_geometric_stiffness(self, n_elems: int) -> np.ndarray:
        # TODO: implement EB ring geometric stiffness assembly
        return np.zeros((n_elems, n_elems))
