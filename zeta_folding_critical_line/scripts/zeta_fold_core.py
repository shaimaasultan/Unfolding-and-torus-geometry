"""Core functions: the unfolding/folding description of the Riemann zeta function.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; research content CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

The dictionary used throughout (see REPORT.md, Section 2):

  folding model (Soltan)                    zeta function
  -------------------------------------     -----------------------------------------
  column A, phase q = A*h, exp(-i q)        A_n = ln n, phase q_n = t ln n, n^{-it}
  radius rho (attenuation)                  rho_n = exp(-x A_n) = n^{-x},  s = x + i t
  logarithmic phase h(S) = S ln(S)/pi       Riemann-Siegel theta(t) = pi^2 e h(t/(2 pi e)) - pi/8 + O(1/t)
  fold (Section 17.3): zeta -> -zeta        fold s -> 1 - s   (xi(1-s) = xi(s))
  conjugation fold (real lattice)           s -> conj(s)      (xi(conj s) = conj xi(s))
  fixed circle where Y = wp' is real        fixed line x = 1/2 where xi is real
  zero at x = Re Y = 0 (half-period)        zero of the unfolded value Z(t) = e^{i theta} zeta(1/2+it)
"""
import numpy as np
import mpmath as mp

TWO_PI = 2*np.pi


# ---------------------------------------------------------------- the folding phase
def h_soltan(S):
    """Soltan's logarithmic folding phase h(S) = S ln(S)/pi."""
    return S*np.log(S)/np.pi


def theta_np(t):
    """Riemann-Siegel theta (asymptotic series, accurate to ~1e-12 for t >= 10)."""
    t = np.asarray(t, float)
    return t/2*np.log(t/TWO_PI) - t/2 - np.pi/8 + 1/(48*t) + 7/(5760*t**3)


def theta_from_h(t):
    """Leading folding-phase form of theta: pi^2 e h(t/(2 pi e)) - pi/8."""
    S = np.asarray(t, float)/(TWO_PI*np.e)
    return np.pi**2*np.e*h_soltan(S) - np.pi/8


# ---------------------------------------------------------------- unfolded value Z(t)
def Z_np(t):
    """Hardy Z(t) = e^{i theta} zeta(1/2+it) by the Riemann-Siegel formula (C0 term).

    Fast vectorised scan function for t >= 10; every sign change it finds is
    re-checked with mpmath.siegelz before it is counted.
    """
    t = np.asarray(t, float)
    a = np.sqrt(t/TWO_PI)
    N = np.floor(a).astype(int)
    p = a - N
    th = theta_np(t)
    out = np.zeros_like(t)
    for n in range(1, int(N.max()) + 1):
        m = N >= n
        out[m] += 2*np.cos(th[m] - t[m]*np.log(n))/np.sqrt(n)
    C0 = np.cos(TWO_PI*(p*p - p - 1/16))/np.cos(TWO_PI*p)
    return out + (-1.0)**(N - 1)*a**-0.5*C0


# ---------------------------------------------------------------- completed function
def xi(s):
    """Riemann xi(s) = s(s-1)/2 pi^{-s/2} Gamma(s/2) zeta(s): xi(1-s)=xi(s)."""
    s = mp.mpc(s)
    return s*(s - 1)/2*mp.power(mp.pi, -s/2)*mp.gamma(s/2)*mp.zeta(s)


def Xi(t):
    """Xi(t) = xi(1/2+it), real for real t (value on the fold line)."""
    t = mp.mpf(t)
    return -(t*t + mp.mpf(1)/4)/2*mp.power(mp.pi, -mp.mpf(1)/4) \
        * abs(mp.gamma(mp.mpf(1)/4 + 1j*t/2))*mp.siegelz(t)


def dlog_xi(s):
    """xi'/xi(s) = 1/s + 1/(s-1) - ln(pi)/2 + psi(s/2)/2 + zeta'/zeta(s)."""
    s = mp.mpc(s)
    return 1/s + 1/(s - 1) - mp.log(mp.pi)/2 + mp.digamma(s/2)/2 \
        + mp.zeta(s, derivative=1)/mp.zeta(s)


def chi(s):
    """Folding factor in zeta(s) = chi(s) zeta(1-s)."""
    s = mp.mpc(s)
    return mp.power(2, s)*mp.power(mp.pi, s - 1)*mp.sin(mp.pi*s/2)*mp.gamma(1 - s)


def log_abs_chi_np(sig, t):
    """log|chi(sig+it)| from Stirling (accurate for t >= 10), vectorised."""
    sig = np.asarray(sig, float); t = np.asarray(t, float)
    z = (1 - sig - 1j*t)/2          # chi = pi^{s-1/2} Gamma((1-s)/2)/Gamma(s/2)
    w = (sig + 1j*t)/2

    def lg(z):                      # Stirling log Gamma
        return (z - .5)*np.log(z) - z + .5*np.log(TWO_PI) + 1/(12*z) - 1/(360*z**3)
    return (sig - .5)*np.log(np.pi) + np.real(lg(z) - lg(w))


# ---------------------------------------------------------------- fold curvature
def log_g_dd(t):
    """Second t-derivative of log g, where Xi(t) = -g(t) Z(t), g > 0.

    g = (t^2+1/4)/2 pi^{-1/4} |Gamma(1/4+it/2)|.
    (log g)'' = (1/2 - 2t^2)/(t^2+1/4)^2 - Re psi'(1/4+it/2)/4.
    """
    t = np.asarray(t, float)
    z = .25 + .5j*t
    # trigamma asymptotic, valid for |z| >= 5 (t >= 10)
    tri = 1/z + 1/(2*z**2) + 1/(6*z**3) - 1/(30*z**5) + 1/(42*z**7) - 1/(30*z**9)
    return (.5 - 2*t*t)/(t*t + .25)**2 - np.real(tri)/4


def fold_curvature_mp(t):
    """kappa(t) = d^2/dx^2 log|xi(x+it)| at x = 1/2  =  -(log|Xi|)''(t)  (exact, mpmath)."""
    return -mp.diff(lambda u: mp.log(abs(Xi(u))), t, 2)


# ---------------------------------------------------------------- Level-N folding
def partial_sum(s, N):
    """A_N(s) = sum_{n<=N} n^{-s}: the first N folding circles."""
    n = np.arange(1, N + 1)
    return np.sum(np.exp(-np.outer(np.atleast_1d(s), np.log(n))), axis=1)


def attribution():
    return dict(author='Shaimaa Said Soltan',
                ai_assistance='Claude (Anthropic): calculations, code and document preparation',
                license='code MIT; research content CC BY 4.0',
                citation='Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub. '
                         'https://github.com/shaimaasultan/Unfolding-and-torus-geometry')
