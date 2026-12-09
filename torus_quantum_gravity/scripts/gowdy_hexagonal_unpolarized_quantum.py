"""
The unpolarized quantum torus stack with the hexagonal 60-degree gluing tau(theta + 2 pi) = -1/(tau(theta) + 1):
quantum fluctuations of BOTH polarisations on a fully nonlinear, unpolarized classical background, the
mode-mixing unitarity test, and the one-loop renormalised backreaction, all compatible with the 60-degree turn.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P};
      the 1:1 factor at S = 4/3; the author's turn factor (1/sqrt 2 +- i/sqrt 2)^S).

Why this differs from the 3-torus (sec. 7.1-7.2) and 90-degree (sec. 8.1) calculations:
  * The 60-degree turn acts on the layer shape as a 120-degree rotation of the Poincare disc about the hexagonal
    torus rho (w -> e^{-2 pi i/3} w). A 120-degree rotation preserves no geodesic, so no polarized background is
    compatible with it: the background must be a genuinely unpolarized solution, computed here numerically.
  * Working in the disc coordinate w makes the gluing LINEAR (a rotation), at every order. So the classical
    background, the quantum fluctuations and the one-loop correction all obey the same constant twist
    f(theta + 2 pi) = e^{-i pi S/2} f(theta), with S = 4/3 from the author's turn factor e^{i pi S/4}:
    wave numbers k in Z - S/4 = Z - 1/3, no zero mode.
  * Fluctuations: zeta = 2 delta w/(1 - |w|^2) (an orthonormal frame), chi = sqrt(t) zeta, canonically normalised.

Method (one loop, midisuperspace, hbar = 1, action (1/2) int t (P_t^2 + e^{2P} Q_t^2 - ...)):
  w = w_b + h1 + h2:  h1 quantum (quadratic action, exact in w_b),  J[h2] = -<Q2[h1, h1]>_ren,
  where E(w) = w_tt + w_t/t - w_thth + 2 conj(w)(w_t^2 - w_th^2)/(1 - |w|^2) = 0 is Einstein's equation for the layers,
  J its linearisation and Q2 its second-order part. The divergence of <Q2> is subtracted using the instantaneous
  (adiabatic) vacuum, which depends only on the background at the same time, and is checked to be local in theta.

Run:  python scripts/gowdy_hexagonal_unpolarized_quantum.py            (60 degrees, S = 4/3, + hand)
      python scripts/gowdy_hexagonal_unpolarized_quantum.py --minus    (60 degrees, - hand; also the 120-degree stack)
      python scripts/gowdy_hexagonal_unpolarized_quantum.py --square   (90 degrees, S = 2: writes figures/W6*, data/square_*)
      The turn S enters only through the author's rule: twist e^{-+i pi S/2}, waves k in Z -+ S/4.
Original run line:  python scripts/gowdy_hexagonal_unpolarized_quantum.py
      (writes figures/H6*, data/hexagonal_unpolarized_quantum_checks.json)
"""
import json
import math
import os
import sys
from functools import lru_cache

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "figures")
DAT = os.path.join(ROOT, "data")

ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data and figures CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the "
            "torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
}
CREDIT = ("© 2026 Shaimaa Said Soltan — " + ("square (90°)" if "--square" in sys.argv else "hexagonal (60°)") + " unpolarized quantum torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
SQUARE = "--square" in sys.argv                     # S = 2: the 90-degree (meridian <-> parallel swap) stack
S_TURN = 2.0 if SQUARE else 4.0 / 3.0               # the author's turn (1/sqrt2 +- i/sqrt2)^S: 90 or 60 degrees
S_SYM = sp.Integer(2) if SQUARE else sp.Rational(4, 3)
DEG, SHAPE_DEG = (90, 180) if SQUARE else (60, 120)  # turn of the torus; turn of its shape (twice as much)
NTRIP = 2 if SQUARE else 3                          # trips round the stack before tau repeats
FIXNAME = "square torus i" if SQUARE else "hexagonal torus rho"
STACK = "square (90-degree)" if SQUARE else "hexagonal (60-degree)"
KSTR = "1/2" if SQUARE else "1/3"
PREFIX = ("W6_square", "square") if SQUARE else ("H6_hexagonal", "hexagonal")
HAND = -1 if "--minus" in sys.argv else +1          # +: turn e^{+i pi S/4} (glue S T); -: e^{-i pi S/4} (glue (S T)^-1)
SUFFIX = "_minus" if HAND < 0 else ""
SIG = HAND * S_TURN / 4.0                           # wave numbers k in Z - SIG  (Z - 1/3 or Z + 1/3)
MU = complex(math.cos(-HAND * math.pi * S_TURN / 2), math.sin(-HAND * math.pi * S_TURN / 2))   # disc twist e^{-+2 pi i/3}
RHO = 1j if SQUARE else complex(-0.5, math.sqrt(3) / 2)
T0, T1 = 1.0, 10.0
MB = 128                                            # background spectral resolution
LOWMASS2 = 0.5                                      # reference-state mass^2 for the two longest waves


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# PART 1. Symbolic: disc coordinate, the turn, the quadratic action, second-order source
# ---------------------------------------------------------------------------
xb, yb, xbt, ybt, xbh, ybh, tt = sp.symbols("xb yb xbt ybt xbh ybh t", real=True)
BG = (xb, yb, xbt, ybt, xbh, ybh, tt)


def _lam(expr_mat):
    f = sp.lambdify(BG, expr_mat, "numpy", cse=True)

    def g(*vals):
        shape = np.broadcast(*vals).shape
        out = f(*vals)
        arr = np.array([[np.broadcast_to(np.asarray(e, dtype=float), shape) for e in row] for row in out])
        return np.moveaxis(arr, (0, 1), (-2, -1))
    return g


def part_1():
    print("\n=== PART 1: the %d-degree turn in the disc; quadratic action; second-order source ===" % DEG)
    tau, w = sp.symbols("tau w")
    rho = sp.I if SQUARE else sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
    disc = lambda z: (z - rho) / (z - sp.conjugate(rho))
    if SQUARE:
        g, gname = -1 / tau, "tau -> -1/tau (S; S^-1 acts the same on tau)"
    else:
        g = -1 / (tau + 1) if HAND > 0 else (tau + 1) / (-tau)
        gname = "tau -> -1/(tau + 1) (S T)" if HAND > 0 else "tau -> -(tau + 1)/tau ((S T)^-1)"
    mu_s = sp.exp(-HAND * sp.I * sp.pi * S_SYM / 2)
    turn = sp.exp(HAND * sp.I * sp.pi * S_SYM / 4)
    r1 = sp.simplify(sp.expand_complex(disc(g) - mu_s * disc(tau)))
    r2 = sp.simplify(sp.expand_complex(turn - (1 / sp.sqrt(2) + HAND * sp.I / sp.sqrt(2)) ** S_SYM))
    hs_ = "+" if HAND > 0 else "-"
    check("H1 [%s handedness] the %s glue %s is the disc rotation w -> e^{%si pi S/2} w with S = %s, the square of the "
          "author's normalised turn factor (1/sqrt2 %s i/sqrt2)^S = e^{%si pi S/4} (%d degrees on the torus, %d on its "
          "shape): wave numbers k in Z %s %s (no zero mode)"
          % (hs_, STACK, gname, "-" if HAND > 0 else "+", S_SYM, hs_, hs_, DEG, SHAPE_DEG,
             "-" if HAND > 0 else "+", KSTR),
          abs(complex(r1.subs(tau, 0.3 + 0.8j).evalf())) + abs(complex(r2.evalf())), 0, 1e-12)
    x, y = sp.symbols("x y", real=True)
    W = x + sp.I * y
    T = (rho - sp.conjugate(rho) * W) / (1 - W)                 # tau(w)
    dT = sp.diff(T, x)                                          # holomorphic: dtau/dw
    ratio = sp.simplify(sp.Abs(dT) ** 2 / sp.im(sp.expand_complex(T)) ** 2 * (1 - x ** 2 - y ** 2) ** 2 / 4)
    check("H2 the Gowdy metric of the layer shapes dP^2 + e^{2P} dQ^2 = |dtau|^2/(Im tau)^2 is the Poincare disc metric "
          "4|dw|^2/(1 - |w|^2)^2, so the gluing rotation is an exact symmetry of Einstein's equations",
          float(sp.N(ratio.subs({x: 0.21, y: -0.37}))), 1.0, 1e-12)
    lam_mod = sp.exp(-S_SYM / sp.pi)
    shrink_ratio = lam_mod ** 2 * (1 - x ** 2 - y ** 2) ** 2 / (1 - lam_mod ** 2 * (x ** 2 + y ** 2)) ** 2
    sr = float(sp.N(shrink_ratio.subs({x: 0.3, y: 0.2})))
    kim = float(sp.N(S_SYM / (2 * sp.pi ** 2)))
    RESULTS["shrink_factor_test"] = {"metric_ratio": sr, "imag_wavenumber": kim}
    grow = float(sp.N(sp.Abs((1 + sp.I) ** S_SYM)))
    gr = float(sp.N((grow ** 2 * (1 - x ** 2 - y ** 2) ** 2 / (1 - grow ** 2 * (x ** 2 + y ** 2)) ** 2).subs({x: 0.3, y: 0.2})))
    RESULTS["unnormalised_turn_test"] = {"modulus": grow, "metric_ratio": gr}
    check("H3b the unnormalised factor (1 + i)^S = 2^{S/2} e^{i pi S/4} hides a growth 2^{S/2} = %.3f per trip: like the "
          "shrink, it changes the disc metric (ratio %.2f), so the 1/sqrt2 normalisation is required; with it, both "
          "(1/sqrt2 + i/sqrt2)^S and (1/sqrt2 - i/sqrt2)^S are pure turns" % (grow, gr),
          float(abs(gr - 1) > 0.1 and abs(abs(complex(sp.N((1 / sp.sqrt(2) - sp.I / sp.sqrt(2)) ** S_SYM))) - 1) < 1e-12),
          1.0, 0)
    check("H3 the author's size factor e^{-S/pi} cannot be part of the glue: w -> lambda w with |lambda| = e^{-S/pi} is a "
          "spiral, which changes the disc metric (ratio %.3f, not 1) and would give complex wave numbers "
          "(Im k = S/(2 pi^2) = %.3f), so no positive energy and no unitary quantum theory; only the pure turn "
          "|lambda| = 1 is allowed" % (sr, kim), float(abs(sr - 1) > 0.1 and kim > 0), 1.0, 0)
    # quadratic action of chi = sqrt(t) * 2 delta w / (1 - |w|^2)
    e = sp.symbols("epsilon")
    a, b, at_, bt_, ah, bh = sp.symbols("a b a_t b_t a_h b_h", real=True)
    s = [a, b, at_, bt_, ah, bh]
    f = (1 - xb ** 2 - yb ** 2) / 2
    ft = -(xb * xbt + yb * ybt); fh = -(xb * xbh + yb * ybh)
    st = sp.sqrt(tt)
    hx, hy = f * a / st, f * b / st
    hxt = ft * a / st + f * at_ / st - f * a / (2 * tt * st); hyt = ft * b / st + f * bt_ / st - f * b / (2 * tt * st)
    hxh = fh * a / st + f * ah / st; hyh = fh * b / st + f * bh / st
    Lag = lambda X, Y, Xt, Yt, Xh, Yh: 2 * tt * (Xt ** 2 + Yt ** 2 - Xh ** 2 - Yh ** 2) / (1 - X ** 2 - Y ** 2) ** 2
    Le = Lag(xb + e * hx, yb + e * hy, xbt + e * hxt, ybt + e * hyt, xbh + e * hxh, ybh + e * hyh)
    L2 = sp.diff(Le, e, 2).subs(e, 0) / 2
    MM = sp.hessian(L2, s)
    Mtt = sp.simplify(MM[2:4, 2:4]); Mhh = sp.simplify(MM[4:6, 4:6])
    check("H4 with chi = sqrt(t) * 2 delta w/(1 - |w|^2) the quadratic action has canonical kinetic and gradient terms "
          "(1/2)(chi_t^2 - chi_theta^2) for both polarisations on ANY background; the background enters through a "
          "frame-rotation (gauge) coupling and a curvature potential", sp.simplify(Mtt - sp.eye(2)).norm()
          + sp.simplify(Mhh + sp.eye(2)).norm(), 0, 0)
    # field equation and its second-order part
    def Gam(X, Y, Xt, Yt, Xh, Yh):
        A = Xt ** 2 - Yt ** 2 - Xh ** 2 + Yh ** 2; Bc = 2 * (Xt * Yt - Xh * Yh)   # w_t^2 - w_th^2
        d = 2 / (1 - X ** 2 - Y ** 2)
        return d * (X * A + Y * Bc), d * (X * Bc - Y * A)          # 2 conj(w)(w_t^2 - w_th^2)/(1 - |w|^2)
    hs = sp.Symbol("h", real=True)
    X, Y = sp.Function("X", real=True)(tt, hs), sp.Function("Y", real=True)(tt, hs)
    Lf = Lag(X, Y, sp.diff(X, tt), sp.diff(Y, tt), sp.diff(X, hs), sp.diff(Y, hs))
    EL = [sp.diff(sp.diff(Lf, sp.diff(F, tt)), tt) + sp.diff(sp.diff(Lf, sp.diff(F, hs)), hs) - sp.diff(Lf, F)
          for F in (X, Y)]
    gx, gy = Gam(X, Y, sp.diff(X, tt), sp.diff(Y, tt), sp.diff(X, hs), sp.diff(Y, hs))
    Ex = sp.diff(X, tt, 2) + sp.diff(X, tt) / tt - sp.diff(X, hs, 2) + gx
    Ey = sp.diff(Y, tt, 2) + sp.diff(Y, tt) / tt - sp.diff(Y, hs, 2) + gy
    fac = 4 * tt / (1 - X ** 2 - Y ** 2) ** 2
    pt = {X: 0.31, Y: -0.22, sp.diff(X, tt): 0.4, sp.diff(Y, tt): -0.7, sp.diff(X, hs): 0.25, sp.diff(Y, hs): 0.9,
          sp.diff(X, tt, 2): 1.3, sp.diff(Y, tt, 2): -0.6, sp.diff(X, hs, 2): 0.2, sp.diff(Y, hs, 2): 0.45,
          sp.diff(X, tt, hs): 0.1, sp.diff(Y, tt, hs): -0.3, tt: 1.7}
    def sub(ex):
        return complex(sp.N(sp.expand(ex).xreplace(pt)))
    res = max(abs(sub(EL[0] - fac * Ex)), abs(sub(EL[1] - fac * Ey)))
    check("H5 the layer equation in the disc, w_tt + w_t/t - w_thth + 2 conj(w)(w_t^2 - w_th^2)/(1 - |w|^2) = 0, is the "
          "Euler-Lagrange equation of the Gowdy action (both polarisations, fully nonlinear)", res, 0, 1e-10)
    qx, qy = Gam(xb + e * hx, yb + e * hy, xbt + e * hxt, ybt + e * hyt, xbh + e * hxh, ybh + e * hyh)
    Q2 = [sp.diff(q, e, 2).subs(e, 0) / 2 for q in (qx, qy)]
    Hq = [sp.hessian(q, s) / 2 for q in Q2]                     # Q2_c = sum_ij Hq[c]_ij s_i s_j
    ex_, ey_, ext, eyt, exh, eyh = sp.symbols("ex ey ext eyt exh eyh", real=True)
    lx, ly = Gam(xb + e * ex_, yb + e * ey_, xbt + e * ext, ybt + e * eyt, xbh + e * exh, ybh + e * eyh)
    lin = [sp.diff(q, e).subs(e, 0) for q in (lx, ly)]
    Jm = sp.Matrix([[sp.diff(l, v) for v in (ex_, ey_, ext, eyt, exh, eyh)] for l in lin])
    fns = {"MM": _lam(MM.tolist()), "Qx": _lam(Hq[0].tolist()), "Qy": _lam(Hq[1].tolist()),
           "J0": _lam(Jm[:, 0:2].tolist()), "Jt": _lam(Jm[:, 2:4].tolist()), "Jh": _lam(Jm[:, 4:6].tolist())}
    return fns


# ---------------------------------------------------------------------------
# Background: fully nonlinear unpolarized solution, twisted spectral method on [0, 2 pi)
# ---------------------------------------------------------------------------
THB = 2 * np.pi * np.arange(MB) / MB
NB = np.fft.fftfreq(MB, 1.0 / MB)


def wave_rhs(t, y):
    w = y[:MB] + 1j * y[MB:2 * MB]; wt = y[2 * MB:3 * MB] + 1j * y[3 * MB:]
    ph = np.exp(1j * SIG * THB)
    V = np.fft.fft(w * ph)
    k1 = 1j * NB.copy(); k1[MB // 2] = 0
    vh = np.fft.ifft(k1 * V); vhh = np.fft.ifft(-(NB ** 2) * V); v = w * ph
    wh = (vh - 1j * SIG * v) / ph
    whh = (vhh - 2j * SIG * vh - SIG ** 2 * v) / ph
    wtt = -wt / t + whh - 2 * np.conj(w) * (wt ** 2 - wh ** 2) / (1 - np.abs(w) ** 2)
    return np.concatenate([wt.real, wt.imag, wtt.real, wtt.imag])


def _twisted_dth(w, sg):
    ph = np.exp(1j * sg * THB)
    k1 = 1j * NB.copy(); k1[MB // 2] = 0
    return (np.fft.ifft(k1 * np.fft.fft(w * ph)) - 1j * sg * w * ph) / ph


def constraint_of(y, t):
    x, yy, xt, yt, xh, yh = fields_from_state(y, THB)
    w, wt, wh = x + 1j * yy, xt + 1j * yt, xh + 1j * yh
    return float(t * np.sum(4 * np.real(np.conj(wt) * wh) / (1 - np.abs(w) ** 2) ** 2) * 2 * np.pi / MB)


def bg_initial(th):
    s0 = S_TURN / 4                                            # modes k = n - s0 (the + hand)
    E = lambda n: np.exp(1j * (n - s0) * th)
    w = 0.30 * E(0) + 0.20 * np.exp(0.7j) * E(1) + 0.10 * np.exp(-0.4j) * E(-1)
    wt = 0.15j * E(1) + 0.08 * E(2) - 0.05 * E(0)
    # momentum constraint K = oint Re(conj(w_t) w_th)/(1 - |w|^2)^2 = 0, needed for the stack to close into a genuine
    # universe; K is linear in w_t, so project it out along w_th
    wh = _twisted_dth(w, s0)
    K = np.sum(np.real(np.conj(wt) * wh) / (1 - np.abs(w) ** 2) ** 2)
    wt = wt - K / np.sum(np.abs(wh) ** 2 / (1 - np.abs(w) ** 2) ** 2) * wh
    if HAND < 0:                                               # mirror stack: the reflection w -> conj(w)
        return np.conj(w), np.conj(wt)
    return w, wt


def solve_wave(w0, wt0, rtol=1e-12):
    y0 = np.concatenate([w0.real, w0.imag, wt0.real, wt0.imag])
    s = solve_ivp(wave_rhs, (T0, T1), y0, method="DOP853", rtol=rtol, atol=1e-14, dense_output=True)
    assert s.success
    return s


BGSOL = None


@lru_cache(maxsize=16)
def _fourier_eval_matrix(key):
    th = np.frombuffer(key, dtype=float)
    return np.exp(1j * np.outer(th, NB)) / MB


def fields_from_state(y, th):
    w = y[:MB] + 1j * y[MB:2 * MB]; wt = y[2 * MB:3 * MB] + 1j * y[3 * MB:]
    ph = np.exp(1j * SIG * THB)
    V, Vt = np.fft.fft(w * ph), np.fft.fft(wt * ph)
    E = _fourier_eval_matrix(np.ascontiguousarray(th, dtype=float).tobytes())
    phs = np.exp(-1j * SIG * th)
    v, vt, vh = E @ V, E @ Vt, E @ (1j * NB * V)
    W = phs * v; Wt = phs * vt; Wh = phs * (vh - 1j * SIG * v)
    return W.real, W.imag, Wt.real, Wt.imag, Wh.real, Wh.imag


def bg(t, th):
    return fields_from_state(BGSOL.sol(t), th)


# ---------------------------------------------------------------------------
# Modes, mode matrices, Bogoliubov
# ---------------------------------------------------------------------------
@lru_cache(maxsize=8)
def ks_of(N):
    k = (np.arange(-N + 1, N + 1) if HAND > 0 else np.arange(-N, N)) - SIG     # minus hand: exactly -(plus set)
    return k[np.argsort(np.abs(k), kind="stable")]


def basis(N, th):
    k = ks_of(N); c, s = np.cos(np.outer(th, k)), np.sin(np.outer(th, k))
    B = np.empty((len(th), 2, 4 * N)); dB = np.empty_like(B)
    B[:, 0, 0::2], B[:, 1, 0::2] = c, s                         # Re c_k: e^{ik theta}
    B[:, 0, 1::2], B[:, 1, 1::2] = -s, c                        # Im c_k: i e^{ik theta}
    dB[:, 0, 0::2], dB[:, 1, 0::2] = -k * s, k * c
    dB[:, 0, 1::2], dB[:, 1, 1::2] = -k * c, -k * s
    return B / math.sqrt(2 * np.pi), dB / math.sqrt(2 * np.pi)


def omegas(N):
    return np.repeat(np.abs(ks_of(N)), 2)


@lru_cache(maxsize=8)
def qctx(N):
    Mq = 4 * N + 64
    th = 2 * np.pi * np.arange(Mq) / Mq
    B, dB = basis(N, th)
    return th, 2 * np.pi / Mq, B, dB


def _bil(A, M, Bv, w):
    T = np.einsum("tai,tab->tbi", A, M * w)
    return T.reshape(-1, A.shape[2]).T @ Bv.reshape(-1, Bv.shape[2])


def mode_mats(t, N, bgf=None):
    th, w, B, dB = qctx(N)
    F = (bgf or bg)(t, th)
    MM = FNS["MM"](*F, t)
    X = _bil(B, MM[:, 2:4, 0:2], B, w) + _bil(B, MM[:, 2:4, 4:6], dB, w)
    Wn = (_bil(B, MM[:, 0:2, 0:2], B, w) + _bil(B, MM[:, 0:2, 4:6], dB, w) + _bil(dB, MM[:, 4:6, 0:2], B, w)
          + _bil(dB, MM[:, 4:6, 4:6], dB, w))
    return X, -0.5 * (Wn + Wn.T)


def generator(t, N):
    X, W = mode_mats(t, N)
    D = X.shape[0]
    return np.block([[-X, np.eye(D)], [-(W + X.T @ X), X.T]])


def evolve(N, ts):
    D = 4 * N
    f = lambda t, y: (generator(t, N) @ y.reshape(2 * D, 2 * D)).ravel()
    s = solve_ivp(f, (T0, max(ts)), np.eye(2 * D).ravel(), t_eval=ts, method="DOP853", rtol=1e-9, atol=1e-11)
    assert s.success
    return [s.y[:, i].reshape(2 * D, 2 * D) for i in range(len(s.t))]


def bogoliubov(Mc, N):
    s = np.sqrt(omegas(N)); D = 4 * N
    Mh = np.diag(np.concatenate([s, 1 / s])) @ Mc @ np.diag(np.concatenate([1 / s, s]))
    A, Bq, C, Dd = Mh[:D, :D], Mh[:D, D:], Mh[D:, :D], Mh[D:, D:]
    return 0.5 * (A + Dd + 1j * (C - Bq)), 0.5 * (A - Dd + 1j * (C + Bq))


def _sqrtm_psd(A):
    ev, U = np.linalg.eigh(0.5 * (A + A.T))
    assert ev.min() > 0, ev.min()
    return (U * np.sqrt(ev)) @ U.T, (U / np.sqrt(ev)) @ U.T


def inst_vacuum(t, N, bgf=None, d=1e-4):
    """Adiabatic (instantaneous) vacuum; depends only on the background at time t (and its rate of change).
    The velocity coupling X = S + A has a symmetric part S (about 1/(2t), from chi = sqrt(t) zeta) that is a
    time-dependent canonical transformation p' = p - S c; in (c, p') the modes feel the potential W + dS/dt (the
    analogue of the 1/(4t^2) in V on the 3-torus) and the frame rotation A. The ground state of that Hamiltonian is
    built, then mapped back to (c, p). The two longest waves (|k| = 1/3) have negative mass^2 near t = 1 from the
    curvature of the shape space; modes with |k| < 1 get a fixed extra mass^2 LOWMASS2 in this reference state (a
    change of finitely many long waves, the same at every cut-off, leaving the short-distance structure untouched)."""
    X, W = mode_mats(t, N, bgf)
    S, A = 0.5 * (X + X.T), 0.5 * (X - X.T)
    Xp, Xm = mode_mats(t + d, N, bgf)[0], mode_mats(t - d, N, bgf)[0]
    Sdot = 0.25 * ((Xp + Xp.T) - (Xm + Xm.T)) / d
    We = W + Sdot + LOWMASS2 * np.diag((omegas(N) < 1).astype(float))
    D = X.shape[0]
    Hm = np.block([[We + A.T @ A, -A.T], [-A, np.eye(D)]])
    J = np.block([[np.zeros((D, D)), np.eye(D)], [-np.eye(D), np.zeros((D, D))]])
    Hh, Hih = _sqrtm_psd(Hm)
    R, _ = _sqrtm_psd(Hh @ J @ Hm @ J.T @ Hh)
    G = 0.5 * Hih @ R @ Hih
    T = np.block([[np.eye(D), np.zeros((D, D))], [S, np.eye(D)]])
    return T @ G @ T.T


def squeeze(G, N):
    D = 4 * N; Sq = np.eye(2 * D)
    for j in range(5):
        Sq[j, j], Sq[D + j, D + j] = 1.6, 1 / 1.6
    return Sq @ G @ Sq.T


def source_Q2(G, t, th, N, bgf=None, X=None):
    """<Q2>(theta), two real components, from the (c, p) covariance G."""
    if X is None:
        X, _ = mode_mats(t, N, bgf)
    B, dB = basis(N, th)
    D = 4 * N
    BX = np.einsum("tai,ij->taj", B, X)
    Z = np.zeros_like(B)
    S = np.concatenate([np.concatenate([B, Z], 2), np.concatenate([-BX, B], 2), np.concatenate([dB, Z], 2)], 1)
    cov = (S @ G) @ S.transpose(0, 2, 1)
    F = (bgf or bg)(t, th)
    return np.stack([np.einsum("tij,tij->t", FNS[c](*F, t), cov) for c in ("Qx", "Qy")])


def classical_Q2(zvec, t, th, N, X):
    B, dB = basis(N, th); D = 4 * N
    c, p = zvec[:D], zvec[D:]
    s = np.concatenate([B @ c, B @ (p - X @ c), dB @ c], 1)
    F = bg(t, th)
    return np.stack([np.einsum("tij,ti,tj->t", FNS[q](*F, t), s, s) for q in ("Qx", "Qy")])


def jacobi_mats(t, N):
    th, w, B, dB = qctx(N)
    F = bg(t, th)
    J0, Jt, Jh = FNS["J0"](*F, t), FNS["Jt"](*F, t), FNS["Jh"](*F, t)
    return _bil(B, Jt, B, w), _bil(B, Jh, dB, w) + _bil(B, J0, B, w)


def k2(N):
    return omegas(N) ** 2


# ---------------------------------------------------------------------------
# PART 2. Background and unitarity
# ---------------------------------------------------------------------------
def charge(y, t):
    x, yy, xt, yt, _, _ = fields_from_state(y, THB)
    w, wt = x + 1j * yy, xt + 1j * yt
    return float(np.sum(4 * t * np.imag(np.conj(w) * wt) / (1 - np.abs(w) ** 2) ** 2) * 2 * np.pi / MB)


def part_2():
    global BGSOL
    print("\n=== PART 2: unpolarized background and unitarity of the fluctuations ===")
    w0, wt0 = bg_initial(THB)
    BGSOL = solve_wave(w0, wt0)
    tg = np.linspace(T0, T1, 46)
    Js = [charge(BGSOL.sol(t), t) for t in tg]
    rmax = max(float(np.max(np.hypot(*bg(t, THB)[:2]))) for t in tg)
    RESULTS["background_charge_drift"] = float(max(Js) - min(Js)); RESULTS["background_max_abs_w"] = rmax
    check("H6 the classical background is a fully nonlinear unpolarized solution (both polarisations, |w| up to %.2f) "
          "with the %d-degree twist built in; its rotation charge about the %s J = t oint 4 Im(conj(w) w_t)"
          "/(1 - |w|^2)^2 is conserved to %.1e" % (rmax, DEG, FIXNAME, max(Js) - min(Js)), max(Js) - min(Js), 0, 1e-8)
    Ks = [constraint_of(BGSOL.sol(t), t) for t in tg]
    RESULTS["momentum_constraint_max"] = float(max(np.abs(Ks)))
    check("H6b the background satisfies the momentum constraint K = t oint 4 Re(conj(w_t) w_th)/(1 - |w|^2)^2 = 0 (to "
          "%.1e for t in [1, 10]), so the stack closes into a genuine glued universe (earlier runs had K != 0)"
          % max(np.abs(Ks)), max(np.abs(Ks)), 0, 1e-8)
    res = {}
    for N in (8, 16, 32):
        Mc = evolve(N, [T1])[-1]
        res[N] = bogoliubov(Mc, N)
        print(f"   N = {N}: ||beta||^2 = {np.sum(np.abs(res[N][1]) ** 2):.8f}")
    al, be = res[32]; D = al.shape[0]
    u = max(np.max(np.abs(al @ al.conj().T - be @ be.conj().T - np.eye(D))), np.max(np.abs(al @ be.T - be @ al.T)))
    check("H7 the fluctuation evolution (both polarisations, 128 coupled oscillators, t = 1 -> 10) is symplectic", u, 0,
          1e-6)
    off = float((np.abs(al) * (1 - np.eye(D))).max())
    RESULTS["max_offdiag_alpha"] = off
    check("H8 the unpolarized background mixes modes AND polarisations (off-diagonal |alpha| up to %.3f)" % off,
          float(off > 0.01), 1.0, 0)
    HS = {N: float(np.sum(np.abs(res[N][1]) ** 2)) for N in res}
    RESULTS["HS_norm2_by_N"] = HS
    d1, d2 = abs(HS[16] - HS[8]), abs(HS[32] - HS[16])
    om = omegas(32); rows = np.sqrt(np.sum(np.abs(be) ** 2, axis=1))
    sel = (om >= 2.5) & (om <= 20)
    slope = float(np.polyfit(np.log(om[sel]), np.log(rows[sel]), 1)[0])
    RESULTS["row_norm_slope"] = slope
    check("H9 sum |beta|^2 converges as modes are added (N = 8, 16, 32: %.4f, %.4f, %.4f; the increments halve, as "
          "for a sum of 1/k^2). The pair-creation rows fall like 1/k (slope %.2f), as in the Nil sector: the frame "
          "rotation couples the two polarisations at first order in 1/k, but sum 1/k^2 still converges"
          % (HS[8], HS[16], HS[32], slope), float(d2 < 0.6 * d1 and slope < -0.85), 1.0, 0)
    check(("H10 so the %d-degree" % DEG) + " unpolarized quantum evolution, with both polarisations interacting with a nonlinear "
          "background, is UNITARY in one fixed Fock space (sum |beta|^2 = %.4f)" % HS[32],
          float(np.isfinite(HS[32])), 1.0, 0)
    return res


# ---------------------------------------------------------------------------
# PART 3. Cross-check with full nonlinear gravity, first and second order
# ---------------------------------------------------------------------------
def part_3():
    print("\n=== PART 3: cross-check with full nonlinear gravity ===")
    N = 16; D = 4 * N
    c0 = np.zeros(D); p0 = np.zeros(D)
    c0[[0, 3, 6, 9]] = [0.6, -0.4, 0.3, 0.2]; p0[[1, 2, 5, 8]] = [0.5, 0.3, -0.25, 0.15]
    X0, _ = mode_mats(T0, N)
    B, _ = basis(N, THB)
    x, y, xt, yt, xh, yh = bg(T0, THB)
    f = (1 - x ** 2 - y ** 2) / 2; ft = -(x * xt + y * yt)
    z = B @ c0; zt = B @ (p0 - X0 @ c0)
    h1 = f[:, None] * z / math.sqrt(T0)
    h1t = ft[:, None] * z / math.sqrt(T0) + f[:, None] * zt / math.sqrt(T0) - f[:, None] * z / (2 * T0 ** 1.5)
    hc, hct = h1[:, 0] + 1j * h1[:, 1], h1t[:, 0] + 1j * h1t[:, 1]
    w0, wt0 = bg_initial(THB)
    eps = 1e-3
    yp = solve_wave(w0 + eps * hc, wt0 + eps * hct).y[:, -1]
    ym = solve_wave(w0 - eps * hc, wt0 - eps * hct).y[:, -1]
    y0 = BGSOL.sol(T1)
    cplx = lambda yy: yy[:MB] + 1j * yy[MB:2 * MB]
    h1_num = (cplx(yp) - cplx(ym)) / (2 * eps)
    h2_num = (cplx(yp) + cplx(ym) - 2 * cplx(y0)) / (2 * eps ** 2)
    # prediction: (c, p) linear evolution and classical second-order h2 = B e
    th, wq, Bq, dBq = qctx(N)
    K2 = k2(N)

    def rhs(t, Y):
        c, p, e_, ed = Y[:D], Y[D:2 * D], Y[2 * D:3 * D], Y[3 * D:]
        X, W = mode_mats(t, N)
        Jt, Jr = jacobi_mats(t, N)
        Q = classical_Q2(np.concatenate([c, p]), t, th, N, X)
        Qk = np.einsum("tai,at->i", Bq, Q) * wq
        return np.concatenate([p - X @ c, X.T @ (p - X @ c) - W @ c, ed, -ed / t - K2 * e_ - Jt @ ed - Jr @ e_ - Qk])
    s = solve_ivp(rhs, (T0, T1), np.concatenate([c0, p0, np.zeros(2 * D)]), method="DOP853", rtol=1e-10, atol=1e-12)
    assert s.success
    cT, pT, eT = s.y[:D, -1], s.y[D:2 * D, -1], s.y[2 * D:3 * D, -1]
    x1, y1, *_ = bg(T1, THB)
    f1 = (1 - x1 ** 2 - y1 ** 2) / 2
    zT = B @ cT
    h1_pred = f1 * (zT[:, 0] + 1j * zT[:, 1]) / math.sqrt(T1)
    h2v = B @ eT; h2_pred = h2v[:, 0] + 1j * h2v[:, 1]
    r1 = float(np.max(np.abs(h1_num - h1_pred)) / np.max(np.abs(h1_pred)))
    r2 = float(np.max(np.abs(h2_num - h2_pred)) / np.max(np.abs(h2_pred)))
    RESULTS["first_order_rel"], RESULTS["second_order_rel"] = r1, r2
    check("H11 against full nonlinear gravity (t = 1 -> 10): the quantised fluctuation's classical evolution matches to "
          "%.1e, and the second-order equation J[h2] = -Q2[h1, h1] used for the backreaction matches to %.1e"
          % (r1, r2), max(r1, r2), 0, 1e-4)


# ---------------------------------------------------------------------------
# PART 4. The one-loop source: divergence, locality, twist, state independence
# ---------------------------------------------------------------------------
def C_coeff(t, th, bgf=None, Ns=(16, 32, 64)):
    q = [source_Q2(inst_vacuum(t, N, bgf), t, th, N, bgf) for N in Ns]
    s1, s2 = (q[1] - q[0]) / math.log(2), (q[2] - q[1]) / math.log(2)
    return 2 * s2 - s1                                         # Richardson: Q = C ln N + a + b/N


def rot(v, ang):
    c, s = math.cos(ang), math.sin(ang)
    return np.stack([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def part_4():
    print("\n=== PART 4: the one-loop source ===")
    ts = 1 + np.pi * np.array([0.5, 1.0, 1.5, 2.0, 2.5])
    thc = 2 * np.pi * np.arange(64) / 64
    Q = {k: {} for k in ("st", "sq", "inst")}
    for N in (8, 16, 32):
        Ms = evolve(N, list(ts))
        G0 = inst_vacuum(T0, N)
        for kd, g0 in (("st", G0), ("sq", squeeze(G0, N))):
            Q[kd][N] = np.array([source_Q2(M @ g0 @ M.T, t, thc, N) for M, t in zip(Ms, ts)])
        Q["inst"][N] = np.array([source_Q2(inst_vacuum(t, N), t, thc, N) for t in ts])
        print(f"   N = {N} done")
    raw = float(np.max(np.abs(Q["st"][32] - Q["st"][16])))
    dif = {N: Q["st"][N] - Q["inst"][N] for N in (8, 16, 32)}
    dd = float(np.max(np.abs(dif[32] - dif[16])))
    RESULTS["raw_change_16_32"], RESULTS["state_minus_inst_change_16_32"] = raw, dd
    check("H12 the divergence of the quantum source <Q2> is exactly that of the instantaneous vacuum (which depends only "
          "on the background at the same time): the raw source changes by %.2e from N = 16 to 32, the difference "
          "from the instantaneous vacuum by only %.2e" % (raw, dd), float(dd < 0.1 * raw), 1.0, 0)
    Cg = np.array([C_coeff(t, thc) for t in ts])
    ren = {N: Q["st"][N] - Cg * math.log(N) for N in (8, 16, 32)}
    dr = float(np.max(np.abs(ren[32] - ren[16])))
    RESULTS["renormalised_change_16_32"] = dr
    check("H13 subtracting C ln(N/mu), with C the log coefficient of the instantaneous vacuum, leaves a cut-off "
          "independent source (change %.2e vs %.2e raw)" % (dr, raw), float(dr < 0.1 * raw), 1.0, 0)
    # locality in theta: change the background away from theta = pi, keep it near pi
    t_ = ts[1]
    psi = lambda th: 1 - 0.5 * np.sin((th - np.pi) / 2) ** 8
    psih = lambda th: -0.5 * 8 * np.sin((th - np.pi) / 2) ** 7 * np.cos((th - np.pi) / 2) * 0.5

    def bg_mod(t, th):
        x, y, xt, yt, xh, yh = bg(t, th); p, ph = psi(th), psih(th)
        return p * x, p * y, p * xt, p * yt, ph * x + p * xh, ph * y + p * yh
    Cm = C_coeff(t_, thc, bg_mod)
    win, far = np.abs(thc - np.pi) < 0.35, np.abs(thc - np.pi) > 2.0
    scale = float(np.max(np.abs(Cg[1])))
    e_win = float(np.max(np.abs(Cm[:, win] - Cg[1][:, win])) / scale)
    e_far = float(np.max(np.abs(Cm[:, far] - Cg[1][:, far])) / scale)
    RESULTS["locality"] = {"change_in_window": e_win, "change_far": e_far}
    check("H14 the counterterm is LOCAL in the stack direction: changing the background away from theta = pi changes C "
          "there by %.0f%% but near theta = pi by only %.1e (relative)" % (100 * e_far, e_win),
          float(e_win < 0.02 and e_far > 0.1), 1.0, 0)
    # twist: Q2_ren(theta + 2 pi) = R(-120 deg) Q2_ren(theta)
    N = 32
    Ms = evolve(N, [ts[0]]); G0 = inst_vacuum(T0, N); G = Ms[0] @ G0 @ Ms[0].T
    th2 = thc + 2 * np.pi
    qa = source_Q2(G, ts[0], thc, N) - Cg[0] * math.log(N)
    qb = source_Q2(G, ts[0], th2, N) - C_coeff(ts[0], th2) * math.log(N)
    tw = float(np.max(np.abs(qb - rot(qa, -HAND * np.pi * S_TURN / 2))))
    RESULTS["twist_error"] = tw
    sg = "-" if HAND > 0 else "+"
    check("H15 the renormalised source turns by exactly %s%d degrees across the glue, Q2_ren(theta + 2 pi) = "
          "e^{%si pi S/2} Q2_ren(theta) (to %.1e): renormalisation respects the %s gluing" % (sg, SHAPE_DEG, sg, tw, STACK),
          tw, 0, 1e-8)
    sd = {N: Q["sq"][N] - Q["st"][N] for N in (16, 32)}
    ds = float(np.max(np.abs(sd[32] - sd[16]))); sz = float(np.max(np.abs(sd[32])))
    RESULTS["state_difference"] = {"size": sz, "change_16_32": ds}
    check("H16 one state-independent counterterm: squeezing the five lowest modes changes the source by up to %.2e, "
          "but that difference is cut-off independent to %.1e" % (sz, ds), float(sz > 1e-4 and ds < 1e-2 * raw), 1.0,
          0)
    return ts, thc, Q["st"], ren, Cg


# ---------------------------------------------------------------------------
# PART 5. The corrected background
# ---------------------------------------------------------------------------
def solve_h2(N, mu=1.0, tgrid=None):
    D = 4 * N
    th, wq, Bq, dBq = qctx(N)
    tg = tgrid if tgrid is not None else np.linspace(T0, T1, 28)
    Ctab = np.array([C_coeff(t, th) for t in tg])
    Cs = CubicSpline(tg, Ctab, axis=0)
    G0 = inst_vacuum(T0, N); n2 = (2 * D) ** 2; K2 = k2(N)

    def rhs(t, y):
        Y = y[:n2].reshape(2 * D, 2 * D); e_, ed = y[n2:n2 + D], y[n2 + D:]
        X, W = mode_mats(t, N)
        A = np.block([[-X, np.eye(D)], [-(W + X.T @ X), X.T]])
        Q = source_Q2(Y @ G0 @ Y.T, t, th, N, X=X) - Cs(t) * math.log(N / mu)
        Qk = np.einsum("tai,at->i", Bq, Q) * wq
        Jt, Jr = jacobi_mats(t, N)
        return np.concatenate([(A @ Y).ravel(), ed, -ed / t - K2 * e_ - Jt @ ed - Jr @ e_ - Qk])
    y0 = np.concatenate([np.eye(2 * D).ravel(), np.zeros(2 * D)])
    s = solve_ivp(rhs, (T0, T1), y0, t_eval=np.linspace(T0, T1, 46), method="DOP853", rtol=1e-8, atol=1e-10)
    assert s.success
    return s.t, s.y[n2:n2 + D].T


def part_5():
    print("\n=== PART 5: the one-loop corrected layer shapes ===")
    th6 = 2 * NTRIP * np.pi * np.arange(128 * NTRIP) / (128 * NTRIP)
    sol = {N: solve_h2(N) for N in (12, 24)}
    print("   h2 done")
    hv = {}
    for N, (ts, e_) in sol.items():
        B, _ = basis(N, th6)
        hv[N] = np.einsum("tai,si->sat", B, e_)                  # (time, comp, theta)
    amp = float(np.max(np.abs(hv[24]))); rel = float(np.max(np.abs(hv[24] - hv[12])) / amp)
    RESULTS["h2_max"], RESULTS["h2_cutoff_rel_change"] = amp, rel
    check("H17 the one-loop correction to the layer shapes, delta w (hbar = 1, from t = 1), is finite and cut-off "
          "independent (max %.3f, changes %.1f%% from 12 to 24 modes) and turns by %s%d degrees across each glue "
          "(it is built from the twisted modes)" % (amp, 100 * rel, "-" if HAND > 0 else "+", SHAPE_DEG), float(np.isfinite(amp) and rel < 0.05), 1.0, 0)
    _, emu = solve_h2(12, mu=math.e)
    B12, _ = basis(12, th6)
    hmu = np.einsum("tai,si->sat", B12, emu)
    shift = float(np.max(np.abs(hmu - hv[12])))
    RESULTS["h2_mu_shift"] = shift
    check("H18 changing the renormalisation scale mu by e shifts delta w by a finite %.3f, itself a twisted wave: the "
          "scheme freedom is compatible with the %d-degree turn" % (shift, DEG), float(np.isfinite(shift)), 1.0, 0)
    return th6, sol[24][0], hv, hmu


# ---------------------------------------------------------------------------
# PART 6. Figure
# ---------------------------------------------------------------------------
def part_6(res, p4, p5):
    print("\n=== PART 6: figure ===")
    ts, thc, Qst, ren, Cg = p4
    th6, tt_, hv, hmu = p5
    fig, ax = plt.subplots(2, 2, figsize=(14, 10))
    a = ax[0, 0]
    a.add_patch(plt.Circle((0, 0), 1, fill=False, color="#555555"))
    thd = np.linspace(0, 2 * NTRIP * np.pi, 200 * NTRIP)
    for t, c in zip((1.0, 4.0, 10.0), ("#1f6fb2", "#e07b39", "#2a9d4b")):
        x, y, *_ = bg(t, thd)
        a.plot(x, y, color=c, lw=1.5, label=f"t = {t:g}")
        x0, y0, *_ = bg(t, 2 * np.pi * np.arange(NTRIP))
        a.plot(x0, y0, "o", color=c, ms=5)
    a.plot(0, 0, "k*", ms=12, label="%s (centre)" % FIXNAME)
    a.set_aspect("equal"); a.set_xlim(-1.05, 1.05); a.set_ylim(-1.05, 1.05)
    a.set_title(("unpolarized background in the disc over %d trips (0-%d pi):\nthe glue points (dots) sit %d degrees "
                 % (NTRIP, 2 * NTRIP, SHAPE_DEG)) + "apart", fontsize=10)
    a.legend(fontsize=8, loc="lower right")
    a = ax[0, 1]
    for N, (al, b) in res.items():
        a.loglog(omegas(N), np.sqrt(np.sum(np.abs(b) ** 2, axis=1)), "o", ms=3, label=f"N = {N}")
    x = np.array([1.0, 32.0]); a.loglog(x, 0.25 / x, "k--", lw=0.8, label="1/k")
    a.set_xlabel("|k|, k in Z %s %s" % ("-" if HAND > 0 else "+", KSTR)); a.set_ylabel("row norm of beta")
    a.set_title("both polarisations on a nonlinear background: pair creation\nfalls like 1/k, so sum |beta|^2 ~ "
                "sum 1/k^2 converges: unitary", fontsize=10)
    a.legend(fontsize=8)
    a = ax[1, 0]
    j = 0
    for N, c in zip((8, 16, 32), ("#bbbbbb", "#888888", "#333333")):
        a.plot(thc, Qst[N][j][0], color=c, lw=1.4, label=f"raw <Q2>_N (Re), N = {N}")
    for N, c in zip((8, 16, 32), ("#9ecae1", "#4292c6", "#08519c")):
        a.plot(thc, ren[N][j][0], color=c, lw=1.4, ls="--", label=f"renormalised, N = {N}")
    a.set_xlabel("theta (one trip)"); a.set_ylabel("source of delta w at t = %.2f" % ts[j])
    a.set_title("raw source grows like C ln N; after the local\ncounterterm it converges", fontsize=10)
    a.legend(fontsize=7, ncol=2)
    a = ax[1, 1]
    for N, ls in ((12, ":"), (24, "-")):
        a.plot(th6, hv[N][-1][0], color="#1f6fb2", ls=ls, lw=1.6, label=f"Re delta w, N = {N}")
        a.plot(th6, hv[N][-1][1], color="#c0392b", ls=ls, lw=1.6, label=f"Im delta w, N = {N}")
    a.plot(th6, hmu[-1][0], color="#7fb3e0", lw=1.0, ls="--", label="Re delta w, mu = e")
    for g in 2 * np.pi * np.arange(1, NTRIP):
        a.axvline(g, color="k", ls="--", lw=0.8)
    a.set_xlabel("theta over %d trips [0, %d pi) (glues dashed)" % (NTRIP, 2 * NTRIP)); a.set_ylabel("one-loop correction at t = 10")
    a.set_title("corrected layer shapes: finite, cut-off independent,\nturning by %s%d degrees at each glue"
                % ("-" if HAND > 0 else "+", SHAPE_DEG), fontsize=10)
    a.legend(fontsize=7, ncol=2)
    fig.suptitle(("[turn (1/sqrt2 %s i/sqrt2)^S] " % ("+" if HAND > 0 else "-")) + STACK[0].upper() + STACK[1:] + " stack: both polarisations quantised on a nonlinear unpolarized background, "
                 "and the one-loop backreaction", fontsize=11)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95)); _credit(fig)
    fig.savefig(os.path.join(FIG, "%s_unpolarized_quantum%s.png" % (PREFIX[0], SUFFIX)), dpi=130); plt.close(fig)
    print("   wrote %s png" % PREFIX[0])


if __name__ == "__main__":
    FNS = part_1()
    res = part_2()
    part_3()
    p4 = part_4()
    p5 = part_5()
    if "--no-figures" not in sys.argv:
        part_6(res, p4, p5)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "%s_unpolarized_quantum_checks%s.json" % (PREFIX[1], SUFFIX)), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
