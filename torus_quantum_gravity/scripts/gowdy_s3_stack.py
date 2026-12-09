"""
The nested-tori S^3 Gowdy universe built from the author's tori.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, S-duality as the
      meridian <-> parallel swap, wp' quadrant colouring).

Space is S^3, foliated by nested tori (theta in (0, pi)) that close off into circles at the two axes
theta = 0 and theta = pi. Metric (polarized):
    ds^2 = e^{2a}(-dt^2 + dtheta^2) + sin t sin theta [ e^P dsigma^2 + e^{-P} ddelta^2 ],   t in (0, pi)
Layer modulus tau = i e^{-P}. The universe is born (t = 0) and ends (t = pi) with zero torus area.

Run:  python scripts/gowdy_s3_stack.py   (writes figures/Z*, data/s3_checks.json)
"""
import json
import math
import os
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import eval_legendre

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_torus_stack import ricci  # noqa: E402
from gowdy_quadrant_colouring import COLORS  # noqa: E402
from gowdy_unpolarized_stack import layer_colours_tau  # noqa: E402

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
CREDIT = ("© 2026 Shaimaa Said Soltan — nested-tori S³ universe from the author's torus model "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}

t, th = sp.symbols("t theta", positive=True)
X_, Y_ = sp.cos(t), sp.cos(th)
LOGR = sp.log((1 + X_) / (1 - X_)) / 2
Q1 = X_ * LOGR - 1                                        # Legendre function of the 2nd kind, Q_1(cos t)
WAVES = {1: sp.Rational(1, 5), 3: sp.Rational(1, 4)}      # smooth odd waves  c_l P_l(cos t) P_l(cos theta)


def P_expr(B=1, waves=WAVES):
    return sp.log(sp.tan(th / 2)) + B * Q1 * Y_ + sum(c * sp.legendre(l, X_) * sp.legendre(l, Y_)
                                                       for l, c in waves.items())


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def wave_op(f):
    R = sp.sin(t) * sp.sin(th)
    return sp.diff(R * sp.diff(f, t), t) - sp.diff(R * sp.diff(f, th), th)


def solve_a(P):
    """Constraint equations (derived from the Ricci tensor) solved for a_t, a_theta."""
    Pt, Pth = sp.diff(P, t), sp.diff(P, th)
    ct, cth = sp.cot(t), sp.cot(th)
    at, ath = sp.symbols("a_t a_th")
    s = sp.solve([cth * at + ct * ath - (Pt * Pth / 2 + ct * cth / 2),
                  ct * at + cth * ath - ((Pt ** 2 + Pth ** 2) / 4 - 1 - cth ** 2 / 4 - ct ** 2 / 4)],
                 [at, ath], dict=True)[0]
    return s[at], s[ath]


