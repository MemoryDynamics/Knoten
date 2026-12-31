"""Small unregistered fixtures only, without running the matched experiment."""

from itertools import product
from math import exp

import pytest

from emergenz_knoten import core
from experiments.current.reference.fifo_matched_drive import classify, rectangular, two_steps


def test_innovation_order_and_history_shift():
    config = core.SimulationConfig(dim=1, max_memory=2, alpha=0.5, epsilon=0.125,
                                   eta=0.5, amplitude_att=0.)
    x, step = two_steps((1.,), (2., -2.), config)
    assert x == pytest.approx(0.25-exp(-0.5)/8, abs=1e-15)
    assert step == pytest.approx(-0.25+x*exp(-x*x/2)/8, abs=1e-15)
    with pytest.raises(ValueError):
        two_steps((1., 2.), (2., -2.), config)


def test_shared_response_cancels_but_address_specific_response_need_not():
    for common in (-1., 0., 17.):
        steps = [common+a+b for a, b in product([1., 3.], [2., -1.])]
        squares = [x*x for x in steps]
        assert rectangular(squares) == -12.
        squares[-1] += 1.
        assert rectangular(squares) == -11.


def test_decision_requires_signs_and_each_opposite_pair():
    def decision(values):
        return classify([{"third": t*1e-10, "drive": (s, 0.)}
                         for t, s in zip(values, [1, 1, 1, -1, -1, -1], strict=True)])["outcome"]

    assert decision([10, 10, 10, -20, -20, -20]) == "signed-residual"
    assert decision([10, 10, 10, -10, -10, -10]) == "unresolved-mean"
    assert decision([10, 10, 10, -10, -20, -20]) == "prediction-mismatch"
    assert decision([-2, 10, 10, -8, -20, -20]) == "prediction-mismatch"
