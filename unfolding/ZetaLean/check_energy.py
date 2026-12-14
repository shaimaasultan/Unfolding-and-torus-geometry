"""Finite diagnostic for the triangular explicit formula at a = pi/2.

The arithmetic samples use only prime powers. Critical-line zeros enter solely
in the separate truncated comparison. The output is not a certified bound.
"""
import math
import mpmath as mp
import numpy as np


def prime_powers(limit):
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = False
    lam = np.zeros(limit + 1)
    for p in np.flatnonzero(prime):
        k = int(p)
        while k <= limit:
            lam[k] = math.log(p)
            k *= int(p)
    indices = np.flatnonzero(lam)
    return np.log(indices), lam[indices] / np.sqrt(indices)


def arithmetic(t, h, logs, weights):
    assert np.min(t) > h
    main = np.exp(t / 2) * (math.sinh(h / 4) / (h / 4))**2
    primes = np.empty_like(t)
    for j, x in enumerate(t):
        lo, hi = np.searchsorted(logs, [x-h, x+h])
        primes[j] = np.dot(weights[lo:hi], h - np.abs(logs[lo:hi] - x)) / h**2
    # exp(-u*t) W_h(u) written with nonpositive exponents for stability.
    u = 2 * np.arange(1, 41)[:, None] + 0.5
    tail = (np.exp(-u * (t-h)) * (np.expm1(-u*h) / (u*h))**2).sum(axis=0)
    return main, primes, tail


def rms(x):
    return np.sqrt(np.mean(x*x))


if __name__ == "__main__":
    h = 1 / math.pi
    cells = [6, 16, 28, 36]
    logs, weights = prime_powers(math.ceil(math.exp(h * (max(cells) + 2))))
    mp.mp.dps = 20
    gamma = np.array([float(mp.zetazero(k).imag) for k in range(1, 101)])
    coeff = 2 * np.sinc(h * gamma / (2 * math.pi))**2
    print("n    rms(main)   rms(primes)   energy     rms(error25)  rms(error100)  grid change")
    for n in cells:
        def sample(size):
            t = h * (n + (np.arange(size) + 0.5) / size)
            main, primes, tail = arithmetic(t, h, logs, weights)
            return t, main, primes, main - primes - tail
        t, main, primes, signal = sample(1024)
        modes = coeff[:, None] * np.cos(gamma[:, None] * t)
        e = rms(signal)**2
        print(f"{n:2}  {rms(main):11.6f}  {rms(primes):11.6f}  {e:10.6f}  "
              f"{rms(signal-modes[:25].sum(axis=0)):12.6f}  "
              f"{rms(signal-modes.sum(axis=0)):13.6f}  {abs(e-rms(sample(512)[3])**2):.2e}")