# ---------------------------------------------------------------------------
# PART 1. Exact structure
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the S^3 universe, exactly ===")
    s_, d_ = sp.symbols("sigma delta")
    Xc = [t, th, s_, d_]
    Pf, af = sp.Function("P")(t, th), sp.Function("a")(t, th)
    R = sp.sin(t) * sp.sin(th)
    g = sp.diag(-sp.exp(2 * af), sp.exp(2 * af), R * sp.exp(Pf), R * sp.exp(-Pf))
    Ric, _ = ricci(g, Xc)
    # constraint equations as they come out of the Ricci tensor
    at, ath = sp.symbols("a_t a_th")
    rep = {sp.Derivative(af, t): at, sp.Derivative(af, th): ath}
    c1 = sp.simplify(Ric[0, 1].subs(rep))
    c1_expected = at / sp.tan(th) + ath / sp.tan(t) - sp.Derivative(Pf, t) * sp.Derivative(Pf, th) / 2 \
        - 1 / (2 * sp.tan(t) * sp.tan(th))
    check("Z1 the t-theta Einstein equation is the first constraint used for a (sympy)",
          sp.simplify(c1 - c1_expected), 0, 0)
    check("Z2 torus area R = sin t sin theta solves R_tt = R_thth (the S^3 Gowdy area function: zero at the "
          "big bang t = 0, the big crunch t = pi, and on both axis circles)",
          sp.simplify(sp.diff(R, t, 2) - sp.diff(R, th, 2)), 0, 0)
    # the smooth background and the waves solve the wave equation
    check("Z3 background P0 = ln tan(theta/2) + Q_1(cos t) cos theta solves the wave equation exactly",
          sp.simplify(wave_op(P_expr(waves={}))), 0, 0)
    ok = all(sp.simplify(wave_op(sp.legendre(l, X_) * sp.legendre(l, Y_))) == 0 for l in range(1, 6))
    check("Z4 standing waves P_l(cos t) P_l(cos theta), l = 1..5, solve it (time and stack profile are the "
          "same Legendre polynomial)", int(ok), 1, 0)
    # light-cone conditions (where the two constraint equations degenerate)
    cones_ok = 0.0
    mp.mp.dps = 40
    for B in (1, -3):
        P = P_expr(B=B, waves={})
        on1 = sp.lambdify(t, ((sp.diff(P, t) - sp.diff(P, th)) ** 2).subs(th, t) * sp.sin(t) ** 2 - 4, "mpmath")
        on2 = sp.lambdify(t, ((sp.diff(P, t) + sp.diff(P, th)) ** 2).subs(th, sp.pi - t) * sp.sin(t) ** 2 - 4, "mpmath")
        for tv in np.linspace(0.05, 3.09, 25):
            cones_ok = max(cones_ok, float(abs(on1(mp.mpf(tv)))), float(abs(on2(mp.mpf(tv)))))
    for B in (0.5, 2):            # any other coefficient fails
        P = P_expr(B=B, waves={})
        on1 = sp.lambdify(t, ((sp.diff(P, t) - sp.diff(P, th)) ** 2).subs(th, t) * sp.sin(t) ** 2 - 4, "mpmath")
        cones_ok += 0 if abs(on1(mp.mpf(1))) > 0.1 else 1
    check("Z5 on the light cones theta = t and theta = pi - t the constraints require (P_t -+ P_theta)^2 = "
          "4/sin^2 t; the background satisfies this exactly, for Q_1 coefficient B = 1 and B = -3 only",
          cones_ok, 0, 1e-30)
    ok = True
    for l in range(1, 6):
        w = sp.legendre(l, X_) * sp.legendre(l, Y_)
        ok &= sp.simplify((sp.diff(w, t) - sp.diff(w, th)).subs(th, t)) == 0
        ok &= sp.simplify((sp.diff(w, t) + sp.diff(w, th)).subs(th, sp.pi - t)) == 0
    check("Z6 the waves P_l(cos t) P_l(cos theta) leave both cone conditions exactly intact (any amplitudes)",
          int(ok), 1, 0)
    Q3 = sp.legendre(3, X_) * LOGR - sp.Rational(5, 2) * X_ ** 2 + sp.Rational(2, 3)
    wq = Q3 * sp.legendre(3, Y_)
    bad = sp.simplify((sp.diff(wq, t) - sp.diff(wq, th)).subs(th, t))
    At, Ath = solve_a(P_expr(waves={}) + wq / 5)
    f = sp.lambdify((t, th), Ath, "mpmath")
    mp.mp.dps = 30
    blow = [abs(f(mp.mpf(1), mp.mpf(1) + mp.mpf(e))) for e in ("1e-4", "1e-6")]
    RESULTS["Q3_wave_a_theta_near_cone"] = [float(b) for b in blow]
    check("Z7 the other Legendre solution Q_l(cos t) P_l(cos theta) (l = 3) violates the cone condition and "
          "makes the conformal factor blow up on the light cone (a_theta ~ 1/(theta - t)): not smooth",
          float(bad != 0 and blow[1] / blow[0] > 50), 1.0, 0)
    # swap symmetry: theta -> pi - theta maps tau -> -1/tau for odd waves
    P = P_expr()
    fs = sp.lambdify((t, th), P.subs(th, sp.pi - th) + P, "mpmath")
    fm = sp.lambdify(t, P.subs(th, sp.pi / 2), "mpmath")
    worst = max(max(float(abs(fs(mp.mpf(a), mp.mpf(b)))) for a in (0.3, 1.1, 2.0, 2.9) for b in (0.2, 0.9, 1.4)),
                max(float(abs(fm(mp.mpf(a)))) for a in (0.1, 0.7, 1.5, 2.4, 3.0)))
    check("Z8 S^3 = two solid tori glued by the author's swap: P(pi - theta) = -P(theta), i.e. "
          "tau(pi - theta) = -1/tau(theta), and the middle layer is the square (Clifford) torus tau = i "
          "at every time", worst, 0, 1e-30)


