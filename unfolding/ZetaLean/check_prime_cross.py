"""Cell integrals of ordered distinct-prime terms, with no zero inputs.

Split each translated signed triangle at every knot and sign change.
The integrands are quadratic between knots. Floating point, not interval arithmetic.
"""
import math
import numpy as np


def prime_logs(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = False
    return np.log(np.flatnonzero(sieve).astype(float))


def integrate_square(x, y):
    a, b = y[..., :-1], y[..., 1:]
    return np.sum(np.diff(x) * (a*a + a*b + b*b)) / 3


def cell_cross(logs, n, h, d, direct=False, *, observe=None):
    # Work relative to the left endpoint for numerical stability.
    left = n*h
    u = logs[(logs > left-2*d) & (logs < left+h+2*d)]
    w = u*np.exp(-u/2)
    v = u-left
    c = math.cosh(d/4)**2
    zero = d*(4*c-2)/(4*c-1)
    knots = np.array([-2*d, -d, -zero, 0., zero, d, 2*d])
    def kernel(z):
        return np.maximum(0., 2*d-abs(z))/(4*d*d) - c*np.maximum(0., d-abs(z))/(d*d)
    x = np.clip(v[:, None]+knots, 0., h)
    diag = integrate_square(x, w[:, None]*kernel(x-v[:, None]))/h
    grid = np.unique(np.r_[0., x.ravel(), h])
    # Each affine piece needs just two prefix sums, regardless of the number of pairs.
    W = np.r_[0., np.cumsum(w)]
    V = np.r_[0., np.cumsum(v*w)]
    pos = np.zeros_like(grid)
    neg = np.zeros_like(grid)
    for l, r in zip(knots[:-1], knots[1:]):
        slope = (kernel(r)-kernel(l))/(r-l)
        lo = np.searchsorted(v, grid-r)
        hi = np.searchsorted(v, grid-l)
        total = ((kernel(l)+slope*(grid-l))*(W[hi]-W[lo]) - slope*(V[hi]-V[lo]))
        if kernel((l+r)/2) > 0:
            pos += total
        else:
            neg -= total
    energy = integrate_square(grid, pos-neg)/h
    # Independently assemble the three fine-scale sums on the same grid.
    def fine(t):
        a, b, e = (np.searchsorted(v, t+shift) for shift in (-d, 0., d))
        return ((d-t)*(W[b]-W[a]) + (V[b]-V[a])
                + (d+t)*(W[e]-W[b]) - (V[e]-V[b])) / (d*d)
    residual = fine(grid+d) + fine(grid-d) - (4*c-2)*fine(grid)
    assert np.isclose(integrate_square(grid, residual)/h, 16*energy,
                      atol=2e-8, rtol=1e-8)
    if observe is not None:
        observe(grid/h, residual)
    like = (integrate_square(grid, pos)+integrate_square(grid, neg))/h - diag
    opposite = (integrate_square(grid, pos-neg)-integrate_square(grid, pos+neg))/(2*h)
    assert np.isclose(diag+like+opposite, energy, atol=2e-8, rtol=1e-9)
    if direct:
        # Independent all-pairs integration at two Gauss points per interval.
        mid = (grid[1:]+grid[:-1])/2
        dx = np.diff(grid)
        gram = np.zeros((len(u), len(u)))
        for sign in (-1,1):
            t = mid+sign*dx/(2*math.sqrt(3))
            A = w[:, None]*kernel(t-v[:, None])
            gram += (A*(dx/(2*h))) @ A.T
        assert np.isclose(np.trace(gram), diag, atol=1e-9)
        np.fill_diagonal(gram, 0.)
        assert np.isclose(np.sum(gram), like+opposite, atol=1e-9)
    return len(u), diag, like, opposite, like+opposite, energy


if __name__ == '__main__':
    h = 1/math.pi
    d = h/2
    cells = [6,16,28,36,44]
    logs = prime_logs(math.ceil(math.exp(h*(max(cells)+2))))
    print('cell  primes   diagonal   like-sign   opposite-sign   net-cross   energy')
    rows = [cell_cross(logs,n,h,d,direct=n<=16) for n in range(max(cells)+1)]
    for n in cells:
        k,*values = rows[n]
        print(n, k, *(f'{a:.7f}' for a in values))
    print('Positive cross terms:', [n for n,row in enumerate(rows) if row[-2] > 1e-9])
    print('Within 1e-9 of zero:', [n for n,row in enumerate(rows) if abs(row[-2]) <= 1e-9])
    # Isolate three close pairs at widely separated heights.
    subset = np.log(np.array([101., 103., 10007., 10009., 1000003., 1000033.]))
    assert np.isin(subset, logs).all()
    print('Positive cells for the six-prime subset:',
          [n for n in range(45) if cell_cross(subset, n, h, d, direct=True)[-2] > 1e-9])
