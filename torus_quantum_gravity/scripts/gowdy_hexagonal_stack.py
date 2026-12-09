"""
The hexagonal torus stack: each layer is glued to the next by the author's rotation idea with no growth
(a pure 1:1 turn) combined with the shift tau -> tau + 1. A 45 degree turn cannot glue tori (no element of
SL(2, Z) has order 8), so the turn is the quarter turn S of the author's meridian <-> parallel swap, and the
gluing is S T:
    tau(theta + 2 pi, t) = -1 / (tau(theta, t) + 1).
Its fixed point is the hexagonal torus tau = rho = e^{2 pi i/3}, where the gluing is a pure 60 degree turn
of the torus, i.e. the author's unit-size factor e^{i pi S/4} at S = 4/3.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, rotation factor
      (1+i)^S / e^(S/pi), S-duality as the meridian <-> parallel swap, wp' quadrant colouring).

Space is the flat "sixth-turn" T^2 bundle over the circle with monodromy S T (order 6 in SL(2, Z));
the U(1) x U(1) symmetry is local, not global (Tanimoto 2001). tau is periodic only after three turns
of the stack (6 pi).

Run:  python scripts/gowdy_hexagonal_stack.py   (writes figures/H*, data/hexagonal_checks.json)
"""
import cmath
import itertools
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.special import j0

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.colors import ListedColormap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_quadrant_colouring import wp_prime, quadrant, area_fractions, reduce_cell, COLORS  # noqa: E402
from gowdy_unpolarized_stack import layer_colours_tau, tall_axes  # noqa: E402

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
CREDIT = ("© 2026 Shaimaa Said Soltan — hexagonal torus stack glued by a 1:1 turn plus tau -> tau+1 "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T_MIN, T_MAX = 1.0, 0.1, 12.0
RHO = complex(-0.5, math.sqrt(3) / 2)                 # hexagonal torus e^{2 pi i / 3}
MU = cmath.exp(-2j * math.pi / 3)                     # S T acts on the disc as w -> MU w
L = 6 * np.pi                                          # tau closes after three turns of the stack
GA, GB, GC, GD = 0, -1, 1, 1                           # S T = [[0, -1], [1, 1]]


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def glue(tau):
    return (GA * tau + GB) / (GC * tau + GD)


# ---------------------------------------------------------------------------
# PART 1. Why 45 degrees fails and which turn works
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the 1:1 turn plus tau -> tau + 1 ===")
    w = sp.exp(sp.I * sp.pi * sp.Symbol("S", real=True) / 4)
    check("H1 with the growth removed, the author's factor (1+i)^S / sqrt(2)^S = e^{i pi S/4} has size exactly 1 "
          "(a 1:1 turn)", sp.simplify(sp.Abs(w) - 1), 0, 0)
    tau = sp.symbols("tau")
    check("H2 a 1:1 turn of a whole torus leaves its shape alone: tau = (w tau)/(w 1), so the turn by itself makes "
          "no wave", sp.simplify((w * tau) / (w * 1) - tau), 0, 0)
    orders = set()
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        if a * d - b * c != 1:
            continue
        Mx, Pw = np.array([[a, b], [c, d]]), np.eye(2, dtype=int)
        for k in range(1, 13):
            Pw = Pw @ Mx
            if (Pw == np.eye(2)).all():
                orders.add(k); break
    RESULTS["finite_orders_SL2Z"] = sorted(orders)
    check("H3 the turns that glue a torus onto itself have order 1, 2, 3, 4 or 6 only (crystallographic rule): "
          "a 45 degree step (order 8) tears the torus", int(sorted(orders) == [1, 2, 3, 4, 6]), 1, 0)
    S_, T_ = sp.Matrix([[0, -1], [1, 0]]), sp.Matrix([[1, 1], [0, 1]])
    G = S_ * T_
    check("H4 quarter turn S times shift T gives S T = [[0,-1],[1,1]], with (S T)^3 = -1 and (S T)^6 = 1: "
          "tau comes back after 3 turns of the stack (6 pi)",
          int(G == sp.Matrix([[GA, GB], [GC, GD]]) and G ** 3 == -sp.eye(2) and G ** 6 == sp.eye(2)), 1, 0)
    fix = [s for s in sp.solve(sp.Eq(tau * (tau + 1), -1), tau) if sp.im(s) > 0]
    check("H5 the only layer left unchanged by the glue is the hexagonal torus tau = e^{2 pi i/3}",
          abs(complex(fix[0]) - RHO), 0, 1e-15)
    # the gluing (sigma, delta) -> (sigma', delta'): dsigma = d dsigma' + b ddelta', ddelta = c dsigma' + a ddelta'
    t = sp.symbols("t", positive=True)
    P, Q = sp.symbols("P Q", real=True)
    s1, d1 = sp.symbols("dsigma1 ddelta1", real=True)
    layer = lambda P_, Q_, a, b: t * sp.exp(P_) * ((a + Q_ * b) ** 2 + sp.exp(-2 * P_) * b ** 2)
    m2 = (Q + 1) ** 2 + sp.exp(-2 * P)                           # |tau + 1|^2
    Pp, Qp = P + sp.log(m2), -(Q + 1) / m2                       # tau' = -1/(tau + 1)
    diff_ = sp.simplify(layer(Pp, Qp, s1, d1) - layer(P, Q, GD * s1 + GB * d1, GC * s1 + GA * d1))
    check("H6 the coordinate change dsigma = dsigma' - ddelta', ddelta = dsigma' carries the layer with tau to "
          "the layer with -1/(tau+1): the next layer IS this one, turned and shifted", diff_, 0, 0)
    dP, dQ = sp.symbols("dP dQ", real=True)
    v = sp.Matrix([Pp, Qp]).jacobian([P, Q]) * sp.Matrix([dP, dQ])
    check("H7 the glue is an isometry of the tau plane, so Einstein's equations are unchanged by it",
          sp.simplify(v[0] ** 2 + sp.exp(2 * Pp) * v[1] ** 2 - (dP ** 2 + sp.exp(2 * P) * dQ ** 2)), 0, 0)
    z1 = (1 + RHO) * 1 - 0j                                       # z = sigma + rho delta with the map above
    check("H8 on the hexagonal torus the glue is a pure 60 degree turn z -> e^{i pi/3} z, i.e. the author's "
          "1:1 factor e^{i pi S/4} at S = 4/3", abs(z1 - cmath.exp(1j * math.pi * (4 / 3) / 4)) +
          abs((1 + RHO) * RHO + 1), 0, 1e-15)
    xi = sp.symbols("theta", real=True)
    k = -sp.Rational(1, 3)
    wave = sp.besselj(0, sp.Abs(k) * t) * sp.exp(sp.I * k * xi)
    check("H9 small waves about the hexagonal torus are third-integer Bessel waves J0(t/3) e^{-i theta/3}: they "
          "solve the stack wave equation and turn by 120 degrees after one turn of the stack",
          int(sp.simplify(sp.diff(wave, t, 2) + sp.diff(wave, t) / t - sp.diff(wave, xi, 2)) == 0 and
              sp.simplify(wave.subs(xi, xi + 2 * sp.pi) / wave - sp.exp(-2 * sp.pi * sp.I / 3)) == 0), 1, 0)


# ---------------------------------------------------------------------------
# PART 2. Evolution on the tripled circle theta in [0, 6 pi)
# ---------------------------------------------------------------------------
def _k(M):
    k = np.fft.rfftfreq(M, d=1.0 / M) * (2 * np.pi / L)
    k1 = 1j * k.copy(); k1[-1] = 0.0
    return k1, -k ** 2


def d_th(f, k1):
    return np.fft.irfft(k1 * np.fft.rfft(f), n=len(f))


def rhs_factory(M):
    k1, k2 = _k(M)

    def rhs(t, y):
        P, Q, Pi, Om = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:4 * M]
        Pf, Qf = np.fft.rfft(P), np.fft.rfft(Q)
        Pth, Qth = np.fft.irfft(k1 * Pf, n=M), np.fft.irfft(k1 * Qf, n=M)
        Pthth, Qthth = np.fft.irfft(k2 * Pf, n=M), np.fft.irfft(k2 * Qf, n=M)
        E = np.exp(2 * P)
        dPi = -Pi / t + Pthth + E * (Om ** 2 - Qth ** 2)
        dOm = -Om / t + Qthth - 2 * (Pi * Om - Pth * Qth)
        lt = t * (Pi ** 2 + Pth ** 2 + E * (Om ** 2 + Qth ** 2))
        return np.concatenate([Pi, Om, dPi, dOm, [lt[0], lt[M // 4]]])
    return rhs


def tau_from_disc(w):
    return (RHO - RHO.conjugate() * w) / (1 - w)


def fields_from_disc(w, wt):
    """Cayley map centred on the hexagonal torus: w = 0 <-> tau = rho; the glue S T <-> w -> MU w."""
    tau = tau_from_disc(w)
    taut = (RHO - RHO.conjugate()) * wt / (1 - w) ** 2
    y = tau.imag
    return -np.log(y), tau.real, -taut.imag / y, taut.real


def initial_data(th, amp=1.0):
    h = np.exp(-1j * th / 3)                               # h(theta + 2 pi) = MU h(theta)
    w = amp * h * (0.26 + 0.13 * np.exp(1j * th) + 0.08j * np.exp(-1j * th) + 0.05 * np.exp(2j * th + 0.5j))
    g0 = amp * h * (0.17j + 0.11 * np.exp(-1j * th) - 0.07 * np.exp(1j * th))
    shape = amp * h * np.exp(1j * th + 0.8j)
    if amp == 0:
        return fields_from_disc(w, g0)
    M = len(th); k1, _ = _k(M)

    def K(g):
        P, Q, Pt, Qt = fields_from_disc(w, g)
        return np.mean(Pt * d_th(P, k1) + np.exp(2 * P) * Qt * d_th(Q, k1))
    c = -K(g0) / (K(g0 + shape) - K(g0))                    # K is linear in w_t: enforce the gluing constraint
    return fields_from_disc(w, g0 + c * shape)


def wave_data(th, eps):
    """Small third-integer waves about the hexagonal torus (linear: J0(|k| t) e^{i k theta})."""
    from scipy.special import j1
    ks = (-1 / 3, 2 / 3); cs = (1.0, 0.6j)
    w = eps * sum(c * j0(abs(k) * T0) * np.exp(1j * k * th) for k, c in zip(ks, cs))
    wt = eps * sum(-c * abs(k) * j1(abs(k) * T0) * np.exp(1j * k * th) for k, c in zip(ks, cs))
    return fields_from_disc(w, wt), ks, cs


def evolve(M, t_eval, amp=1.0, eps=None, rtol=1e-11, atol=1e-12):
    th = L * np.arange(M) / M
    P, Q, Pt, Qt = wave_data(th, eps)[0] if eps is not None else initial_data(th, amp)
    y0 = np.concatenate([P, Q, Pt, Qt, [0.0, 0.0]])
    rhs = rhs_factory(M)
    parts = []
    for span, te in (((T0, T_MAX), t_eval[t_eval >= T0]), ((T0, T_MIN), t_eval[t_eval < T0][::-1])):
        s = solve_ivp(rhs, span, y0, t_eval=te, method="DOP853", rtol=rtol, atol=atol)
        assert s.success, s.message
        parts.append((s.t, s.y))
    ts = np.concatenate([p[0] for p in parts]); ys = np.concatenate([p[1] for p in parts], axis=1)
    o = np.argsort(ts); ts, ys = ts[o], ys[:, o]
    return dict(t=ts, th=th, P=ys[:M].T, Q=ys[M:2 * M].T, Pt=ys[2 * M:3 * M].T, Qt=ys[3 * M:4 * M].T,
                lam0=ys[4 * M], lampi=ys[4 * M + 1])


def tau_of(S):
    return S["Q"] + 1j * np.exp(-S["P"])


def charges(S, i):
    """Over one fundamental domain [0, 2 pi): K and the three tau-plane charges A, B, C."""
    M = len(S["th"]); k1, _ = _k(M); t = S["t"][i]; h = M // 3
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    E = np.exp(2 * P)
    integ = lambda f: 2 * np.pi * np.mean(f[:h])
    K = t * integ(Pi * d_th(P, k1) + E * Om * d_th(Q, k1))
    A = t * integ(E * Om)                                   # translation    d tau = 1
    B = t * integ(E * Q * Om - Pi)                          # dilation       d tau = tau
    C = t * integ((E * Q ** 2 - 1) * Om - 2 * Q * Pi)       # special        d tau = tau^2
    return np.array([K, A, B, C])


def part_2():
    print("\n=== PART 2: evolving the hexagonal stack ===")
    t_eval = np.unique(np.concatenate([np.geomspace(T_MIN, T0, 60), np.linspace(T0, T_MAX, 221)]))
    S = evolve(768, t_eval)
    S2 = evolve(1536, t_eval)
    err = max(np.max(np.abs(S2["P"][:, ::2] - S["P"])), np.max(np.abs(S2["Q"][:, ::2] - S["Q"])))
    RESULTS["spectral_M768_vs_M1536"] = float(err)
    check("H10 spectral convergence on the tripled circle: M = 768 and M = 1536 agree for t in [0.1, 12]",
          err, 0, 1e-8)
    M = len(S["th"]); h = M // 3
    tau = tau_of(S)
    gl = max(np.max(np.abs(tau[:, h:2 * h] - glue(tau[:, :h]))), np.max(np.abs(tau[:, 2 * h:] - glue(tau[:, h:2 * h]))))
    RESULTS["glue_error"] = float(gl)
    check("H11 the glue tau(theta + 2 pi) = -1/(tau(theta) + 1) holds at every layer and time", gl, 0, 1e-9)

    U = evolve(96, t_eval, amp=0.0)
    check("H12 the uniform hexagonal stack (every layer tau = e^{2 pi i/3}, Kasner (2/3, 2/3, -1/3)) is an exact "
          "solution", np.max(np.abs(tau_of(U) - RHO)), 0, 1e-12)

    eps = 1e-3
    Wv = evolve(192, t_eval, eps=eps)
    (_, ks, cs) = wave_data(Wv["th"], eps)
    tw = tau_of(Wv); wnum = (tw - RHO) / (tw - RHO.conjugate())
    wex = eps * sum(c * j0(abs(k) * Wv["t"][:, None]) * np.exp(1j * k * Wv["th"][None, :]) for k, c in zip(ks, cs))
    rel = float(np.max(np.abs(wnum - wex)) / eps)
    RESULTS["small_wave_relative_error"] = rel
    check("H13 small waves on the hexagonal stack follow the exact third-integer Bessel waves "
          "J0(t/3) e^{-i theta/3} + 0.6 i J0(2t/3) e^{2 i theta/3} (relative error ~ eps^2, eps = 1e-3)",
          rel, 0, 1e-5)

    ch = np.array([charges(S, i) for i in range(len(S["t"]))])
    check("H14 gluing constraint K = 0 for all t (lambda is periodic around the stack)", np.max(np.abs(ch[:, 0])), 0, 1e-9)
    J = ch[:, 1] + ch[:, 2] + ch[:, 3]
    check("H15 the rotation charge about the hexagonal torus, J = A + B + C (d tau = tau^2 + tau + 1), is conserved",
          np.max(np.abs(J - J[0])), 0, 1e-8)
    drifts = {nm: float(np.max(np.abs(ch[:, j] - ch[0, j]))) for j, nm in ((1, "A"), (2, "B"), (3, "C"))}
    RESULTS["charge_drifts"] = drifts; RESULTS["J"] = float(J[0])
    check("H16 ...while A, B and C separately are NOT conserved: the glue keeps only the turn about the "
          "hexagonal torus (drift > 0.05 each)", float(min(drifts.values()) > 0.05), 1.0, 0)
    k1, _ = _k(M)

    def lam_th_int(i, j):
        t = S["t"][i]; P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
        f = 2 * t * (Pi * d_th(P, k1) + np.exp(2 * P) * Om * d_th(Q, k1))
        F = np.fft.rfft(f) / M; kk = np.fft.rfftfreq(M, 1.0 / M) * (2 * np.pi / L)
        th = S["th"][j]; val = F[0].real * th
        for m in range(1, len(kk)):
            c = F[m] * (1 if m == len(kk) - 1 else 2)
            val += (c * (np.exp(1j * kk[m] * th) - 1) / (1j * kk[m])).real
        return val
    ie, i0 = len(S["t"]) - 1, int(np.argmin(abs(S["t"] - T0)))
    loop = ((S["lampi"][ie] - S["lam0"][ie]) - (S["lampi"][i0] - S["lam0"][i0])
            - (lam_th_int(ie, M // 4) - lam_th_int(i0, M // 4)))
    check("H17 lambda is single-valued around a closed (t, theta) loop (the metric is smooth)", loop, 0, 1e-7)
    RESULTS["tau_range"] = {"ReTau": [float(tau.real.min()), float(tau.real.max())],
                            "ImTau": [float(tau.imag.min()), float(tau.imag.max())]}
    return S, U


# ---------------------------------------------------------------------------
# PART 3. The author's colours across the glue
# ---------------------------------------------------------------------------
def part_3(S):
    print("\n=== PART 3: the author's colouring across the glue ===")
    ok, worst = True, 0.0
    for z in (0.13 + 0.07j, -0.29 + 0.21j, 0.4 - 0.2j):
        zz = reduce_cell(z.real + z.imag * RHO, RHO)
        Yb = complex(wp_prime(zz, RHO)); Yt = complex(wp_prime(reduce_cell(zz / (RHO + 1), RHO), RHO))
        worst = max(worst, abs(Yt + Yb) / abs(Yt))
        ok &= int(quadrant(np.array([Yt]))[0]) == {0: 2, 1: 3, 2: 0, 3: 1}[int(quadrant(np.array([Yb]))[0])]
    check("H18 uniform hexagonal stack: across the glue Y_top = (rho+1)^3 Y_bottom = -Y_bottom, so the colours "
          "swap I <-> III and II <-> IV", float(ok and worst < 1e-8), 1.0, 0)
    fr = area_fractions(RHO)
    RESULTS["hexagonal_fractions"] = fr.tolist()
    check("H19 the hexagonal torus (Re tau = -1/2) is colour-balanced: 1/4 of each colour",
          np.max(np.abs(fr - 0.25)), 0, 2e-3)
    tau = tau_of(S); h = len(S["th"]) // 3
    i = 120; tb = tau[i, 0]; tt = tau[i, h]
    worst = 0.0
    for z in (0.11 + 0.21j, -0.31 + 0.05j, 0.27 - 0.17j):
        zz = reduce_cell(z.real + z.imag * tb, tb)
        Yb = complex(wp_prime(zz, tb)); Yt = complex(wp_prime(reduce_cell(zz / (tb + 1), tt), tt))
        worst = max(worst, abs(Yt - (tb + 1) ** 3 * Yb) / abs(Yt))
    check("H20 wavy stack: Y_top = (tau+1)^3 Y_bottom, a colour-wheel turn by 3 arg(tau + 1)", worst, 0, 1e-8)


# ---------------------------------------------------------------------------
# PART 4. Figures
# ---------------------------------------------------------------------------
def proper_positions(S, i, nl=8):
    M = len(S["th"]); k1, _ = _k(M); t = S["t"][i]; h = M // 3
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    lth = 2 * t * (Pi * d_th(P, k1) + np.exp(2 * P) * Om * d_th(Q, k1))
    th = S["th"][:h + 1]
    lam = S["lam0"][i] + cumulative_trapezoid(lth[:h + 1], th, initial=0)
    z = cumulative_trapezoid(np.exp(lam / 4) * t ** -0.25, th, initial=0)
    idx = (np.arange(nl + 1) * h) // nl
    return idx, z[idx] / z[-1]


def draw_stack(ax, S, i, height=15.0):
    idx, zs = proper_positions(S, i)
    for k, (j, z0) in enumerate(zip(idx, zs * height)):
        tau = S["Q"][i, j] + 1j * math.exp(-S["P"][i, j])
        u, v, Rh, C = layer_colours_tau(tau)
        r = 0.8 / math.sqrt(Rh); R = Rh * r
        X = (R + r * np.cos(u)) * np.cos(v); Y = (R + r * np.cos(u)) * np.sin(v); Z = z0 + r * np.sin(u)
        ax.plot_surface(X, Y, Z, facecolors=COLORS[C], rstride=1, cstride=1, linewidth=0, antialiased=False,
                        shade=True, alpha=0.45 if k == len(idx) - 1 else 1.0)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_zlim(-0.8, height + 0.8)
    ax.set_box_aspect((1, 1, 3.2), zoom=1.0); ax.view_init(elev=22, azim=-60); ax.set_axis_off()


def flat_cell(ax, tau, n=200, title=""):
    x, y = np.meshgrid(np.arange(n + 1) / n - 0.5, np.arange(n + 1) / n - 0.5)
    xc, yc = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    C = quadrant(wp_prime(xc + yc * tau, tau))
    ax.pcolormesh(x + y * tau.real, y * tau.imag, C, cmap=ListedColormap(COLORS), vmin=-0.5, vmax=3.5,
                  shading="flat", rasterized=True)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, fontsize=8)


def part_4(S, U):
    print("\n=== PART 4: figures ===")
    t = S["t"]; M = len(S["th"]); h = M // 3
    # H1: the stack in the Poincare disc centred on the hexagonal torus: three 120-degree copies
    fig, ax = plt.subplots(1, 4, figsize=(16, 4.6))
    tau = tau_of(S); w = (tau - RHO) / (tau - RHO.conjugate())
    cols = ("#1f6fb2", "#e07b39", "#2a9d6f")
    labs = ("layers 0 -> 2 pi", "2 pi -> 4 pi (glued copy)", "4 pi -> 6 pi (glued copy)")
    for a_, tv in zip(ax, (0.1, 1.0, 4.0, 11.0)):
        i = int(np.argmin(abs(t - tv)))
        a_.add_patch(plt.Circle((0, 0), 1, fill=False, color="k", lw=0.8))
        for k in range(3):
            seg = w[i, k * h:(k + 1) * h + 1] if k < 2 else np.append(w[i, 2 * h:], w[i, 0])
            a_.plot(seg.real, seg.imag, color=cols[k], lw=2 if k == 0 else 1.2, ls="-" if k == 0 else "--",
                    label=labs[k])
        a_.plot(0, 0, "k+", ms=10); a_.text(0.03, -0.12, "hexagonal\ntorus", fontsize=8)
        a_.set_xlim(-1.05, 1.05); a_.set_ylim(-1.05, 1.05); a_.set_aspect("equal"); a_.set_axis_off()
        a_.set_title(f"t = {t[i]:.2f}", fontsize=10)
    ax[0].legend(loc="upper left", fontsize=7, bbox_to_anchor=(-0.05, 1.02), framealpha=0.9)
    fig.suptitle("Each layer's tau in the Poincare disc centred on the hexagonal torus e^{2 pi i/3}. The glue (quarter "
                 "turn + tau -> tau+1) turns the disc by 120 degrees,\nso the stack's curve has three-fold symmetry "
                 "and closes only after three turns of the stack", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.88)); _credit(fig)
    fig.savefig(os.path.join(FIG, "H1_hexagonal_disc_curves.png"), dpi=140); plt.close(fig)

    # H2: bottom vs top layer, uniform hexagonal and wavy
    fig, ax = plt.subplots(2, 2, figsize=(9, 9.5))
    flat_cell(ax[0, 0], RHO, title="uniform stack: bottom layer\ntau = e^{2 pi i/3} (hexagonal)")
    flat_cell(ax[0, 1], RHO, title="top layer seen through the glue:\nturned 60 deg, colours I<->III, II<->IV")
    # draw the turned copy explicitly: colours of the top layer at the same physical points
    n = 200
    xc, yc = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    zz = xc + yc * RHO
    C = quadrant(wp_prime(reduce_cell(zz / (RHO + 1), RHO), RHO))
    ax[0, 1].cla()
    x, y = np.meshgrid(np.arange(n + 1) / n - 0.5, np.arange(n + 1) / n - 0.5)
    ax[0, 1].pcolormesh(x + y * RHO.real, y * RHO.imag, C, cmap=ListedColormap(COLORS), vmin=-0.5, vmax=3.5,
                        shading="flat", rasterized=True)
    ax[0, 1].set_aspect("equal"); ax[0, 1].set_xticks([]); ax[0, 1].set_yticks([])
    ax[0, 1].set_title("top layer at the same points (through the glue):\ncolours I<->III, II<->IV", fontsize=8)
    i = int(np.argmin(abs(t - 6.0)))
    tb = tau[i, 0]; tt = tau[i, h]
    flat_cell(ax[1, 0], tb, title=f"wavy stack t={t[i]:.1f}: bottom layer\ntau={tb.real:+.2f}{tb.imag:+.2f}i")
    flat_cell(ax[1, 1], tt, title=f"top layer tau={tt.real:+.2f}{tt.imag:+.2f}i = -1/(tau+1)\n"
                                  f"colours turned {math.degrees(3 * np.angle(tb + 1)) % 360:.0f} deg")
    fig.suptitle("The same torus across the glue (1:1 quarter turn + tau -> tau+1)", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95), h_pad=3.0); _credit(fig, wrap=True)
    fig.savefig(os.path.join(FIG, "H2_hexagonal_glue_colours.png"), dpi=140); plt.close(fig)

    # H3: 3D stacks
    fig = plt.figure(figsize=(15, 9))
    for k, (SS, tv, lab) in enumerate(((U, 1.0, "uniform hexagonal"), (S, 0.1, "wavy"), (S, 1.0, "wavy"),
                                       (S, 4.0, "wavy"), (S, 11.0, "wavy"))):
        i = int(np.argmin(abs(SS["t"] - tv)))
        a_ = tall_axes(fig, 0.1 + 0.2 * k, 0.03, 0.85); draw_stack(a_, SS, i)
        fig.text(0.1 + 0.2 * k, 0.88, f"{lab}\nt = {SS['t'][i]:.2f}", ha="center", fontsize=10)
    fig.suptitle("Torus stack glued top-to-bottom by a 1:1 quarter turn plus tau -> tau+1 (translucent top = bottom "
                 "layer seen through the glue)", fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "H3_hexagonal_stack.png"), dpi=140); plt.close(fig)

    # H4: animation
    fig = plt.figure(figsize=(5, 9))
    a_ = tall_axes(fig, 0.5, 0.04, 0.9)
    ttl = fig.text(0.5, 0.965, "", ha="center", fontsize=10)
    frames = np.unique(np.concatenate([np.arange(0, 60, 3), np.arange(60, len(t), 5)]))

    def frame(k):
        a_.cla(); a_.set_facecolor("none"); draw_stack(a_, S, frames[k])
        ttl.set_text(f"Hexagonal torus stack   t = {t[frames[k]]:.2f}")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(frames), blit=False).save(
        os.path.join(FIG, "H4_hexagonal_stack.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote H1-H3 png and H4 gif")


if __name__ == "__main__":
    part_1()
    S, U = part_2()
    part_3(S)
    if "--no-figures" not in sys.argv:
        part_4(S, U)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "hexagonal_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
