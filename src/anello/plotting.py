"""Plotting utilities."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np


def plot_ring(radius: float, n_points: int = 361) -> None:
    """Plot an undeformed circular ring."""
    if radius <= 0:
        raise ValueError("radius must be positive")
    if n_points < 3:
        raise ValueError("n_points must be >= 3")

    theta = np.linspace(0.0, 2.0 * math.pi, n_points, endpoint=True)
    x = radius * np.cos(theta)
    y = radius * np.sin(theta)

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(x, y, "k-", linewidth=2)
    ax.set_aspect("equal", "box")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(f"Undeformed Ring (R={radius})")
    ax.grid(True, linestyle="--", alpha=0.4)

    plt.show()
