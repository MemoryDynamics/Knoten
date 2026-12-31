"""Enclose the response at q=1 using only rounded samples at q=0 and q=2."""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, factorial, floor, isqrt


UNIT = 10**6
ERROR = Q(1, 2*UNIT)
GRID = 2**36


class Unresolved(ValueError):
    """The data cannot certify a two-line prediction under the stated bounds."""


@dataclass(frozen=True)
class Band:
    lo: Q
    hi: Q

    def __post_init__(self):
        if self.lo > self.hi:
            raise Unresolved("empty intersection")

    def __add__(self, other):
        return Band(self.lo+other.lo, self.hi+other.hi)

    def __sub__(self, other):
        return Band(self.lo-other.hi, self.hi-other.lo)

    def __mul__(self, other):
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Band(min(products), max(products))

    def scale(self, factor):
        return self * Band(Q(factor), Q(factor))

    def sqrt(self):
        if self.lo <= 0:
            raise Unresolved("nonpositive discriminant")
        # Floor the scaled radicand before integer square root; round upper end up.
        return Band(Q(isqrt(floor(self.lo*GRID**2)), GRID),
                    Q(isqrt(floor(self.hi*GRID**2))+1, GRID))

    def nano(self):
        return [floor(self.lo*10**9), ceil(self.hi*10**9)]


def around(value, error):
    return Band(value-error, value+error)


def recurrence(samples):
    """Enclose coefficients of y[n+2]+y[n-2] = L*(y[n+1]+y[n-1]) - P*y[n]."""
    if len(samples) != 8 or not all(type(v) is int for v in samples):
        raise ValueError("eight integer readings in millionths required")
    y = [Q(v, UNIT) for v in samples]
    rows = [(y[n+1]+y[n-1], -y[n], y[n+2]+y[n-2]) for n in range(2, 6)]
    # All minor bounds are simultaneous; no choice based on the held-out response.
    left, right = Band(Q(-4), Q(4)), Band(Q(-2), Q(6))
    for (a, b, d), (e, f, h) in combinations(rows, 2):
        minor = (around(a, 2*ERROR)*around(f, ERROR)
                 - around(e, 2*ERROR)*around(b, ERROR))
        if minor.lo <= 0 <= minor.hi:
            continue
        det = a*f-b*e
        # Invert the observed rows; put all readout errors on the right side.
        x = around((d*f-b*h)/det, 16*ERROR*(abs(f)+abs(b))/abs(det))
        z = around((a*h-e*d)/det, 16*ERROR*(abs(a)+abs(e))/abs(det))
        left = Band(max(left.lo, x.lo), min(left.hi, x.hi))
        right = Band(max(right.lo, z.lo), min(right.hi, z.hi))
    if left == Band(-4, 4) and right == Band(-2, 6):
        raise Unresolved("no certified two-line minor")
    for a, b, d in rows:
        possible = left.scale(a)+right.scale(b)
        if not possible.lo-16*ERROR <= d <= possible.hi+16*ERROR:
            raise Unresolved("inconsistent recurrence")
    return left, right


def twice_cos(z):
    """Rational lower and upper Taylor sums for 2*cos(sqrt(z)), 0 <= z <= 9."""
    z = Q(z)
    term = total = Q(2)
    for j in range(1, 16):
        term *= -z / (2*j*(2*j-1))
        total += term
    return Band(total, total-term)


def frequency_square(root):
    if root.lo <= twice_cos(Q(9)).hi or root.hi >= 2:
        raise Unresolved("outside certified frequency band")
    # Move a certified endpoint only if the corresponding Taylor bound permits it.
    lo, hi = 0, 9*GRID
    while hi-lo > 1:
        mid = (lo+hi)//2
        if twice_cos(Q(mid, GRID)).lo > root.hi:
            lo = mid
        else:
            hi = mid
    lower = Q(lo, GRID)
    lo, hi = 0, 9*GRID
    while hi-lo > 1:
        mid = (lo+hi)//2
        if twice_cos(Q(mid, GRID)).hi < root.lo:
            hi = mid
        else:
            lo = mid
    return Band(lower, Q(hi, GRID))


def spectrum(samples):
    left, right = recurrence(samples)
    gap = (left*left-right.scale(4)+Band(8, 8)).sqrt()
    slow = frequency_square((left+gap).scale(Q(1, 2)))
    fast = frequency_square((left-gap).scale(Q(1, 2)))
    if slow.hi >= fast.lo:
        raise Unresolved("overlapping lines")
    return slow, fast


def response(trace, determinant, visible):
    """Impulse at t=2. Cayley-Hamilton gives moments of the visible matrix element."""
    previous, current = Band(Q(1), Q(1)), visible
    full = replay = previous.scale(2)
    direct = visible
    for j in range(1, 21):
        factor = Q((-1)**j*2**(2*j+1), factorial(2*j+1))
        full = full+current.scale(factor)
        replay = replay+direct.scale(factor)
        previous, current = current, trace*current-determinant*previous
        direct = direct*visible
    tail = around(Q(0), Q(2*6**42, factorial(43)))
    return full+tail, replay+tail


def predict(first, second):
    low, high = spectrum(first), spectrum(second)
    s0, s2 = low[0]+low[1], high[0]+high[1]
    d0, d2 = low[0]*low[1], high[0]*high[1]
    change = s2-s0
    if change.lo <= 0:
        raise Unresolved("unresolved spatial dispersion")
    memory = (d2-d0)*Band(1/change.hi, 1/change.lo)
    trace = (s0+s2).scale(Q(1, 2))
    determinant = (d0+d2).scale(Q(1, 2))
    visible = trace-memory
    coupling_sq = visible*memory-determinant
    if min(memory.lo, visible.lo, coupling_sq.lo) <= 0 or visible.hi >= 9:
        raise Unresolved("nondegenerate coupled system not certified")
    live, replay = response(trace, determinant, visible)
    return {"q0_slow": low[0], "q0_fast": low[1],
            "q2_slow": high[0], "q2_fast": high[1],
            "memory_sq": memory, "coupling_sq": coupling_sq,
            "live": live, "replay": replay}
