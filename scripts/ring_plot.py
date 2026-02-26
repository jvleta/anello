#!/usr/bin/env python3
"""Plot an undeformed circular ring."""

from __future__ import annotations

import argparse

from anello.plotting import plot_ring


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot an undeformed ring.")
    parser.add_argument("--radius", type=float, default=1.0, help="Ring radius")
    parser.add_argument(
        "--n-points",
        type=int,
        default=361,
        help="Number of points to draw around the ring",
    )
    args = parser.parse_args()

    plot_ring(args.radius, args.n_points)


if __name__ == "__main__":
    main()
