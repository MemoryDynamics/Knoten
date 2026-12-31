"""Fixed-grid linear radial sensitivity solver in a regular variable y=s*f_z."""

from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded


def solve_dirichlet_robin(s, potential, source, beta, right):
    """Solve -y''+V*y=source with y(0)=0 and y'(L)+beta*y(L)=right."""
    s, potential, source = map(lambda value: np.asarray(value, dtype=float), (s, potential, source))
    if (s.ndim != 1 or len(s) < 3 or s.shape != potential.shape or s.shape != source.shape
            or not np.isfinite(s).all() or s[0] != 0 or s[-1] <= 0):
        raise ValueError("a finite aligned grid starting at zero is required")
    h = s[-1]/(len(s)-1)
    if not np.allclose(np.diff(s), h, rtol=1e-10, atol=0):
        raise ValueError("the centered stencil requires a uniform grid")
    diagonal = 2+h*h*potential[1:]
    rhs = h*h*source[1:]
    # Eliminate a centered Robin ghost and divide its row by two for symmetry.
    diagonal[-1] = 1+h*beta+0.5*h*h*potential[-1]
    rhs[-1] = 0.5*h*h*source[-1]+h*right
    band = np.zeros((3, len(diagonal)))
    band[0, 1:] = band[2, :-1] = -1
    band[1] = diagonal
    values = solve_banded((1, 1), band, rhs)
    residual = diagonal*values-rhs
    residual[:-1] -= values[1:]
    residual[1:] -= values[:-1]
    return np.r_[0.0, values], float(np.max(np.abs(residual)))