# ---------------------------------------------------------------------------
# PART 2. Numerical checks: Einstein equations, smooth axes, stereographic picture, quantum
# ---------------------------------------------------------------------------
def part_2():
    print("\n=== PART 2: smoothness and the full Einstein equations ===")
    mp.mp.dps = 30
    s_, d_ = sp.symbols("sigma delta")
    for name, waves in (("odd waves", WAVES), ("with an even wave", {1: sp.Rational(1, 5), 2: sp.Rational(3, 10)})):
        P = P_expr(waves=waves)
        At, Ath = solve_a(P)
        integ = sp.diff(At, th) - sp.diff(Ath, t)
        fi = sp.lambdify((t, th), integ, "mpmath")
        worst = max(abs(fi(mp.mpf(a), mp.mpf(b))) for a, b in ((0.7, 1.9), (1.3, 0.4), (2.2, 2.5)))
        check(f"Z9 ({name}) the two constraint equations are integrable: a exists", worst, 0, 1e-20)
        # all Ricci components vanish. The Ricci tensor is computed once for general P(t,theta), a(t,theta);
        # every derivative is then replaced by its exact value at the test point (a itself only enters as an
        # overall factor e^{-2a} and is set to 0).
        Pf, af = sp.Function("P")(t, th), sp.Function("a")(t, th)
        R = sp.sin(t) * sp.sin(th)
        Ric, _ = ricci(sp.diag(-sp.exp(2 * af), sp.exp(2 * af), R * sp.exp(Pf), R * sp.exp(-Pf)),
                       [t, th, s_, d_])
        derivs = []
        for F in (Pf, af):
            derivs += [sp.Derivative(F, (t, 2)), sp.Derivative(F, t, th), sp.Derivative(F, (th, 2)),
                       sp.Derivative(F, t), sp.Derivative(F, th), F]
        syms = sp.symbols("d0:12")
        rep = dict(zip(derivs, syms))
        values = [sp.diff(P, t, 2), sp.diff(P, t, th), sp.diff(P, th, 2), sp.diff(P, t), sp.diff(P, th), P,
                  sp.diff(At, t), sp.diff(At, th), sp.diff(Ath, th), At, Ath, sp.Integer(0)]
        fvals = [sp.lambdify((t, th), v, "mpmath") for v in values]
        worst = 0
        for i in range(4):
            for j in range(i, 4):
                fe = sp.lambdify((t, th) + syms, Ric[i, j].xreplace(rep), "mpmath")
                for a, b in ((0.7, 1.9), (1.3, 0.4), (2.2, 2.5), (1.0, 1.0 + 1e-3)):
                    a, b = mp.mpf(a), mp.mpf(b)
                    worst = max(worst, abs(fe(a, b, *[f(a, b) for f in fvals])))
        check(f"Z10 ({name}) all 10 Ricci components vanish (vacuum Einstein), incl. next to a light cone",
              float(worst), 0, 1e-15)
        # axis regularity
        fA = sp.lambdify((t, th), At, "mpmath"); fB = sp.lambdify((t, th), Ath, "mpmath")
        p = P - sp.log(sp.tan(th / 2))
        fp = sp.lambdify((t, th), p, "mpmath"); fpt = sp.lambdify((t, th), sp.diff(p, t), "mpmath")
        ax, D = 0, []
        for tv in (0.6, 1.2, 2.0):
            tv = mp.mpf(tv)
            ax = max(ax, abs(fA(tv, mp.mpf("1e-12")) - (mp.cot(tv) / 2 + fpt(tv, 0) / 2)),
                     abs(fA(tv, mp.pi - mp.mpf("1e-12")) - (mp.cot(tv) / 2 - fpt(tv, mp.pi) / 2)))
            I = mp.quad(lambda u: fB(tv, u), [mp.mpf("1e-25"), tv, mp.pi - tv, mp.pi - mp.mpf("1e-25")])
            D.append(float(I + (fp(tv, 0) + fp(tv, mp.pi)) / 2))
        check(f"Z11 ({name}) no conical singularity on either axis circle at any time "
              "(e^{2a} matches the collapsing circle's length)", float(ax), 0, 1e-10)
        RESULTS[f"axis_mismatch_Delta ({name})"] = D
        check(f"Z12 ({name}) the axis-to-axis constant Delta = ln(L_delta/2pi) is conserved in time "
              f"(Delta = {D[0]:.4f}: {'0, swap-symmetric' if abs(D[0]) < 1e-12 else 'even waves rescale the second circle'})",
              max(D) - min(D), 0, 1e-12)

    # stereographic projection: the author's tori with R^2 - r^2 = 1 are the nested tori of round S^3
    worst = 0
    for alpha in (0.3, 0.7, math.pi / 4, 1.2):
        s = np.linspace(0, 2 * np.pi, 60); d = np.linspace(0, 2 * np.pi, 60)
        S, Dd = np.meshgrid(s, d)
        x4 = np.array([np.cos(alpha) * np.cos(S), np.cos(alpha) * np.sin(S), np.sin(alpha) * np.cos(Dd),
                       np.sin(alpha) * np.sin(Dd)])
        P3 = x4[[0, 2, 1]] / (1 - x4[3])           # stereographic from (0,0,0,1)
        rho = np.hypot(P3[0], P3[2])               # distance from the axis of revolution (x2-axis)
        Rg, rg = 1 / math.cos(alpha), math.tan(alpha)
        worst = max(worst, float(np.max(np.abs((rho - Rg) ** 2 + P3[1] ** 2 - rg ** 2))))
        Im_tau = math.tan(alpha)
        worst = max(worst, abs(Rg / rg - math.sqrt(1 + 1 / Im_tau ** 2)))
    check("Z13 stereographic projection of the Clifford torus with Im tau = tan(alpha) is exactly the author's "
          "torus with R/r = sqrt(1 + 1/Im tau^2), R^2 - r^2 = 1: the author's torus family IS the nested-tori "
          "picture of S^3", worst, 0, 1e-12)

    # quantum: rescaled field xi = sqrt(sin t) p has unitary Bogoliubov evolution
    print("\n   quantum modes ...")
    lv, Tv = sp.symbols("l T")
    xi = sp.Function("xi")(t)
    p = xi / sp.sqrt(sp.sin(t))
    eq = sp.simplify((sp.diff(p, t, 2) + sp.cot(t) * sp.diff(p, t) + lv * (lv + 1) * p) * sp.sqrt(sp.sin(t)))
    V = sp.simplify(sp.expand(eq - sp.diff(xi, t, 2)).coeff(xi) - (lv + sp.Rational(1, 2)) ** 2)
    RESULTS["xi_potential"] = str(V)
    check("Z14 rescaled field xi = sqrt(sin t) p obeys xi'' + ((l + 1/2)^2 + V(t)) xi = 0 with V independent of l "
          "(V = 1/(4 sin^2 t))", sp.simplify(V - 1 / (4 * sp.sin(t) ** 2)), 0, 0)
    t0, t1 = 0.6, math.pi / 2
    ls = np.arange(2, 161)
    betas, norm = [], 0
    for l in ls:
        w = l + 0.5
        f = lambda tt, y: [y[1], -(w ** 2 + 1 / (4 * math.sin(tt) ** 2)) * y[0]]
        u0 = np.exp(-1j * w * t0) / math.sqrt(2 * w)
        y0 = [u0, -1j * w * u0]
        sr = solve_ivp(lambda tt, y: f(tt, y), (t0, t1), np.array(y0, complex), rtol=1e-11, atol=1e-13,
                       method="DOP853")
        x1, v1 = sr.y[0, -1], sr.y[1, -1]
        al = math.sqrt(w / 2) * np.exp(1j * w * t1) * (x1 + 1j * v1 / w)
        be = math.sqrt(w / 2) * np.exp(-1j * w * t1) * (x1 - 1j * v1 / w)
        betas.append(abs(be)); norm = max(norm, abs(abs(al) ** 2 - abs(be) ** 2 - 1))
    betas = np.array(betas)
    slope = np.polyfit(np.log(ls[10:]), np.log(betas[10:]), 1)[0]
    env = ls.astype(float) ** 2 * betas
    lo, hi = env[(ls >= 20) & (ls < 80)].max(), env[ls >= 80].max()
    RESULTS["beta_slope"] = float(slope); RESULTS["sum_beta2"] = float(np.sum(betas ** 2))
    RESULTS["l2_beta_envelope_20_80_vs_80_160"] = [float(lo), float(hi)]
    check("Z15 Bogoliubov |alpha|^2 - |beta|^2 = 1 for every mode", norm, 0, 1e-8)
    check("Z16 l^2 |beta_l| stays bounded (envelope for l = 80..160 no larger than for l = 20..80; fitted slope "
          f"{slope:.2f} with oscillation), so sum |beta|^2 converges: unitary quantum evolution of the nested-tori "
          "waves (agrees with Barbero G., Gomez Vergel, Villasenor 2008)", float(hi <= 1.05 * lo), 1.0, 0)
    return ls, betas


