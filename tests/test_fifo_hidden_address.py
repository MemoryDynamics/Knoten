"""Synthetic support sets and a non-target null geometry."""

from decimal import Decimal as D
from itertools import product

import pytest

from experiments.current.reference.fifo_hidden_address import direct, support_gap


def test_common_playback_with_independently_permuted_labels():
    cells = [[a+b+1., -a+2*b] for a, b in product((0., 2.), (1., 3.))]
    assert support_gap(cells) == 0.
    cells[2].reverse()
    assert support_gap(cells) == 0.
    assert support_gap([[0., 1.], [0., 1.], [0., 1.], [5., 6.]]) == 3.
    with pytest.raises(ValueError):
        support_gap(cells[:3])


def test_opposite_signs_at_identical_visible_distances():
    # Both visible addresses collapse to zero here; only C can move x.
    x, z, step = direct(D(0), D(0), 0, -1)
    assert float(x) == pytest.approx(-2*float(D(-2).exp())/256)
    assert float(z) == pytest.approx(-float(D("-0.5").exp())/128)
    assert step < 0
    assert direct(D(0), D(0), 0, -1, playback=z) == (x, z, step)
