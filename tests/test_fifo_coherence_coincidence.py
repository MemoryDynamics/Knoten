"""Algebraic controls for the coherence vs joint occupation comparison."""

import numpy as np
import pytest


PHASES = np.array([1., 1j, -1., -1j])


def contrast(outputs):
    x, y, minus_x, minus_y = outputs
    return ((x-minus_x)+1j*(minus_y-y))/2


def classical(u, v):
    a = np.linalg.norm(u, axis=1)**2
    b = np.linalg.norm(v, axis=1)**2
    d = np.array([np.mean(np.linalg.norm(u+phase*v, axis=1)**2)/2 for phase in PHASES])
    return np.mean(a), np.mean(b), np.mean(a*b), d


def test_classical_decomposition_and_nonorthogonal_components():
    u = np.array([[1., 1j], [0., 1.], [1., 1j], [1., -1j]])
    v = np.array([[1j, 0.], [0., 0.], [1j, 0.], [1., 0.]])
    a, b, joint, outputs = classical(u, v)
    inner = (u.conj()*v).sum(axis=1)
    assert contrast(outputs) == pytest.approx(inner.mean())
    assert outputs[0]+outputs[2] == pytest.approx(a+b)
    assert outputs[1]+outputs[3] == pytest.approx(a+b)
    residual = joint-abs(contrast(outputs))**2
    # In two complex dimensions, the Gram determinant is a squared minor.
    gram = abs(u[:, 0]*v[:, 1]-u[:, 1]*v[:, 0])**2
    assert residual == pytest.approx(gram.mean()+inner.var())
    assert residual > 0


def occupations(rho):
    # At most two quanta in total; keep local levels 0,1,2.
    lower = np.diag(np.sqrt([1., 2.]), 1)
    a, b = np.kron(lower, np.eye(3)), np.kron(np.eye(3), lower)
    na, nb = a.T@a, b.T@b

    def mean(operator):
        return np.trace(rho@operator).real

    mixed = [(a+phase*b)/np.sqrt(2) for phase in PHASES]
    return mean(na), mean(nb), mean(na@nb), np.array([mean(c.conj().T@c) for c in mixed])


VAC, B, _, A, BOTH = np.eye(9)[:5]


def pure(state):
    return np.outer(state, state.conj())


@pytest.mark.parametrize("p,r,phase", [(1., 0., 1.), (1., 0., 1j), (0.6, 0.09, -1j),
                                       (0.5, 0.2, 1.), (0.8, 0., -1.)])
def test_one_excitation_reference_and_contamination(p, r, phase):
    coherent = pure((A+phase*B)/np.sqrt(2))
    vacuum_and_pair = (1-p-r)*pure(VAC)+r*pure(BOTH)
    a, b, joint, outputs = occupations(p*coherent+vacuum_and_pair)
    assert (a, b, joint) == pytest.approx((p/2+r, p/2+r, r))
    assert contrast(outputs) == pytest.approx(p*phase/2)
    assert abs(contrast(outputs))**2-joint == pytest.approx(p*p/4-r)
    x, y, prod, dephased = occupations(p*(pure(A)+pure(B))/2+vacuum_and_pair)
    assert (x, y, prod) == pytest.approx((a, b, joint))
    assert contrast(dephased) == pytest.approx(0.)


def test_switching_inputs_can_fake_the_witness():
    u = np.array([[0.], [1.]])
    a, b, joint, exclusive = classical(u, 1-u)
    amplitudes = np.ones_like(u)/np.sqrt(2)
    x, y, simultaneous, wave = classical(amplitudes, amplitudes)
    assert (a, b) == pytest.approx((x, y))
    assert joint == abs(contrast(exclusive))**2 == 0.
    assert simultaneous == pytest.approx(abs(contrast(wave))**2)
    assert abs(contrast(wave))**2-joint == pytest.approx(0.25)
    for left, right in ((u, 1-u), (amplitudes, amplitudes)):
        np.testing.assert_allclose(classical(left, right*0)[3], 0.25)
        np.testing.assert_allclose(classical(left*0, right)[3], 0.25)
    np.testing.assert_allclose(wave, occupations(pure((A+B)/np.sqrt(2)))[3])