# ---------------------------------------------------------------------------
# PART 3. Figures
# ---------------------------------------------------------------------------
P_num = sp.lambdify((t, th), P_expr(), "numpy")
LAYERS = np.array([np.pi / 3, 5 * np.pi / 12, np.pi / 2, 7 * np.pi / 12, 2 * np.pi / 3])


def draw_nested(ax, tv, lim=4.2):
    for k, thv in enumerate(LAYERS):
        tau = 1j * math.exp(-float(P_num(tv, thv)))
        u, v, Rh, C = layer_colours_tau(tau, nu=48, nv=96)
        r = tau.imag; R = math.sqrt(1 + r * r)
        keep = v[0] < 1.5 * np.pi                         # cut away a quarter to see inside
        uu, vv, CC = u[:, keep], v[:, keep], C[:, keep]
        Xs = (R + r * np.cos(uu)) * np.cos(vv); Ys = (R + r * np.cos(uu)) * np.sin(vv); Zs = r * np.sin(uu)
        ax.plot_surface(Xs, Ys, Zs, facecolors=COLORS[CC], rstride=1, cstride=1, linewidth=0,
                        antialiased=False, shade=True)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim * 0.75, lim * 0.75)
    ax.set_box_aspect((1, 1, 0.75)); ax.view_init(elev=24, azim=-50); ax.set_axis_off()


