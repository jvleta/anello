"""Euler-Bernoulli ring model."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .base import RingGeometry


@dataclass(frozen=True)
class EulerBernoulliRing:
    geometry: RingGeometry
    bending_stiffness: float = 1.0  # EI
    hoop_force: float = -1.0        # N₀ (negative = compressive)

    def assemble_stiffness(self, n_elems: int) -> np.ndarray:
        R = self.geometry.radius
        EI = self.bending_stiffness
        L = 2.0 * np.pi * R / n_elems
        n_dofs = 2 * n_elems
        K = np.zeros((n_dofs, n_dofs))
        k_e = (EI / L**3) * np.array([
            [ 12,    6*L,  -12,    6*L],
            [  6*L,  4*L**2, -6*L,  2*L**2],
            [-12,   -6*L,   12,   -6*L],
            [  6*L,  2*L**2, -6*L,  4*L**2],
        ])
        for i in range(n_elems):
            j = (i + 1) % n_elems
            dofs = [2*i, 2*i+1, 2*j, 2*j+1]
            K[np.ix_(dofs, dofs)] += k_e
        return K

    def assemble_geometric_stiffness(self, n_elems: int) -> np.ndarray:
        R = self.geometry.radius
        N0 = self.hoop_force
        L = 2.0 * np.pi * R / n_elems
        n_dofs = 2 * n_elems
        Kg = np.zeros((n_dofs, n_dofs))
        kg_e = (N0 / (30.0 * L)) * np.array([
            [ 36,    3*L,  -36,    3*L],
            [  3*L,  4*L**2, -3*L, -L**2],
            [-36,   -3*L,   36,   -3*L],
            [  3*L, -L**2,  -3*L,  4*L**2],
        ])
        for i in range(n_elems):
            j = (i + 1) % n_elems
            dofs = [2*i, 2*i+1, 2*j, 2*j+1]
            Kg[np.ix_(dofs, dofs)] += kg_e
        return Kg
