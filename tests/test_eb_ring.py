import numpy as np

from anello.models.base import RingGeometry
from anello.models.eb_ring import EulerBernoulliRing


def test_eb_ring_stiffness_shape_matches_dofs():
    # For an EB ring, we expect 2 DOFs per node (w, theta).
    # With n_elems elements on a closed ring, nodes == n_elems.
    n_elems = 8
    model = EulerBernoulliRing(geometry=RingGeometry(radius=1.0))

    k = model.assemble_stiffness(n_elems)
    kg = model.assemble_geometric_stiffness(n_elems)

    expected = 2 * n_elems
    assert k.shape == (expected, expected)
    assert kg.shape == (expected, expected)


def test_eb_ring_stiffness_not_all_zero():
    n_elems = 8
    model = EulerBernoulliRing(geometry=RingGeometry(radius=1.0))

    k = model.assemble_stiffness(n_elems)

    assert not np.allclose(k, 0.0)