def part_3(ls, betas):
    print("\n=== PART 3: figures ===")
    # Z1: nested tori at five times
    times = (0.6, 1.1, np.pi / 2, 2.04, 2.54)
    fig = plt.figure(figsize=(17, 5.2))
    for k, tv in enumerate(times):
        ax = fig.add_subplot(1, 5, k + 1, projection="3d"); draw_nested(ax, tv)
        ax.set_title(f"t = {tv:.2f}" + ("  (max size)" if abs(tv - np.pi / 2) < 1e-9 else ""), fontsize=10)
    fig.suptitle("S³ universe as nested tori (the author's tori, R² - r² = 1 = stereographic picture), cut open; "
                 "layers theta = pi/3 ... 2pi/3, middle layer = square torus tau = i\n"
                 "colours: the author's wp' quadrant colouring of each layer", fontsize=10)
    fig.subplots_adjust(left=0, right=1, bottom=0.03, top=0.85, wspace=0); _credit(fig)
    fig.savefig(os.path.join(FIG, "Z1_nested_tori_S3.png"), dpi=140); plt.close(fig)

    # Z2: moduli over (theta, t) with the light cones, and slices
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
    tt = np.linspace(0.03, np.pi - 0.03, 300); thh = np.linspace(0.02, np.pi - 0.02, 300)
    TT, HH = np.meshgrid(tt, thh, indexing="ij")
    logIm = -P_num(TT, HH) / np.log(10)
    pc = ax[0].pcolormesh(HH, TT, np.clip(logIm, -2.5, 2.5), cmap="RdBu_r", vmin=-2.5, vmax=2.5, shading="auto")
    fig.colorbar(pc, ax=ax[0], label="log10 Im tau")
    ax[0].plot(thh, thh, "k--", lw=0.8); ax[0].plot(thh, np.pi - thh, "k--", lw=0.8)
    ax[0].axvline(np.pi / 2, color="k", lw=0.6)
    ax[0].set_xlabel("theta (layer; axes at 0 and pi)"); ax[0].set_ylabel("t  (bang 0, crunch pi)")
    ax[0].set_title("layer shape over the whole history\n(dashed: light cones where smoothness is enforced)", fontsize=9)
    for tv, col in ((0.3, "#1f6fb2"), (0.8, "#2a9d8f"), (np.pi / 2, "#e07b39"), (2.6, "#8e44ad")):
        ax[1].semilogy(thh, np.exp(-P_num(tv, thh)), color=col, label=f"t = {tv:.2f}")
    ax[1].semilogy(thh, 1 / np.tan(thh / 2), "k:", lw=1, label="round S³: cot(theta/2)")
    ax[1].axhline(1, color="grey", lw=0.5); ax[1].axvline(np.pi / 2, color="grey", lw=0.5)
    ax[1].set_ylim(1e-3, 1e3); ax[1].legend(fontsize=7); ax[1].set_xlabel("theta")
    ax[1].set_ylabel("Im tau"); ax[1].set_title("every slice passes tau = i at theta = pi/2 (swap symmetry)", fontsize=9)
    ax[2].loglog(ls, betas, "o", ms=3, label="|beta_l|"); ax[2].loglog(ls, betas[10] * (ls / ls[10]) ** -2.0, "k--", lw=0.8, label="l^-2")
    ax[2].set_xlabel("l (Legendre wave number)"); ax[2].legend(fontsize=8)
    ax[2].set_title("quantum: Bogoliubov |beta_l| ~ l^-2 -> unitary", fontsize=9)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); _credit(fig)
    fig.savefig(os.path.join(FIG, "Z2_S3_moduli_and_quantum.png"), dpi=140); plt.close(fig)

    # Z3: animation from bang to crunch
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_axes([0, 0.04, 1, 0.88], projection="3d")
    ttl = fig.text(0.5, 0.95, "", ha="center", fontsize=10)
    frames = np.linspace(0.45, np.pi - 0.45, 48)

    def frame(k):
        ax.cla(); draw_nested(ax, frames[k])
        ttl.set_text(f"Nested-tori S³ universe   t = {frames[k]:.2f}  (bang t=0, crunch t=pi)")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(frames), blit=False).save(
        os.path.join(FIG, "Z3_nested_tori_S3.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote Z1, Z2 png and Z3 gif")


if __name__ == "__main__":
    part_1()
    ls, betas = part_2()
    if "--no-figures" not in sys.argv:
        part_3(ls, betas)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "s3_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
