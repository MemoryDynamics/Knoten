from math import exp

import pytest

from experiments.current.reference.fifo_pair_three_slot_branch import branch


@pytest.mark.parametrize("s", [0.125, 0.25])
def test_branch_closes_scalar_writes_and_has_positive_transverse_excess(s):
    a, b, odd, even = branch(s)

    def f(x):
        return x * exp(-x*x/2)

    assert a == pytest.approx(odd*f(b))
    assert b == pytest.approx(odd*f(a))
    assert a-b == pytest.approx(even*f(a-b))
    assert even / odd > exp(-1)
    assert even**2 > 1


def test_fraction_domain_excludes_q_ge_one():
    with pytest.raises(ValueError, match="split fraction"):
        branch(0.75)
