"""
The swap-glued torus stack: the top layer is glued to the bottom layer through the author's
meridian <-> parallel swap, tau -> -1/tau.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, S-duality as the
      meridian <-> parallel swap, wp' quadrant colouring).

Space is T^2 x [0, 2 pi] with the top torus glued to the bottom one by (sigma, delta) -> (delta, -sigma),
a quarter turn of the torus that swaps meridian and parallel. The layer modulus then obeys
    tau(theta + 2 pi, t) = -1/tau(theta, t),
so tau is periodic only after going round the stack twice (4 pi). The 3-space is the flat
"quarter-turn" manifold (a T^2 bundle over the circle with monodromy S); the U(1) x U(1) symmetry is
local, not global (Tanimoto 2001).

Run:  python scripts/gowdy_twisted_stack.py   (writes figures/W*, data/twisted_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.special import j0, j1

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
CREDIT = ("© 2026 Shaimaa Said Soltan — torus stack glued by the meridian<->parallel swap "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T_MIN, T_MAX = 1.0, 0.1, 12.0
POL_MODES = [(0.5, 0.6, 0.0), (1.5, 0.35, 0.9)]       # half-integer standing waves (n, a_n, phi_n)


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def swap(tau):
    return -1 / tau


# ---------------------------------------------------------------------------
# PART 1. Symbolic: the swap gluing is consistent with Einstein's equations
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the meridian <-> parallel gluing ===")
    t = sp.symbols("t", positive=True)
    P, Q = sp.symbols("P Q", real=True)
    ds, dd = sp.symbols("dsigma ddelta", real=True)
    y = sp.exp(-P)
    # layer metric t e^P |dsigma + tau ddelta|^2, written out
    layer = lambda P_, Q_, a, b: t * sp.exp(P_) * ((a + Q_ * b) ** 2 + sp.exp(-2 * P_) * b ** 2)
    m2 = Q ** 2 + y ** 2                                   # |tau|^2
    Ps, Qs = P + sp.log(m2), -Q / m2                       # tau' = -1/tau
    # gluing map (sigma, delta) -> (sigma', delta') = (delta, -sigma): dsigma' = ddelta, ddelta' = -dsigma
    diff_ = sp.simplify(layer(Ps, Qs, dd, -ds) - layer(P, Q, ds, dd))
    check("W1 the quarter turn (sigma, delta) -> (delta, -sigma) carries the layer with tau to the layer with "
          "-1/tau: the top layer IS the bottom layer, seen with meridian and parallel swapped", diff_, 0, 0)
    # the target-space (hyperbolic plane) metric dP^2 + e^{2P} dQ^2 is invariant, so solutions map to
    # solutions and lambda_t, lambda_theta are unchanged
    dP, dQ = sp.symbols("dP dQ", real=True)
    J = sp.Matrix([Ps, Qs]).jacobian([P, Q])
    v = J * sp.Matrix([dP, dQ])
    inv = sp.simplify(v[0] ** 2 + sp.exp(2 * Ps) * v[1] ** 2 - (dP ** 2 + sp.exp(2 * P) * dQ ** 2))
    check("W2 the swap is an isometry of the tau hyperbolic plane, so the field equations and both lambda "
          "equations are unchanged by it (the gluing is consistent)", inv, 0, 0)
    tau = sp.symbols("tau")
    check("W3 swapping twice returns the same layer (as a modulus: -1/(-1/tau) = tau), so tau has period 4 pi",
          sp.simplify(swap(swap(tau)) - tau), 0, 0)
    # polarized twisted stack: tau = i e^{-P} -> P(theta + 2pi) = -P(theta): only half-integer modes, no
    # homogeneous Kasner mode except P = 0 (the square torus tau = i at every layer)
    beta = sp.symbols("beta", real=True)
    sol = sp.solve(sp.Eq(beta * sp.log(t), -beta * sp.log(t)), beta)
    check("W4 a uniform polarized layer P = beta ln t must satisfy P = -P: only beta = 0, the square torus "
          "tau = i at every height", int(sol == [0]), 1, 0)
    p = [(1 + beta) * 2 / (beta ** 2 + 3), (1 - beta) * 2 / (beta ** 2 + 3), (beta ** 2 - 1) / (beta ** 2 + 3)]
    check("W5 ...whose expansion is the Kasner universe (2/3, 2/3, -1/3): the two torus directions expand "
          "equally, as a quarter-turn symmetry requires",
          sum(abs(float(q.subs(beta, 0)) - v) for q, v in zip(p, (2 / 3, 2 / 3, -1 / 3))), 0, 1e-15)
    xi = sp.symbols("theta")
    n = sp.Rational(1, 2)
    Pexp = sp.besselj(0, n * t) * sp.cos(n * xi)
    wave = sp.simplify(sp.diff(Pexp, t, 2) + sp.diff(Pexp, t) / t - sp.diff(Pexp, xi, 2))
    check("W6 half-integer wave J0(t/2) cos(theta/2) solves the stack wave equation and flips sign after "
          "one turn of the stack (the gravitational-wave version of a Moebius band)",
          int(wave == 0 and sp.simplify(Pexp.subs(xi, xi + 2 * sp.pi) + Pexp) == 0), 1, 0)


# ---------------------------------------------------------------------------
# PART 2. Evolution on the doubled circle theta in [0, 4 pi)
# ---------------------------------------------------------------------------
L = 4 * np.pi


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


def fields_from_disc(w, wt):
    """Cayley map: w in the unit disc, w = 0 <-> tau = i (square torus); swap tau -> -1/tau <-> w -> -w."""
    tau = 1j * (1 + w) / (1 - w)
    taut = 2j * wt / (1 - w) ** 2
    y = tau.imag
    return -np.log(y), tau.real, -taut.imag / y, taut.real


def initial_data(th, polarized=False):
    if polarized:
        P = sum(a * j0(n * T0) * np.cos(n * th + ph) for n, a, ph in POL_MODES)
        Pt = sum(-a * n * j1(n * T0) * np.cos(n * th + ph) for n, a, ph in POL_MODES)
        return P, 0 * th, Pt, 0 * th
    h = np.exp(0.5j * th)                                   # h(theta + 2 pi) = -h(theta)
    w = h * (0.28 + 0.14 * np.exp(1j * th) + 0.08j * np.exp(-1j * th) + 0.05 * np.exp(2j * th + 0.5j))
    g0 = h * (0.18j + 0.12 * np.exp(-1j * th) - 0.07 * np.exp(1j * th))
    shape = h * np.exp(1j * th + 0.8j)
    M = len(th); k1, _ = _k(M)

    def K(g):
        P, Q, Pt, Qt = fields_from_disc(w, g)
        return np.mean(Pt * d_th(P, k1) + np.exp(2 * P) * Qt * d_th(Q, k1))
    c = -K(g0) / (K(g0 + shape) - K(g0))                    # K is linear in w_t: enforce the gluing constraint
    return fields_from_disc(w, g0 + c * shape)


def evolve(M, t_eval, polarized=False, rtol=1e-11, atol=1e-12):
    th = L * np.arange(M) / M
    P, Q, Pt, Qt = initial_data(th, polarized)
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
    """Over one fundamental domain [0, 2 pi): K and the three hyperbolic-plane charges A, B, C."""
    M = len(S["th"]); k1, _ = _k(M); t = S["t"][i]; h = M // 2
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    E = np.exp(2 * P)
    integ = lambda f: 2 * np.pi * np.mean(f[:h])           # exact for the trapezoid on a periodic integrand
    K = t * integ(Pi * d_th(P, k1) + E * Om * d_th(Q, k1))
    A = t * integ(E * Om)
    B = t * integ(E * Q * Om - Pi)
    C = t * integ((E * Q ** 2 - 1) * Om - 2 * Q * Pi)
    return np.array([K, A, B, C])


def part_2():
    print("\n=== PART 2: evolving the swap-glued stack ===")
    t_eval = np.unique(np.concatenate([np.geomspace(T_MIN, T0, 60), np.linspace(T0, T_MAX, 221)]))
    S = evolve(512, t_eval)
    S2 = evolve(1024, t_eval)
    err = max(np.max(np.abs(S2["P"][:, ::2] - S["P"])), np.max(np.abs(S2["Q"][:, ::2] - S["Q"])))
    RESULTS["spectral_M512_vs_M1024"] = float(err)
    check("W7 spectral convergence on the doubled circle: M = 512 and M = 1024 agree for t in [0.1, 12]",
          err, 0, 1e-8)
    M = len(S["th"]); h = M // 2
    tau = tau_of(S)
    glue = np.max(np.abs(tau[:, h:] - swap(tau[:, :h])))
    RESULTS["glue_error"] = float(glue)
    check("W8 the gluing tau(theta + 2 pi) = -1/tau(theta) holds at every layer and time (it is preserved "
          "by the evolution, as W2 says)", glue, 0, 1e-9)

    Sp = evolve(256, t_eval, polarized=True)
    exact = sum(a * j0(n * Sp["t"][:, None]) * np.cos(n * Sp["th"][None, :] + ph) for n, a, ph in POL_MODES)
    check("W9 polarized swap-glued stack: evolution = exact half-integer Bessel waves "
          "P = 0.6 J0(t/2) cos(theta/2) + 0.35 J0(3t/2) cos(3 theta/2 + 0.9)", np.max(np.abs(Sp["P"] - exact)), 0, 1e-8)

    ch = np.array([charges(S, i) for i in range(len(S["t"]))])
    check("W10 gluing constraint K = (1/2) oint lambda_theta = 0 for all t (lambda is periodic around the stack)",
          np.max(np.abs(ch[:, 0])), 0, 1e-9)
    J = ch[:, 1] + ch[:, 3]
    check("W11 the rotation charge J = A + C (turning tau about the square torus tau = i, the fixed point of "
          "the swap) is conserved", np.max(np.abs(J - J[0])), 0, 1e-8)
    drifts = {nm: float(np.max(np.abs(ch[:, j] - ch[0, j]))) for j, nm in ((1, "A"), (2, "B"), (3, "C"))}
    RESULTS["charge_drifts"] = drifts; RESULTS["J"] = float(J[0])
    check("W12 ...while A, B and C separately are NOT conserved: the swap gluing breaks two of the three "
          "symmetries of the tau plane (drift > 0.05 each)", float(min(drifts.values()) > 0.05), 1.0, 0)
    # lambda is single valued: loop (t: 1 -> 12) x (theta: 0 -> pi)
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
    check("W13 lambda is single-valued around a closed (t, theta) loop", loop, 0, 1e-7)
    RESULTS["tau_range"] = {"ReTau": [float(tau.real.min()), float(tau.real.max())],
                            "ImTau": [float(tau.imag.min()), float(tau.imag.max())]}
    return S, Sp


# ---------------------------------------------------------------------------
# PART 3. The colours across the glue
# ---------------------------------------------------------------------------
def part_3(S, Sp):
    print("\n=== PART 3: the author's colouring across the glue ===")
    M = len(Sp["th"]); h = M // 2
    # polarized: the top layer's colouring is the bottom layer's turned a quarter turn
    ok, worst = True, 0
    for i in (0, 60, 150, 279):
        tb = 1j * math.exp(-Sp["P"][i, 0]); tt = 1j * math.exp(-Sp["P"][i, h])
        for z in (0.13 + 0.07j * tb.imag, -0.29 + 0.31j * tb.imag, 0.4 - 0.2j * tb.imag):
            Yb = complex(wp_prime(reduce_cell(z, tb), tb))
            Yt = complex(wp_prime(reduce_cell(z / tb, tt), tt))      # same physical point, top basis
            worst = max(worst, abs(Yt - tb ** 3 * Yb) / abs(Yt))
            ok &= int(quadrant(np.array([Yt]))[0]) == {0: 3, 1: 0, 2: 1, 3: 2}[int(quadrant(np.array([Yb]))[0])]
    check("W14 polarized glue: top layer colours = bottom layer colours turned a quarter turn "
          "(Y_top = tau^3 Y_bottom, I->IV, II->I, III->II, IV->III)", float(ok and worst < 1e-8), 1.0, 0)
    # unpolarized: the glue multiplies Y by tau^3 = |tau|^3 e^{3 i arg tau}, a rotation by 3 arg tau
    tau = tau_of(S)
    rot = np.degrees(3 * np.angle(tau[:, 0]))
    RESULTS["glue_colour_rotation_deg_range"] = [float(rot.min()), float(rot.max())]
    i = 120; tb = tau[i, 0]; tt = tau[i, len(S["th"]) // 2]
    worst = 0
    for z in (0.11 + 0.21j, -0.31 + 0.05j, 0.27 - 0.17j):
        zz = reduce_cell(z.real + z.imag * tb, tb)
        Yb = complex(wp_prime(zz, tb)); Yt = complex(wp_prime(reduce_cell(zz / tb, tt), tt))
        worst = max(worst, abs(Yt - tb ** 3 * Yb) / abs(Yt))
    check("W15 twisted glue: Y_top = tau^3 Y_bottom, a colour-wheel rotation by 3 arg(tau) (90 deg only when "
          "Re tau = 0)", worst, 0, 1e-8)
    fb, ft = area_fractions(tb), area_fractions(tt)
    RESULTS["glue_fractions_bottom_top"] = [fb.tolist(), ft.tolist()]
    fp = np.array([area_fractions(1j * math.exp(-p)) for p in Sp["P"][::40, ::32].ravel()])
    check("W16 polarized swap-glued stack: every layer is 1/4 each colour, on both sides of the glue",
          np.max(np.abs(fp - 0.25)), 0, 2e-3)


# ---------------------------------------------------------------------------
# PART 4. Figures
# ---------------------------------------------------------------------------
def proper_positions(S, i, nl=8):
    """Positions of layers theta_k = 2 pi k / nl, k = 0..nl (k = nl is the glued copy of layer 0)."""
    M = len(S["th"]); k1, _ = _k(M); t = S["t"][i]; h = M // 2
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


def part_4(S, Sp):
    print("\n=== PART 4: figures ===")
    t = S["t"]; M = len(S["th"]); h = M // 2
    # W1: the stack as a curve in the Poincare disc, point-symmetric about the square torus
    fig, ax = plt.subplots(1, 4, figsize=(16, 4.6))
    tau = tau_of(S); w = (tau - 1j) / (tau + 1j)
    for a_, tv in zip(ax, (0.1, 1.0, 4.0, 11.0)):
        i = int(np.argmin(abs(t - tv)))
        a_.add_patch(plt.Circle((0, 0), 1, fill=False, color="k", lw=0.8))
        a_.plot(w[i, :h + 1].real, w[i, :h + 1].imag, color="#1f6fb2", lw=2, label="layers 0 -> 2 pi")
        a_.plot(w[i, h:].real, w[i, h:].imag, color="#e07b39", lw=1.2, ls="--", label="2 pi -> 4 pi (swapped copy)")
        a_.plot([w[i, 0].real, w[i, h].real], [w[i, 0].imag, w[i, h].imag], "k:", lw=0.8)
        a_.plot(0, 0, "k+", ms=10); a_.text(0.03, -0.12, "tau = i", fontsize=8)
        a_.set_xlim(-1.05, 1.05); a_.set_ylim(-1.05, 1.05); a_.set_aspect("equal"); a_.set_axis_off()
        a_.set_title(f"t = {t[i]:.2f}", fontsize=10)
    ax[0].legend(loc="upper left", fontsize=7, bbox_to_anchor=(-0.05, 1.02), framealpha=0.9)
    fig.suptitle("Each layer's tau in the Poincare disc (centre = square torus tau = i). The swap gluing makes the "
                 "stack's curve point-symmetric:\nbottom layer and top layer sit at opposite points w and -w "
                 "(dotted), so the whole stack closes only after two turns", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.88)); _credit(fig)
    fig.savefig(os.path.join(FIG, "W1_disc_curves.png"), dpi=140); plt.close(fig)

    # W2: bottom vs top layer, polarized and twisted
    fig, ax = plt.subplots(2, 4, figsize=(14, 9.5))
    Mp = len(Sp["th"]); hp = Mp // 2
    for col, (SS, hh, lab) in enumerate(((Sp, hp, "polarized"), (S, h, "unpolarized"))):
        for r_, tv in enumerate((1.0, 6.0)):
            i = int(np.argmin(abs(SS["t"] - tv)))
            tb = SS["Q"][i, 0] + 1j * math.exp(-SS["P"][i, 0]); tt = SS["Q"][i, hh] + 1j * math.exp(-SS["P"][i, hh])
            flat_cell(ax[r_, 2 * col], tb, title=f"{lab}, t={SS['t'][i]:.1f}\nbottom layer  tau={tb.real:+.2f}{tb.imag:+.2f}i")
            flat_cell(ax[r_, 2 * col + 1], tt, title=f"top layer (glued)  tau={tt.real:+.2f}{tt.imag:+.2f}i\n"
                                                    f"= -1/tau_bottom, colours turned {math.degrees(3 * np.angle(tb)) % 360:.0f} deg")
    fig.suptitle("The same torus across the glue: top layer = bottom layer with meridian and parallel swapped.\n"
                 "Polarized: the colours turn exactly a quarter turn. Twisted: they turn by 3 arg(tau)", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.92), h_pad=3.0); _credit(fig)
    fig.savefig(os.path.join(FIG, "W2_glue_colours.png"), dpi=140); plt.close(fig)

    # W3: 3D stacks, polarized and unpolarized, with the translucent glued copy on top
    fig = plt.figure(figsize=(15, 9))
    for k, (SS, tv, lab) in enumerate(((Sp, 1.0, "polarized"), (Sp, 6.0, "polarized"),
                                       (S, 0.1, "unpolarized"), (S, 1.0, "unpolarized"), (S, 6.0, "unpolarized"))):
        i = int(np.argmin(abs(SS["t"] - tv)))
        a_ = tall_axes(fig, 0.1 + 0.2 * k, 0.03, 0.85); draw_stack(a_, SS, i)
        fig.text(0.1 + 0.2 * k, 0.88, f"{lab}\nt = {SS['t'][i]:.2f}", ha="center", fontsize=10)
    fig.suptitle("Torus stack glued top-to-bottom by the author's meridian <-> parallel swap (translucent top = "
                 "bottom layer seen through the swap)", fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "W3_swap_glued_stack.png"), dpi=140); plt.close(fig)

    # W4: animation of the unpolarized swap-glued stack
    fig = plt.figure(figsize=(5, 9))
    a_ = tall_axes(fig, 0.5, 0.04, 0.9)
    ttl = fig.text(0.5, 0.965, "", ha="center", fontsize=10)
    frames = np.unique(np.concatenate([np.arange(0, 60, 3), np.arange(60, len(t), 5)]))

    def frame(k):
        a_.cla(); a_.set_facecolor("none"); draw_stack(a_, S, frames[k])
        ttl.set_text(f"Swap-glued torus stack   t = {t[frames[k]]:.2f}")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(frames), blit=False).save(
        os.path.join(FIG, "W4_swap_glued_stack.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote W1-W3 png and W4 gif")


if __name__ == "__main__":
    part_1()
    S, Sp = part_2()
    part_3(S, Sp)
    if "--no-figures" not in sys.argv:
        part_4(S, Sp)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "twisted_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
