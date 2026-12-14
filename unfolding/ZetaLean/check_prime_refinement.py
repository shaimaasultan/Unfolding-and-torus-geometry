"""Prime-only diagnostic for fixed widths. No zeta zeros enter these sums."""
from math import cosh, exp, pi, sinh
import numpy as np
from check_energy import prime_powers


def average(f, m, d, t):
    return sum((m - abs(k)) * f(t + k*d) for k in range(1-m, m)) / (m*m)


def run(samples=512):
    h = 1/pi
    cells = (6, 16, 28, 36)
    limit = int(exp((max(cells)+2)*h)) + 1
    logs, weights = prime_powers(limit)
    # At k = p^j the stored weight is log(p)/sqrt(k).
    # Its ratio to log(k)/sqrt(k) is 1/j, separating j=1 from j>=2.
    keep = weights > 0.75 * logs * np.exp(-logs/2)
    logs, weights = logs[keep], weights[keep]

    def primes(d, x):
        # Recenter the sums on each sample to limit cancellation.
        y = np.empty_like(x)
        for i, t in enumerate(x):
            lo, hi = np.searchsorted(logs, [t-d, t+d])
            y[i] = np.sum(weights[lo:hi]*(d-np.abs(t-logs[lo:hi]))) / d**2
        return y

    print("cell  max direct-six  max two-three   contrast energy   reconstruction")
    d = h/6
    c = cosh(h/8)**2
    for n in cells:
        t = h * (n + (np.arange(samples)+0.5)/samples)
        p = primes(h, t)
        fine = lambda u: primes(d, u)
        direct = average(fine, 6, d, t)
        nested = average(lambda u: average(fine, 3, d, u), 2, 3*d, t)
        contrast = p - c * primes(h/2, t)
        def error(u):
            return (sinh(h/8)/(h/8))**2*np.exp(u/2) - primes(h/2, u)
        rebuilt = c*error(t) - average(error, 2, h/2, t)
        a, b, r = [np.max(np.abs(v)) for v in (p-direct, p-nested, contrast-rebuilt)]
        assert max(a,b,r) < 1e-9
        print(f"{n:4}  {a:14.3e}  {b:13.3e}  {np.mean(contrast**2):16.9f}  {r:15.3e}")


if __name__ == "__main__":
    run()
