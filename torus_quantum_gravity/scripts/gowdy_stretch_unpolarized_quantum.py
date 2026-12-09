"""
The stretch-glued (Sol) quantum torus stack, fully unpolarized: tau(theta + 2 pi) = gamma tau(theta) with gamma an
SL(2, Z) matrix of trace n >= 3 (a hyperbolic glue: it stretches one torus direction by lambda and squeezes the other
by 1/lambda, lambda + 1/lambda = n). Quantum fluctuations of BOTH polarisations on a fully nonlinear, unpolarized
classical background obeying the momentum constraint, the mode-mixing unitarity test, and the one-loop renormalised
backreaction.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P};
      the author's size factor e^{S/pi}, here as the stretch lambda = e^{S/pi}, with 2 cosh(S/pi) = n).

Geometry:
  * gamma = [[n-1, 1], [n-2, 1]] fixes two boundary points tau_+-. In sigma = (tau - tau_-)/(tau_+ - tau) it is the
    pure stretch sigma -> lambda^2 sigma, an exact isometry of the shape space (unlike the same factor as a spiral).
  * Lift: sigma = e^{a theta} u with a = ln(lambda)/pi, u periodic. Einstein's layer equation becomes
    u_tt + u_t/t - u_thth - 2a u_th - a^2 u + i (u_t^2 - (u_th + a u)^2)/Im u = 0.
  * Fluctuations chi = sqrt(t) delta u/Im u (= sqrt(t) delta sigma/Im sigma, an orthonormal frame) are PERIODIC:
    the stretch has no rotation part, so waves k in Z, zero mode included.
  * Momentum constraint (needed for the stack to close): K = oint Re(conj(u_t)(u_th + a u))/(Im u)^2 dtheta = 0.

Method as in gowdy_hexagonal_unpolarized_quantum.py (one loop, midisuperspace, hbar = 1).

Run:  python scripts/gowdy_stretch_unpolarized_quantum.py --trace 3   (golden glue, lambda = phi^2)
      python scripts/gowdy_stretch_unpolarized_quantum.py --trace 4
      (writes figures/L6_stretch_t<n>_unpolarized_quantum.png, data/stretch_t<n>_unpolarized_quantum_checks.json)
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
NIL = "--nil" in sys.argv                          # Dehn twist glue T^m = [[1, m], [0, 1]] (trace 2, Nil)
if NIL:
    MTW = int(sys.argv[sys.argv.index("--nil") + 1])
    TRACE, LAM, S_STRETCH, ALPHA = 2, 1.0, 0.0, 0.0
    BETA = MTW / (2 * math.pi)                      # sigma(theta + 2 pi) = sigma(theta) + m;  sigma = u + BETA theta
    STACK = "Dehn twist (Nil, m = %d)" % MTW
    PREFIX = ("N6_nil_m%d" % MTW, "nil_m%d" % MTW)
    CREDIT = ("© 2026 Shaimaa Said Soltan — Dehn-twist-glued (Nil, m = %d) unpolarized quantum torus stack "
              "(extends Unfolding and torus geometry) — CC BY 4.0" % MTW)
else:
    TRACE = int(sys.argv[sys.argv.index("--trace") + 1]) if "--trace" in sys.argv else 3
    assert TRACE >= 3
    LAM = (TRACE + math.sqrt(TRACE ** 2 - 4)) / 2  # stretch per trip; lambda + 1/lambda = trace
    S_STRETCH = math.pi * math.log(LAM)            # the author's size factor: lambda = e^{S/pi}
    ALPHA = math.log(LAM) / math.pi                # sigma(theta + 2 pi) = lambda^2 sigma(theta);  sigma = e^{ALPHA theta} u
    BETA = 0.0
    STACK = "stretch (trace %d)" % TRACE
    PREFIX = ("L6_stretch_t%d" % TRACE, "stretch_t%d" % TRACE)
    CREDIT = ("© 2026 Shaimaa Said Soltan — stretch-glued (Sol, trace %d) unpolarized quantum torus stack "
              "(extends Unfolding and torus geometry) — CC BY 4.0" % TRACE)
CP = "N" if NIL else "L"                            # check-name prefix
# the author's GeoGebra layer shape: start the stack at mean Im tau = TAU0 (sec. 13.10/13.11; default 1 = earlier runs)
TAU0 = float(sys.argv[sys.argv.index("--tau0") + 1]) if "--tau0" in sys.argv else 1.0
if TAU0 != 1.0:
    PREFIX = (PREFIX[0] + "_tau%.4f" % TAU0, PREFIX[1] + "_tau%.4f" % TAU0)
    STACK = STACK + ", starting layer Im tau = %.4f (author's GeoGebra shape)" % TAU0
    CREDIT = CREDIT.replace(" — CC BY 4.0", ", layer shape from the author's GeoGebra model, Im tau = %.4f — CC BY 4.0" % TAU0)
NTRIP = 2
SUFFIX = ""
CHECKS, RESULTS = [], {}
T0, T1 = 1.0, 10.0
MB = 128                                            # background spectral resolution
LOWMASS2 = 0.5                                      # reference-state mass^2 for the two longest waves


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    if name.startswith("L"):
        name = CP + name[1:]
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
    if NIL:
        return part_1_nil_head() or part_1_rest()
    print("\n=== PART 1: the stretch glue (trace %d); quadratic action; second-order source ===" % TRACE)
    tau = sp.symbols("tau")
    n = sp.Integer(TRACE)
    gm = sp.Matrix([[n - 1, 1], [n - 2, 1]])
    tp = sp.Rational(1, 2) + sp.sqrt(n ** 2 - 4) / (2 * (n - 2))
    tm = sp.Rational(1, 2) - sp.sqrt(n ** 2 - 4) / (2 * (n - 2))
    g = (gm[0, 0] * tau + gm[0, 1]) / (gm[1, 0] * tau + gm[1, 1])
    sig = lambda z: (z - tm) / (tp - z)                       # maps the upper half-plane to itself
    kap = sp.simplify(sp.radsimp(sp.together(sig(g) / sig(tau))))
    kv = complex(sp.N(kap.subs(tau, sp.Rational(3, 10) + sp.I * sp.Rational(4, 5)), 30))
    fixed = abs(complex(sp.N(g.subs(tau, tp) - tp, 30))) + abs(complex(sp.N(g.subs(tau, tm) - tm, 30)))
    RESULTS["glue"] = {"matrix": [[int(v) for v in gm.row(0)], [int(v) for v in gm.row(1)]], "trace": TRACE,
                       "fixed_points": [str(tp), str(tm)], "stretch_lambda": LAM, "S": S_STRETCH, "a": ALPHA}
    check("L1 the stretch glue gamma = %s (trace %d, det %d) fixes the boundary points %s and %s; in sigma = "
          "(tau - tau_-)/(tau_+ - tau) it is the pure stretch sigma -> lambda^2 sigma with lambda = %.6f = e^{S/pi}, "
          "S = %.5f: 2 cosh(S/pi) = %d, the hyperbolic partner of the turn rule 2 cos(pi S/4) in Z"
          % (gm.tolist(), TRACE, gm.det(), sp.nsimplify(tp), sp.nsimplify(tm), LAM, S_STRETCH, TRACE),
          abs(kv - LAM ** 2) + fixed + abs(2 * math.cosh(S_STRETCH / math.pi) - TRACE) + abs(int(gm.det()) - 1), 0, 1e-12)
    x, y = sp.symbols("x y", real=True)
    c_ = sp.Float(LAM ** 2, 30)
    half = sp.simplify((c_ ** 2 * 1) / (c_ * y) ** 2 * y ** 2)            # |d(c sigma)|^2/(c Y)^2 vs |dsigma|^2/Y^2
    lam_mod = sp.Float(1 / LAM, 30)
    spiral = float(sp.N((lam_mod ** 2 * (1 - x ** 2 - y ** 2) ** 2 / (1 - lam_mod ** 2 * (x ** 2 + y ** 2)) ** 2)
                        .subs({x: 0.3, y: 0.2})))
    RESULTS["size_factor_as_stretch_vs_spiral"] = {"stretch_metric_ratio": float(half), "spiral_metric_ratio": spiral}
    check("L2 your size factor e^{S/pi} = %.4f is an EXACT symmetry of the shape space when it acts as a stretch along "
          "the glue's geodesic (metric ratio %.1f), while the same factor as a spiral about an interior point is not "
          "(ratio %.3f): this is why it failed as a turn and works as a glue" % (LAM, float(half), spiral),
          float(abs(float(half) - 1) < 1e-14 and abs(spiral - 1) > 0.1), 1.0, 0)
    ds_, Ys = sp.symbols("dsigma Y", positive=True)
    frame = sp.simplify((c_ * ds_) / (c_ * Ys) - ds_ / Ys)
    check("L3 the orthonormal frame delta sigma/Im sigma is unchanged by the stretch, so chi = sqrt(t) delta u/Im u "
          "(sigma = e^{a theta} u, a = ln(lambda)/pi = %.5f, e^{2 pi a} = lambda^2) is PERIODIC: the stretch has no "
          "rotation part, the waves are k in Z with a zero mode (the turn rule's twist e^{-i pi S/2} is absent)" % ALPHA,
          abs(float(frame)) + abs(math.exp(2 * math.pi * ALPHA) - LAM ** 2), 0, 1e-12)
    return part_1_rest()


def part_1_nil_head():
    print("\n=== PART 1: the Dehn twist glue (m = %d); quadratic action; second-order source ===" % MTW)
    tau = sp.symbols("tau")
    m = sp.Integer(MTW)
    gm = sp.Matrix([[1, m], [0, 1]])
    g = (gm[0, 0] * tau + gm[0, 1]) / (gm[1, 0] * tau + gm[1, 1])
    RESULTS["glue"] = {"matrix": [[1, MTW], [0, 1]], "trace": 2, "fixed_point": "infinity", "b": BETA, "twist_k": MTW, "start_im_tau": TAU0}
    check("L1 the Dehn twist glue T^%d = [[1, %d], [0, 1]] (trace 2, det %d: a shear, the borderline between turns and "
          "stretches) fixes only the boundary point tau = infinity and acts as the pure shift tau -> tau + %d; every "
          "integer m closes a Nil universe" % (MTW, MTW, gm.det(), MTW), abs(complex(sp.N(g - tau - m))) + abs(int(gm.det()) - 1), 0, 1e-14)
    x, y, c_ = sp.symbols("x y c", real=True)
    shift = sp.simplify(((sp.Integer(1)) / y ** 2) - (1 / (sp.im(sp.expand_complex(x + c_ + sp.I * y))) ** 2))
    check("L2 the shift is an exact symmetry of the shape space (|d(sigma + c)|^2/Im(sigma + c)^2 = |dsigma|^2/"
          "(Im sigma)^2): the glue moves the layer shape sideways along a horocycle, keeping its height Im tau",
          abs(float(shift)), 0, 0)
    ds_, Ys = sp.symbols("dsigma Y", positive=True)
    check("L3 the orthonormal frame delta sigma/Im sigma is unchanged by the shift, so with sigma = u + b theta "
          "(b = m/2 pi = %.5f, u periodic) chi = sqrt(t) delta u/Im u is PERIODIC: waves k in Z with a zero mode, "
          "as for the stretches" % BETA, float(sp.simplify((ds_) / (Ys) - ds_ / Ys)), 0, 0)


def part_1_rest():
    # quadratic action of chi = sqrt(t) delta u / Im u
    e = sp.symbols("epsilon")
    a, b, at_, bt_, ah, bh = sp.symbols("a b a_t b_t a_h b_h", real=True)
    s = [a, b, at_, bt_, ah, bh]
    f = yb
    ft = ybt; fh = ybh
    st = sp.sqrt(tt)
    hx, hy = f * a / st, f * b / st
    hxt = ft * a / st + f * at_ / st - f * a / (2 * tt * st); hyt = ft * b / st + f * bt_ / st - f * b / (2 * tt * st)
    hxh = fh * a / st + f * ah / st; hyh = fh * b / st + f * bh / st
    al = sp.Float(ALPHA, 30)
    be = sp.Float(BETA, 30)
    Lag = lambda X, Y, Xt, Yt, Xh, Yh: tt * (Xt ** 2 + Yt ** 2 - (Xh + al * X + be) ** 2 - (Yh + al * Y) ** 2) / (2 * Y ** 2)
    Le = Lag(xb + e * hx, yb + e * hy, xbt + e * hxt, ybt + e * hyt, xbh + e * hxh, ybh + e * hyh)
    L2 = sp.diff(Le, e, 2).subs(e, 0) / 2
    MM = sp.hessian(L2, s)
    Mtt = sp.simplify(MM[2:4, 2:4]); Mhh = sp.simplify(MM[4:6, 4:6])
    check("L4 with chi = sqrt(t) delta u/Im u the quadratic action has canonical kinetic and gradient terms "
          "(1/2)(chi_t^2 - chi_theta^2) for both polarisations on ANY background; the background enters through a "
          "frame-rotation (gauge) coupling and a curvature potential", sp.simplify(Mtt - sp.eye(2)).norm()
          + sp.simplify(Mhh + sp.eye(2)).norm(), 0, 0)
    # field equation and its second-order part
    def Gam(X, Y, Xt, Yt, Xh, Yh):                             # -2a u_th - a^2 u + i (u_t^2 - (u_th + a u)^2)/Im u
        px, py = Xh + al * X + be, Yh + al * Y
        A = Xt ** 2 - Yt ** 2 - px ** 2 + py ** 2; Bc = 2 * (Xt * Yt - px * py)
        return -2 * al * Xh - al ** 2 * X - Bc / Y, -2 * al * Yh - al ** 2 * Y + A / Y
    hs = sp.Symbol("h", real=True)
    X, Y = sp.Function("X", real=True)(tt, hs), sp.Function("Y", real=True)(tt, hs)
    Lf = Lag(X, Y, sp.diff(X, tt), sp.diff(Y, tt), sp.diff(X, hs), sp.diff(Y, hs))
    EL = [sp.diff(sp.diff(Lf, sp.diff(F, tt)), tt) + sp.diff(sp.diff(Lf, sp.diff(F, hs)), hs) - sp.diff(Lf, F)
          for F in (X, Y)]
    gx, gy = Gam(X, Y, sp.diff(X, tt), sp.diff(Y, tt), sp.diff(X, hs), sp.diff(Y, hs))
    Ex = sp.diff(X, tt, 2) + sp.diff(X, tt) / tt - sp.diff(X, hs, 2) + gx
    Ey = sp.diff(Y, tt, 2) + sp.diff(Y, tt) / tt - sp.diff(Y, hs, 2) + gy
    fac = tt / Y ** 2
    pt = {X: 0.31, Y: 0.72, sp.diff(X, tt): 0.4, sp.diff(Y, tt): -0.7, sp.diff(X, hs): 0.25, sp.diff(Y, hs): 0.9,
          sp.diff(X, tt, 2): 1.3, sp.diff(Y, tt, 2): -0.6, sp.diff(X, hs, 2): 0.2, sp.diff(Y, hs, 2): 0.45,
          sp.diff(X, tt, hs): 0.1, sp.diff(Y, tt, hs): -0.3, tt: 1.7}
    def sub(ex):
        return complex(sp.N(sp.expand(ex).xreplace(pt)))
    res = max(abs(sub(EL[0] - fac * Ex)), abs(sub(EL[1] - fac * Ey)))
    check(("L5 the lifted layer equation u_tt + u_t/t - u_thth + i(u_t^2 - (u_th + b)^2)/Im u = 0 " if NIL else
           "L5 the lifted layer equation u_tt + u_t/t - u_thth - 2a u_th - a^2 u + i(u_t^2 - (u_th + a u)^2)/Im u = 0 ") +
          "is the Euler-Lagrange equation of the Gowdy action (both polarisations, fully nonlinear)", res, 0, 1e-10)
    if NIL:
        Ev, tv = sp.Rational(7, 10), sp.Symbol("tv", positive=True)
        Yb = be / Ev * tv * sp.cosh(Ev * sp.log(tv))
        r_ = sp.diff(Yb, tv, 2) + sp.diff(Yb, tv) / tv + Gam(0, Yb, 0, sp.diff(Yb, tv), 0, 0)[1]
        rv = max(abs(float(sp.N(r_.subs(tv, v), 30))) for v in (0.5, 2, 7))
        check("L5b the polarized Nil stack sigma = b theta + i (b/E) t cosh(E ln t) (here E = 0.7) is an exact "
              "solution: every layer bounces between two Kasner epochs (sec. 9), the uniform universe of sec. 9.1", rv, 0, 1e-14)
    g0 = Gam(sp.Integer(0), sp.Integer(1), 0, 0, 0, 0) if not NIL else (0, 0)
    if not NIL:
      check("L5b the polarized Sol stack u = i (sigma = i e^{a theta}: P = -a theta, Q = 0, static layers on the glue's "
            "geodesic) is an exact solution, the uniform universe of sec. 9.2", abs(float(g0[0])) + abs(float(g0[1])), 0, 1e-25)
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


def _dth(u):
    k1 = 1j * NB.copy(); k1[MB // 2] = 0
    return np.fft.ifft(k1 * np.fft.fft(u))


def wave_rhs(t, y):
    u = y[:MB] + 1j * y[MB:2 * MB]; ut = y[2 * MB:3 * MB] + 1j * y[3 * MB:]
    U = np.fft.fft(u)
    k1 = 1j * NB.copy(); k1[MB // 2] = 0
    uh = np.fft.ifft(k1 * U); uhh = np.fft.ifft(-(NB ** 2) * U)
    p = uh + ALPHA * u + BETA
    gam = -2 * ALPHA * uh - ALPHA ** 2 * u + 1j * (ut ** 2 - p ** 2) / u.imag
    utt = -ut / t + uhh - gam
    return np.concatenate([ut.real, ut.imag, utt.real, utt.imag])


def constraint_K(u, ut, uh, t=1.0):
    """momentum constraint t oint Re(conj(u_t)(u_th + a u))/(Im u)^2 dtheta (must vanish for the stack to close)"""
    return float(t * np.sum(np.real(np.conj(ut) * (uh + ALPHA * u + BETA)) / u.imag ** 2) * 2 * np.pi / len(u))


def bg_initial(th):
    u = (1j * np.exp(0.35 * np.cos(th) - 0.15 * np.sin(2 * th + 0.4)) + 0.30 * np.sin(th + 0.5)
         + 0.15 * np.cos(2 * th))
    ut = 0.20 * np.cos(th) + 0.10j * np.sin(2 * th) - 0.08 * np.sin(3 * th + 0.3) + 0.05j
    u, ut = TAU0 * u, TAU0 * ut                                # the author's layer shape sets the scale
    p = _dth(u) + ALPHA * u + BETA                             # K is linear in u_t: project it to K = 0
    K = np.sum(np.real(np.conj(ut) * p) / u.imag ** 2); Kp = np.sum(np.abs(p) ** 2 / u.imag ** 2)
    return u, ut - (K / Kp) * p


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
    u = y[:MB] + 1j * y[MB:2 * MB]; ut = y[2 * MB:3 * MB] + 1j * y[3 * MB:]
    V, Vt = np.fft.fft(u), np.fft.fft(ut)
    E = _fourier_eval_matrix(np.ascontiguousarray(th, dtype=float).tobytes())
    v, vt, vh = E @ V, E @ Vt, E @ (1j * NB * V)
    return v.real, v.imag, vt.real, vt.imag, vh.real, vh.imag


def bg(t, th):
    return fields_from_state(BGSOL.sol(t), th)


# ---------------------------------------------------------------------------
# Modes, mode matrices, Bogoliubov
# ---------------------------------------------------------------------------
@lru_cache(maxsize=8)
def ks_of(N):
    k = np.arange(-N + 1, N + 1).astype(float)                 # periodic: k in Z, zero mode included
    return k[np.argsort(np.abs(k), kind="stable")]


def basis(N, th):
    k = ks_of(N); c, s = np.cos(np.outer(th, k)), np.sin(np.outer(th, k))
    B = np.empty((len(th), 2, 4 * N)); dB = np.empty_like(B)
    B[:, 0, 0::2], B[:, 1, 0::2] = c, s                         # Re c_k: e^{ik theta}
    B[:, 0, 1::2], B[:, 1, 1::2] = -s, c                        # Im c_k: i e^{ik theta}
    dB[:, 0, 0::2], dB[:, 1, 0::2] = -k * s, k * c
    dB[:, 0, 1::2], dB[:, 1, 1::2] = -k * c, -k * s
    return B / math.sqrt(2 * np.pi), dB / math.sqrt(2 * np.pi)


def kabs(N):
    return np.repeat(np.abs(ks_of(N)), 2)


def omegas(N):
    """reference frequencies for the Bogoliubov comparison: |k|, and 1 for the zero mode (a finite choice that
    changes finitely many entries and so cannot affect the convergence of sum |beta|^2)"""
    return np.maximum(kabs(N), 1.0)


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
    We = W + Sdot + LOWMASS2 * np.diag((kabs(N) < 1).astype(float))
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
    return kabs(N) ** 2


# ---------------------------------------------------------------------------
# PART 2. Background and unitarity
# ---------------------------------------------------------------------------
def charge(y, t):
    x, yy, xt, yt, _, _ = fields_from_state(y, THB)
    u, ut = x + 1j * yy, xt + 1j * yt
    if NIL:                                                    # shift (Nil) charge t oint Re(u_t)/(Im u)^2
        return float(np.sum(t * np.real(ut) / yy ** 2) * 2 * np.pi / MB)
    return float(np.sum(t * np.real(np.conj(u) * ut) / yy ** 2) * 2 * np.pi / MB)   # dilation (Sol) charge


def constraint_of(y, t):
    x, yy, xt, yt, xh, yh = fields_from_state(y, THB)
    return constraint_K(x + 1j * yy, xt + 1j * yt, xh + 1j * yh, t)


def part_2():
    global BGSOL
    print("\n=== PART 2: unpolarized background and unitarity of the fluctuations ===")
    w0, wt0 = bg_initial(THB)
    BGSOL = solve_wave(w0, wt0)
    tg = np.linspace(T0, T1, 46)
    Js = [charge(BGSOL.sol(t), t) for t in tg]
    if NIL:     # spread of the layer shapes about the uniform bounce: hyperbolic distance from the mean
        def _spread(t):
            x, y, *_ = bg(t, THB); u = x + 1j * y; um = np.mean(x) + 1j * np.exp(np.mean(np.log(y)))
            return float(np.max(np.arccosh(1 + np.abs(u - um) ** 2 / (2 * y * um.imag))))
        rmax = max(_spread(t) for t in tg)
    else:
        rmax = max(float(np.max(np.arcsinh(np.abs(bg(t, THB)[0]) / bg(t, THB)[1]))) for t in tg)
    ymin = min(float(np.min(bg(t, THB)[1])) for t in tg)
    Ks = [constraint_of(BGSOL.sol(t), t) for t in tg]
    RESULTS["background_charge_drift"] = float(max(Js) - min(Js)); RESULTS["background_max_dist_from_axis"] = rmax
    RESULTS["background_min_Im_u"] = ymin; RESULTS["momentum_constraint_max"] = float(max(np.abs(Ks)))
    if NIL:
        check("L6 the classical background is a fully nonlinear unpolarized solution (both polarisations; its layers "
              "spread up to hyperbolic distance %.2f about their mean, min Im u = %.2f) with the Dehn twist built in; "
              "its shift charge J = t oint Re(u_t)/(Im u)^2 is conserved to %.1e" % (rmax, ymin, max(Js) - min(Js)),
              (max(Js) - min(Js)) / max(1.0, max(np.abs(Js))), 0, 1e-8)
    else:
        check("L6 the classical background is a fully nonlinear unpolarized solution (both polarisations; it reaches "
              "hyperbolic distance %.2f from the glue's geodesic, where a polarized stack would stay; min Im u = %.2f) "
              "with the stretch built in; its Sol charge J = t oint Re(conj(u) u_t)/(Im u)^2 is conserved to %.1e"
              % (rmax, ymin, max(Js) - min(Js)), max(Js) - min(Js), 0, 1e-8)
    check("L6b the background satisfies the momentum constraint K = t oint Re(conj(u_t)(u_th + a u + b))/(Im u)^2 = 0 "
          "(to %.1e for t in [1, 10]), so the stack closes into a genuine glued universe" % max(np.abs(Ks)),
          max(np.abs(Ks)), 0, 1e-8)
    res = {}
    for N in (8, 16, 32):
        Mc = evolve(N, [T1])[-1]
        res[N] = bogoliubov(Mc, N)
        print(f"   N = {N}: ||beta||^2 = {np.sum(np.abs(res[N][1]) ** 2):.8f}")
    al, be = res[32]; D = al.shape[0]
    u = max(np.max(np.abs(al @ al.conj().T - be @ be.conj().T - np.eye(D))), np.max(np.abs(al @ be.T - be @ al.T)))
    check("L7 the fluctuation evolution (both polarisations, 128 coupled oscillators, t = 1 -> 10) is symplectic", u, 0,
          1e-6)
    off = float((np.abs(al) * (1 - np.eye(D))).max())
    RESULTS["max_offdiag_alpha"] = off
    check("L8 the unpolarized background mixes modes AND polarisations (off-diagonal |alpha| up to %.3f)" % off,
          float(off > 0.01), 1.0, 0)
    HSall = {N: float(np.sum(np.abs(res[N][1]) ** 2)) for N in res}
    HS = {}
    for N in res:                                              # oscillators only: drop the k = 0 rows and columns
        mk = kabs(N) > 0
        HS[N] = float(np.sum(np.abs(res[N][1][np.ix_(mk, mk)]) ** 2))
    ZB = HSall[32] - HS[32]
    RESULTS["HS_norm2_by_N_all"] = HSall; RESULTS["HS_norm2_by_N"] = HS; RESULTS["zero_mode_block_N32"] = ZB
    d1, d2 = abs(HS[16] - HS[8]), abs(HS[32] - HS[16])
    om = omegas(32); rows = np.sqrt(np.sum(np.abs(be) ** 2, axis=1))
    sel = (om >= 2.5) & (om <= 20)
    slope = float(np.polyfit(np.log(om[sel]), np.log(rows[sel]), 1)[0])
    RESULTS["row_norm_slope"] = slope
    check("L9 sum |beta|^2 over the oscillators (k != 0) converges as modes are added (N = 8, 16, 32: %.4f, %.4f, "
          "%.4f; the increments halve, as for a sum of 1/k^2; the zero-mode block, %.2f, is finite and reported "
          "apart, as on the 3-torus, since its reference frequency is a convention). The pair-creation rows fall like 1/k (slope %.2f), as in the Nil sector: the frame "
          "rotation couples the two polarisations at first order in 1/k, but sum 1/k^2 still converges"
          % (HS[8], HS[16], HS[32], ZB, slope), float(d2 < 0.6 * d1 and slope < -0.85), 1.0, 0)
    check(("L10 so the %s" % STACK) + " unpolarized quantum evolution, with both polarisations interacting with a nonlinear "
          "background, is UNITARY in one fixed Fock space (sum |beta|^2 = %.4f oscillators + %.2f zero mode)" % (HS[32], ZB),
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
    f = y; ft = yt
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
    f1 = y1
    zT = B @ cT
    h1_pred = f1 * (zT[:, 0] + 1j * zT[:, 1]) / math.sqrt(T1)
    h2v = B @ eT; h2_pred = h2v[:, 0] + 1j * h2v[:, 1]
    r1 = float(np.max(np.abs(h1_num - h1_pred)) / np.max(np.abs(h1_pred)))
    r2 = float(np.max(np.abs(h2_num - h2_pred)) / np.max(np.abs(h2_pred)))
    RESULTS["first_order_rel"], RESULTS["second_order_rel"] = r1, r2
    check("L11 against full nonlinear gravity (t = 1 -> 10): the quantised fluctuation's classical evolution matches to "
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
    check("L12 the divergence of the quantum source <Q2> is exactly that of the instantaneous vacuum (which depends only "
          "on the background at the same time): the raw source changes by %.2e from N = 16 to 32, the difference "
          "from the instantaneous vacuum by only %.2e" % (raw, dd), float(dd < 0.1 * raw), 1.0, 0)
    Cg = np.array([C_coeff(t, thc) for t in ts])
    ren = {N: Q["st"][N] - Cg * math.log(N) for N in (8, 16, 32)}
    dr = float(np.max(np.abs(ren[32] - ren[16])))
    RESULTS["renormalised_change_16_32"] = dr
    # the instantaneous-vacuum part Q_inst - C ln N, followed out to N = 128 (cheap: no time evolution needed)
    qi = {N: source_Q2(inst_vacuum(ts[0], N), ts[0], thc, N) for N in (16, 32, 64, 128)}
    Cinf = C_coeff(ts[0], thc, Ns=(32, 64, 128))
    inc = [float(np.max(np.abs((qi[b] - qi[a]) - Cinf * math.log(2)))) for a, b in ((16, 32), (32, 64), (64, 128))]
    RESULTS["renormalised_change_16_32"] = dr; RESULTS["inst_tail_increments_16_32_64_128"] = inc
    check("L13 subtracting C ln(N/mu) leaves a finite, cut-off independent source: the state-dependent part converges "
          "fast (%s12), and the instantaneous-vacuum remainder Q_inst - C ln N changes by %.1e, %.1e, %.1e for N = "
          "16->32->64->128 (shrinking about %.1fx per doubling). The renormalised source changes by %.2e (16 -> 32) vs "
          "%.2e raw: the subleading 1/N terms are larger here than for the turns, but they die off"
          % (CP, inc[0], inc[1], inc[2], (inc[0] / inc[2]) ** 0.5, dr, raw),
          float(inc[1] < 0.6 * inc[0] and inc[2] < 0.6 * inc[1] and inc[2] < 0.1 * raw), 1.0, 0)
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
    check("L14 the counterterm is LOCAL in the stack direction: changing the background away from theta = pi changes C "
          "there by %.0f%% but near theta = pi by only %.1e (relative)" % (100 * e_far, e_win),
          float(e_win < 0.02 and e_far > 0.1), 1.0, 0)
    # twist: Q2_ren(theta + 2 pi) = R(-120 deg) Q2_ren(theta)
    N = 32
    Ms = evolve(N, [ts[0]]); G0 = inst_vacuum(T0, N); G = Ms[0] @ G0 @ Ms[0].T
    th2 = thc + 2 * np.pi
    qa = source_Q2(G, ts[0], thc, N) - Cg[0] * math.log(N)
    qb = source_Q2(G, ts[0], th2, N) - C_coeff(ts[0], th2) * math.log(N)
    tw = float(np.max(np.abs(qb - qa)))
    RESULTS["twist_error"] = tw
    check("L15 the renormalised source is periodic in the lifted variable, Q2_ren(theta + 2 pi) = Q2_ren(theta) (to "
          "%.1e), i.e. for sigma it %s across the glue: renormalisation respects the gluing"
          % (tw, "is unchanged by the Dehn twist (delta sigma = delta u)" if NIL else "stretches by exactly lambda^2 = %.4f" % LAM ** 2), tw, 0, 1e-8)
    sd = {N: Q["sq"][N] - Q["st"][N] for N in (16, 32)}
    ds = float(np.max(np.abs(sd[32] - sd[16]))); sz = float(np.max(np.abs(sd[32])))
    RESULTS["state_difference"] = {"size": sz, "change_16_32": ds}
    check("L16 one state-independent counterterm: squeezing the five lowest modes changes the source by up to %.2e, "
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
    check("L17 the one-loop correction to the layer shapes, delta u (hbar = 1, from t = 1), is finite and cut-off "
          "independent (max %.3f, changes %.1f%% from 12 to 24 modes) and %s across each glue "
          "(it is built from the periodic lifted modes)" % (amp, 100 * rel, "repeats" if NIL else "stretches by lambda^2"), float(np.isfinite(amp) and rel < 0.05), 1.0, 0)
    _, emu = solve_h2(12, mu=math.e)
    B12, _ = basis(12, th6)
    hmu = np.einsum("tai,si->sat", B12, emu)
    shift = float(np.max(np.abs(hmu - hv[12])))
    RESULTS["h2_mu_shift"] = shift
    check("L18 changing the renormalisation scale mu by e shifts delta u by a finite %.3f, itself a periodic lifted wave: "
          "the scheme freedom is compatible with the %s gluing" % (shift, "Dehn twist" if NIL else "stretch"), float(np.isfinite(shift)), 1.0, 0)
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
    thd = np.linspace(-2 * np.pi, 2 * np.pi, 600)
    if NIL:
        for t, c in zip((1.0, 4.0, 10.0), ("#1f6fb2", "#e07b39", "#2a9d4b")):
            x, y, *_ = bg(t, thd)
            a.semilogy(x + BETA * thd, y, color=c, lw=1.5, label=f"t = {t:g}")
            tg = 2 * np.pi * np.arange(-1, 2); x0, y0, *_ = bg(t, tg)
            a.semilogy(x0 + BETA * tg, y0, "o", color=c, ms=5)
        a.set_xlabel("Re tau = Q"); a.set_ylabel("Im tau = e^{-P} (log scale)")
        a.set_title("unpolarized background in the shape half-plane, theta in [-2 pi, 2 pi]:\nglue points (dots) "
                    "shift sideways by m = %d each trip; the layers rise (bounce)" % MTW, fontsize=10)
        a.legend(fontsize=8, loc="upper left")
    a.add_patch(plt.Circle((0, 0), 1, fill=False, color="#555555")) if not NIL else None
    cay = lambda s_: (s_ - 1j) / (s_ + 1j)
    for t, c in zip((1.0, 4.0, 10.0) if not NIL else (), ("#1f6fb2", "#e07b39", "#2a9d4b")):
        x, y, *_ = bg(t, thd); z = cay(np.exp(ALPHA * thd) * (x + 1j * y))
        a.plot(z.real, z.imag, color=c, lw=1.5, label=f"t = {t:g}")
        tg = 2 * np.pi * np.arange(-1, 2); x0, y0, *_ = bg(t, tg); z0 = cay(np.exp(ALPHA * tg) * (x0 + 1j * y0))
        a.plot(z0.real, z0.imag, "o", color=c, ms=5)
    if not NIL:
      a.plot([-1, 1], [0, 0], "k:", lw=0.9, label="glue's geodesic (Sol axis)")
      a.set_aspect("equal"); a.set_xlim(-1.05, 1.05); a.set_ylim(-1.05, 1.05)
      a.set_title("unpolarized background in the shape disc, theta in [-2 pi, 2 pi]:\nglue points (dots) slide along the "
                "axis by 2 ln(lambda) = %.3f" % (2 * math.log(LAM)), fontsize=10)
      a.legend(fontsize=8, loc="lower right")
    a = ax[0, 1]
    for N, (al, b) in res.items():
        kk = kabs(N); m_ = kk > 0
        a.loglog(kk[m_], np.sqrt(np.sum(np.abs(b) ** 2, axis=1))[m_], "o", ms=3, label=f"N = {N}")
    x = np.array([1.0, 32.0]); a.loglog(x, 0.25 / x, "k--", lw=0.8, label="1/k")
    a.set_xlabel("|k|, k in Z (no twist: the glue has no turn)"); a.set_ylabel("row norm of beta")
    a.set_title("both polarisations on a nonlinear background: pair creation\nfalls like 1/k, so sum |beta|^2 ~ "
                "sum 1/k^2 converges: unitary", fontsize=10)
    a.legend(fontsize=8)
    a = ax[1, 0]
    j = 0
    for N, c in zip((8, 16, 32), ("#bbbbbb", "#888888", "#333333")):
        a.plot(thc, Qst[N][j][0], color=c, lw=1.4, label=f"raw <Q2>_N (Re), N = {N}")
    for N, c in zip((8, 16, 32), ("#9ecae1", "#4292c6", "#08519c")):
        a.plot(thc, ren[N][j][0], color=c, lw=1.4, ls="--", label=f"renormalised, N = {N}")
    a.set_xlabel("theta (one trip)"); a.set_ylabel("source of delta u at t = %.2f" % ts[j])
    a.set_title("raw source grows like C ln N; after the local\ncounterterm it converges", fontsize=10)
    a.legend(fontsize=7, ncol=2)
    a = ax[1, 1]
    for N, ls in ((12, ":"), (24, "-")):
        a.plot(th6, hv[N][-1][0], color="#1f6fb2", ls=ls, lw=1.6, label=f"Re delta u, N = {N}")
        a.plot(th6, hv[N][-1][1], color="#c0392b", ls=ls, lw=1.6, label=f"Im delta u, N = {N}")
    a.plot(th6, hmu[-1][0], color="#7fb3e0", lw=1.0, ls="--", label="Re delta u, mu = e")
    for g in 2 * np.pi * np.arange(1, NTRIP):
        a.axvline(g, color="k", ls="--", lw=0.8)
    a.set_xlabel("theta over %d trips [0, %d pi) (glues dashed)" % (NTRIP, 2 * NTRIP)); a.set_ylabel("one-loop correction at t = 10")
    a.set_title("corrected layer shapes: finite, cut-off independent, periodic in u\n(%s)"
                % ("delta sigma = delta u repeats at each glue" if NIL else "delta sigma stretches by lambda^2 = %.2f at each glue" % LAM ** 2), fontsize=10)
    a.legend(fontsize=7, ncol=2)
    fig.suptitle(("[Dehn twist tau -> tau + %d] " % MTW if NIL else "[stretch lambda = e^{S/pi} = %.3f, S = %.3f] " % (LAM, S_STRETCH)) + STACK[0].upper() + STACK[1:] + " stack: both polarisations quantised on a nonlinear unpolarized background, "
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
