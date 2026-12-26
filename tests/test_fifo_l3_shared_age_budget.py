from itertools import product

import numpy as np
import pytest

from experiments.current.reference.fifo_l3_shared_age_budget import allocation_bound


def test_slotwise_envelope_is_the_exact_maximum_over_assignments():
    a = [0.0, 4.0, -2.0, 1.0]
    b = [0.0, 2.0, -1.0, 3.0]
    possible = product(*zip(a, b, [0.0]*len(a), strict=True))
    assert allocation_bound(a, b) == max(map(sum, possible)) == 7.0


def test_template_fits_when_demands_use_distinct_age_slots():
    a, b = [0.0, 4.0, 0.0], [0.0, 0.0, 5.0]
    assert allocation_bound(a, b) == sum(a) + sum(b)


def test_template_loses_half_under_identical_positive_age_support():
    a = np.array([0.0, 1.0, 2.0])
    np.testing.assert_equal(allocation_bound(a, a), (a.sum() + a.sum()) / 2)
    with pytest.raises(ValueError, match="aligned"):
        allocation_bound(a, a[:2])
