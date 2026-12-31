import numpy as np
import pytest
from scipy.integrate import quad
from scipy.stats import norm

from emergenz_knoten.core import update_history
from experiments.current.reference.fifo_native_write_visibility import (
    cohort_budget, local_turns, oldest_mark_trials, oldest_mark_tv,
)


def test_native_oldest_slot_disappears_given_any_common_first_write():
    plus = np.array([[0., 0.], [1., 1.], [2., 0.]])
    minus = plus.copy()
    minus[-1] = [3., 1.]
    for x in ([0., 0.], [.3, -.5], [2., 5.]):
        a = update_history(plus.copy(), x, len(plus))[0]
        b = update_history(minus.copy(), x, len(minus))[0]
        np.testing.assert_array_equal(a, b)


def test_gaussian_exact_tv_against_likelihood_half_space():
    gap, eps = .63, 1.7
    observed = quad(lambda x: norm.pdf(x, loc=gap, scale=eps)-norm.pdf(x, scale=eps), gap/2, np.inf)[0]
    assert oldest_mark_tv(gap, eps) == pytest.approx(observed, abs=1e-13)
    assert oldest_mark_tv(0., eps) == 0.
    n = oldest_mark_trials(gap, eps, .75)
    assert .5+.5*oldest_mark_tv(gap, eps, n-1) < .75 <= .5+.5*oldest_mark_tv(gap, eps, n)


def test_age_budget_expires_oldest_edit_first_and_enforces_a_common_head():
    result = cohort_budget([0., 2., 3.], [.8, .4, .2], 2., .5, 1.)
    np.testing.assert_allclose(result["drift_bounds"], [.7, .2, 0.])
    assert result["kl_bound"] == pytest.approx((.7**2+.2**2)/8)
    assert result["tv_bound"] == pytest.approx(np.sqrt(result["kl_bound"]/2))
    with pytest.raises(ValueError, match="same head"):
        cohort_budget([1., 2., 0.], [.8, .4, .2], 2., .5, 1.)


def test_local_turn_is_rigid_invariant_and_does_not_join_separate_visits():
    v = np.array([[0., 0.], [1., 0.], [1., 1.], [4., 0.], [0., 0.], [1., 0.]])
    center = np.zeros(2)
    np.testing.assert_array_equal(local_turns(v, center, 2., .1), [1.])
    rotate = np.array([[0., -1.], [1., 0.]])
    translate = np.array([-.5, .25])
    np.testing.assert_array_equal(local_turns(v@rotate+translate, translate, 2., .1), [1.])
    np.testing.assert_array_equal(local_turns(v*[1., -1.], center, 2., .1), [-1.])
