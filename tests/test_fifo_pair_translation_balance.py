import numpy as np

from emergenz_knoten.state import FiniteMemoryState
from experiments.current.reference.fifo_pair_translation_balance import checked_reads, direct_reads


def shape(sign=1.):
    return FiniteMemoryState(np.zeros(2), sign*np.array([[0., 0.], [.4, .8]]), [.5, .25])


def test_inverted_shapes_balance_and_generic_shapes_need_a_common_mode_correction():
    difference = np.array([-3., .2])
    mirrored = checked_reads(shape(), shape(-1.), difference, .075)
    np.testing.assert_allclose(mirrored["existing_cross_sum"], 0., atol=1e-14)
    plain = checked_reads(shape(), shape(), difference, .075)
    assert np.linalg.norm(plain["existing_cross_sum"]) > 1e-4
    b = np.array(plain["existing_cross_reads"])
    u = np.array(plain["symmetric_static_reads"])
    np.testing.assert_allclose(u, b-b.mean(axis=0), atol=1e-14)


def test_rectangle_read_integral_matches_direct_independent_line_quadrature():
    first, second = shape(), shape()
    diff0, diff1 = np.array([-2.8, .2]), np.array([-4.1, -.4])
    zero, center = np.zeros(2), np.array([-.61, .35])
    corners = ((zero, diff0), (center, diff0), (center, diff1), (zero, diff1), (zero, diff0))
    points, weights = np.polynomial.legendre.leggauss(16)
    values = []
    for (c0, d0), (c1, d1) in zip(corners[:-1], corners[1:], strict=True):
        dc, dd = c1-c0, d1-d0
        legs = np.stack((dc+.5*dd, dc-.5*dd))
        values.append(sum(w*np.sum(direct_reads(first, second, d0+(t+1)/2*dd, .075)*legs)/2
                          for t, w in zip(points, weights, strict=True)))
    expected = center @ (direct_reads(first, second, diff0, .075).sum(axis=0)
                         -direct_reads(first, second, diff1, .075).sum(axis=0))
    assert abs(expected) > 1e-4
    np.testing.assert_allclose(sum(values), expected, atol=1e-14)
