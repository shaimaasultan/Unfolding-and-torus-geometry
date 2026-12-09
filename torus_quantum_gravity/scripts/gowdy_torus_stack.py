"""
Gowdy torus stack: a 3+1-dimensional extension of the torus model.
Each spatial layer theta is one of the author's tori; gravitational waves travel
along the stack, and the top layer is glued to the bottom (space = 3-torus T^3).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and
      torus geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (Sections 17-21).

Metric (polarized Gowdy T^3, areal time t > 0, theta, sigma, delta in [0, 2 pi)):
    ds^2 = e^{lambda/2} t^{-1/2} (-dt^2 + dtheta^2) + t (e^P dsigma^2 + e^{-P} ddelta^2)
Vacuum Einstein equations:
    P_tt + P_t / t - P_thetatheta = 0
    lambda_t = t (P_t^2 + P_theta^2),   lambda_theta = 2 t P_t P_theta
Torus dictionary: the layer at height theta is a flat torus with modulus tau = i e^{-P}
and area 4 pi^2 t; the author's embedded torus with B = 0 represents it with
R / r0 = sqrt(1 + e^{2P})  (from tau_2 = r0 / sqrt(R^2 - r0^2)).

Run:  python scripts/gowdy_torus_stack.py      (writes figures/G*, data/gowdy_checks.json)
"""
import json
import math
import os

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_trapezoid
from scipy.special import j0, j1, y0, y1

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation, cm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "figures")
DAT = os.path.join(ROOT, "data")
os.makedirs(FIG, exist_ok=True)
os.makedirs(DAT, exist_ok=True)

ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data and figures CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and torus "
            "geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
}
CREDIT = ("© 2026 Shaimaa Said Soltan — Gowdy torus stack (extends Unfolding and torus "
          "geometry) — CC BY 4.0")
CHECKS = []
RESULTS = {}


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# PART 1. Symbolic: the stack metric solves the vacuum Einstein equations
# ---------------------------------------------------------------------------
def ricci(g, X):
    n = len(X)
    gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, e] * (sp.diff(g[e, b], X[c]) + sp.diff(g[e, c], X[b])
                                         - sp.diff(g[b, c], X[e])) for e in range(n)) / 2)
             for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                                        + sum(Gam[a][a][e] * Gam[e][b][c] - Gam[a][c][e] * Gam[e][b][a]
                                              for e in range(n)) for a in range(n)))
    return Ric, Gam


def gowdy_metric(P, lam, t):
    return sp.diag(-sp.exp(lam / 2) / sp.sqrt(t), sp.exp(lam / 2) / sp.sqrt(t),
                   t * sp.exp(P), t * sp.exp(-P))


def part_1():
    print("\n=== PART 1: Einstein equations for the torus stack ===")
    t, th, s, d = sp.symbols("t theta sigma delta", positive=True)
    X = [t, th, s, d]
    P = sp.Function("P")(t, th)
    lam = sp.Function("lam")(t, th)
    Ric, _ = ricci(gowdy_metric(P, lam, t), X)
    Pt, Pth = sp.diff(P, t), sp.diff(P, th)
    lt, lth = t * (Pt ** 2 + Pth ** 2), 2 * t * Pt * Pth
    rules2 = {sp.Derivative(lam, (t, 2)): sp.diff(lt, t), sp.Derivative(lam, (th, 2)): sp.diff(lth, th),
              sp.Derivative(lam, t, th): sp.diff(lt, th)}
    rules1 = {sp.Derivative(lam, t): lt, sp.Derivative(lam, th): lth}
    wave = {sp.Derivative(P, (t, 2)): sp.diff(P, th, 2) - Pt / t}
    nonzero = 0
    for i in range(4):
        for j in range(4):
            e = sp.simplify(Ric[i, j].subs(rules2).subs(rules1).subs(wave))
            nonzero += int(e != 0)
    check("G1 all Ricci components vanish when P obeys the wave equation and lambda its two "
          "constraint equations (vacuum Einstein equations)", nonzero, 0, 0)
    # The wave equation itself is the sigma-sigma / delta-delta combination
    comb = sp.simplify((Ric[2, 2] / (t * sp.exp(P)) - Ric[3, 3] / (t * sp.exp(-P))))
    wave_op = sp.diff(P, t, 2) + Pt / t - sp.diff(P, th, 2)
    ratio = sp.simplify(comb / wave_op)
    check("G2 R_ss/g_ss - R_dd/g_dd is proportional to the wave operator (the wave equation is "
          "necessary, not just sufficient)", int(ratio.free_symbols <= {t, th} and not ratio.has(sp.Derivative)), 1, 0)
    # Homogeneous layer: P = beta ln t gives Kasner; beta = -1 is flat (the 2+1 torus universe)
    beta = sp.symbols("beta", real=True)
    for bval in (-1, sp.Rational(1, 3)):
        Pk = bval * sp.log(t)
        lk = bval ** 2 * sp.log(t)
        Rk, _ = ricci(gowdy_metric(Pk, lk, t), X)
        check(f"G3 homogeneous stack P = {bval} ln t is an exact vacuum solution (Kasner)",
              sum(1 for v in Rk if sp.simplify(v) != 0), 0, 0)
    p = [(1 + beta) * 2 / (beta ** 2 + 3), (1 - beta) * 2 / (beta ** 2 + 3), (beta ** 2 - 1) / (beta ** 2 + 3)]
    check("G4 Kasner exponents of the homogeneous stack satisfy sum p = 1", sp.simplify(sum(p) - 1), 0, 0)
    check("G5 Kasner exponents satisfy sum p^2 = 1", sp.simplify(sum(q ** 2 for q in p) - 1), 0, 0)
    check("G6a beta = -1 gives Kasner exponents (sigma, delta, theta) = (0, 1, 0)",
          sum(abs(float(q.subs(beta, -1)) - v) for q, v in zip(p, (0, 1, 0))), 0, 0)
    g = gowdy_metric(-sp.log(t), sp.log(t), t)
    _, Gam = ricci(g, X)
    riem_nonzero = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for e in range(4):
                    expr = (sp.diff(Gam[a][b][e], X[c]) - sp.diff(Gam[a][b][c], X[e])
                            + sum(Gam[a][c][f] * Gam[f][b][e] - Gam[a][e][f] * Gam[f][b][c] for f in range(4)))
                    riem_nonzero += int(sp.simplify(expr) != 0)
    check("G6b beta = -1 stack is flat (full Riemann tensor = 0) with Im tau = e^{-P} = t: "
          "exactly the 2+1 torus universe of the main report, stacked", riem_nonzero, 0, 0)


# ---------------------------------------------------------------------------
# PART 2. Gravitational-wave solutions and the torus dictionary
# ---------------------------------------------------------------------------
MODES = [(1, 0.6, 0.0), (2, 0.35, 0.9)]     # (n, amplitude a_n, phase phi_n): standing waves


def P_field(t, th):
    return sum(a * j0(n * t) * np.cos(n * th + ph) for n, a, ph in MODES)


def P_t(t, th):
    return sum(-a * n * j1(n * t) * np.cos(n * th + ph) for n, a, ph in MODES)


def P_th(t, th):
    return sum(-a * n * j0(n * t) * np.sin(n * th + ph) for n, a, ph in MODES)


def lam_field(t, th, t0=0.2):
    """lambda(t, theta) = int_{t0}^{t} lambda_t(t', 0) dt' + int_0^theta lambda_theta(t, th') dth'."""
    tt = np.linspace(t0, t, 4001)
    a = np.trapezoid(tt * (P_t(tt, 0.0) ** 2 + P_th(tt, 0.0) ** 2), tt)
    ths = np.linspace(0, th, 4001)
    b = np.trapezoid(2 * t * P_t(t, ths) * P_th(t, ths), ths)
    return a + b


def proper_layer_positions(t, thetas):
    """Proper distance along the stack, ds = e^{lambda/4} t^{-1/4} dtheta, normalized to total 1."""
    th = np.linspace(0, 2 * np.pi, 2001)
    lam0 = lam_field(t, 0.0)
    lth = 2 * t * P_t(t, th) * P_th(t, th)
    lam = lam0 + cumulative_trapezoid(lth, th, initial=0)
    w = np.exp(lam / 4) * t ** -0.25
    z = cumulative_trapezoid(w, th, initial=0)
    z /= z[-1]
    return np.interp(thetas, th, z)


def part_2():
    print("\n=== PART 2: gravitational waves along the torus stack ===")
    # wave-equation residual by finite differences
    h = 1e-4
    res = 0
    for t in (0.5, 2.0, 7.3):
        for th in (0.3, 2.1, 4.4):
            Ptt = (P_field(t + h, th) - 2 * P_field(t, th) + P_field(t - h, th)) / h ** 2
            Pthth = (P_field(t, th + h) - 2 * P_field(t, th) + P_field(t, th - h)) / h ** 2
            res = max(res, abs(Ptt + P_t(t, th) / t - Pthth))
    check("G7 Bessel standing waves J0(nt)cos(n theta + phi) solve the stack wave equation", res, 0, 1e-5)
    # momentum constraint: lambda must be periodic in theta (the stack closes into T^3)
    th = np.linspace(0, 2 * np.pi, 20001)
    worst = max(abs(np.trapezoid(2 * t * P_t(t, th) * P_th(t, th), th)) for t in (0.3, 1, 3.7, 9))
    check("G8 gluing constraint: integral of lambda_theta over the stack = 0, so top glues to bottom", worst, 0, 1e-10)
    # integrability d_theta lambda_t = d_t lambda_theta
    worst = 0
    for t in (0.7, 4.2):
        for t_ in (0.4, 3.0):
            lt = lambda T, TH: T * (P_t(T, TH) ** 2 + P_th(T, TH) ** 2)
            lth = lambda T, TH: 2 * T * P_t(T, TH) * P_th(T, TH)
            a = (lt(t, t_ + h) - lt(t, t_ - h)) / (2 * h)
            b = (lth(t + h, t_) - lth(t - h, t_)) / (2 * h)
            worst = max(worst, abs(a - b))
    check("G9 the two lambda equations are compatible (mixed partials agree)", worst, 0, 1e-6)
    tt = np.linspace(0.05, 15, 400)
    lt_min = min(float(np.min(T * (P_t(T, th[::50]) ** 2 + P_th(T, th[::50]) ** 2))) for T in tt)
    check("G10 lambda_t >= 0: gravitational-wave energy density is non-negative", float(lt_min >= 0), 1.0, 0)
    # decay of the shape oscillation: envelope ~ sqrt(2/(pi n t))
    t_big = np.linspace(40, 60, 4000)
    amp = np.max(np.abs(0.6 * j0(t_big)))
    check("G11 wave amplitude decays like t^-1/2 as the universe expands (J0 envelope at t~40)",
          amp, 0.6 * math.sqrt(2 / (math.pi * 40)), 0.003)  # 4%: next-order Bessel term
    # torus dictionary: layer modulus and author's B=0 radius
    Pv = 0.37
    Rh = math.sqrt(1 + math.exp(2 * Pv))
    check("G12 dictionary: author's torus with R/r0 = sqrt(1+e^{2P}) has Im tau = e^{-P}",
          1 / math.sqrt(Rh ** 2 - 1), math.exp(-Pv), 1e-12)
    RESULTS["modes"] = MODES


# ---------------------------------------------------------------------------
# PART 3. Quantum: unitary Fock dynamics of the stack waves
# ---------------------------------------------------------------------------
def bogoliubov(n, t0, t1):
    """xi = sqrt(t) P obeys xi'' + (n^2 + 1/(4 t^2)) xi = 0; exact solutions sqrt(t) J0(nt), sqrt(t) Y0(nt)."""
    def F(t):
        s = math.sqrt(t)
        x1, x2 = s * j0(n * t), s * y0(n * t)
        d1 = j0(n * t) / (2 * s) - s * n * j1(n * t)
        d2 = y0(n * t) / (2 * s) - s * n * y1(n * t)
        return np.array([[x1, x2], [d1, d2]])
    M = F(t1) @ np.linalg.inv(F(t0))
    # in-vacuum at t0 with frequency n: xi = (a + a*)/sqrt(2n), pi = -i sqrt(n/2)(a - a*)
    k = math.sqrt(2 * n)
    xa, pa = 1 / k, -1j * math.sqrt(n / 2)            # coefficient of a
    xb, pb = 1 / k, 1j * math.sqrt(n / 2)             # coefficient of a*
    out = lambda x, p: math.sqrt(n / 2) * x + 1j * p / k
    alpha = out(M[0, 0] * xa + M[0, 1] * pa, M[1, 0] * xa + M[1, 1] * pa)
    beta = out(M[0, 0] * xb + M[0, 1] * pb, M[1, 0] * xb + M[1, 1] * pb)
    return alpha, beta, np.linalg.det(M)


def part_3():
    print("\n=== PART 3: quantum stack waves (Fock quantization in xi = sqrt(t) P) ===")
    t0, t1 = 1.0, 10.0
    ns = np.arange(1, 401)
    ab = [bogoliubov(int(n), t0, t1) for n in ns]
    betas = np.array([abs(b) for _, b, _ in ab])
    norm = max(abs(abs(a) ** 2 - abs(b) ** 2 - 1) for a, b, _ in ab)
    check("G13 Bogoliubov normalization |alpha|^2 - |beta|^2 = 1 for every mode", norm, 0, 1e-9)
    check("G14 evolution is symplectic (det = 1, constant Wronskian)", max(abs(dt - 1) for *_, dt in ab), 0, 1e-9)
    slope = np.polyfit(np.log(ns[50:]), np.log(betas[50:]), 1)[0]
    check("G15 particle-creation coefficients fall like |beta_n| ~ n^-2", slope, -2.0, 0.1)
    total = float(np.sum(betas ** 2))
    tail = float(np.sum(betas[200:] ** 2))
    check("G16 sum |beta_n|^2 converges (tail beyond n=200 is negligible): dynamics is unitary "
          "on one Fock space", tail / total, 0, 1e-6)
    RESULTS["sum_beta_sq_t1_to_t10"] = total
    RESULTS["beta_slope"] = float(slope)
    return ns, betas


# ---------------------------------------------------------------------------
# PART 4. Figures and the breathing-stack animation
# ---------------------------------------------------------------------------
def torus_xyz(Rh, z0, scale, nu=28, nv=40):
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, nu), np.linspace(0, 2 * np.pi, nv))
    r = scale / math.sqrt(Rh)            # equal embedded area for every layer: only shape varies
    R = Rh * r
    return (R + r * np.cos(u)) * np.cos(v), (R + r * np.cos(u)) * np.sin(v), z0 + r * np.sin(u)


def draw_stack(ax, t, nlayers=8, height=15.0):
    thetas = np.arange(nlayers) * 2 * np.pi / nlayers
    zs = proper_layer_positions(t, thetas) * height
    cmap = cm.coolwarm
    for th, z in zip(thetas, zs):
        Pv = P_field(t, th)
        X, Y, Z = torus_xyz(math.sqrt(1 + math.exp(2 * Pv)), z, 0.8)
        ax.plot_surface(X, Y, Z, color=cmap(0.5 + 0.5 * np.tanh(1.8 * Pv)), linewidth=0, alpha=0.95, shade=True)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_zlim(-0.8, height + 0.8)
    ax.set_box_aspect((1, 1, 3.2), zoom=1.35); ax.view_init(elev=32, azim=-60); ax.set_axis_off()


def part_4(ns, betas):
    print("\n=== PART 4: figures and animation ===")
    th = np.linspace(0, 2 * np.pi, 300)
    tt = np.linspace(0.02, 14, 500)
    T, TH = np.meshgrid(tt, th)
    Pm = P_field(T, TH)
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
    im = ax[0].pcolormesh(tt, th, np.exp(-Pm), cmap="coolwarm_r", shading="auto")
    fig.colorbar(im, ax=ax[0], label="Im tau of the layer  (= e^-P)")
    ax[0].set_xlabel("t  (areal time: every layer has area 4 pi^2 t)")
    ax[0].set_ylabel("theta  (height in the stack; 0 and 2pi are glued)")
    ax[0].set_title("Torus shape along the stack: gravitational standing waves")
    E = T * (P_t(T, TH) ** 2 + P_th(T, TH) ** 2)
    im2 = ax[1].pcolormesh(tt, th, E, cmap="magma", shading="auto")
    fig.colorbar(im2, ax=ax[1], label="lambda_t = t (P_t^2 + P_theta^2)")
    ax[1].set_xlabel("t"); ax[1].set_title("Gravitational-wave energy density along the stack")
    fig.tight_layout(); _credit(fig)
    fig.savefig(os.path.join(FIG, "G1_stack_waves.png"), dpi=150); plt.close(fig)

    fig = plt.figure(figsize=(15, 8.5))
    fig.subplots_adjust(left=0, right=1, bottom=0.02, top=0.86, wspace=0)
    for i, t in enumerate((0.05, 1.5, 3.5, 6.0, 11.0)):
        ax = fig.add_subplot(1, 5, i + 1, projection="3d")
        draw_stack(ax, t)
        ax.set_title(f"t = {t}", fontsize=10)
    fig.suptitle("Gowdy torus stack (space = 3-torus): each layer is a torus, the top glues to the bottom.\n"
                 "Colour/shape = Im tau of the layer; spacing = proper distance e^{lambda/4} t^{-1/4} d theta",
                 fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "G2_stack_snapshots.png"), dpi=140); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.loglog(ns, betas, ".", ms=3, label="|beta_n|, evolution t = 1 -> 10")
    ax.loglog(ns, betas[9] * (ns / 10.0) ** -2, "k--", lw=1, label="slope -2")
    ax.set_xlabel("mode number n along the stack"); ax.set_ylabel("|beta_n|")
    ax.set_title("Quantum stack waves: particle creation is square-summable\n=> unitary quantum evolution")
    ax.legend(); fig.tight_layout(); _credit(fig)
    fig.savefig(os.path.join(FIG, "G3_quantum_unitarity.png"), dpi=150); plt.close(fig)

    # animation (GIF via Pillow)
    fig = plt.figure(figsize=(5, 9))
    fig.subplots_adjust(left=0, right=1, bottom=0.02, top=0.95)
    ax = fig.add_subplot(111, projection="3d")
    times = np.concatenate([np.linspace(0.05, 2, 25), np.linspace(2, 12, 45)])

    def frame(k):
        ax.cla()
        draw_stack(ax, times[k])
        ax.set_title(f"Gowdy torus stack   t = {times[k]:.2f}", fontsize=10)
        return []
    _credit(fig)
    anim = animation.FuncAnimation(fig, frame, frames=len(times), blit=False)
    anim.save(os.path.join(FIG, "G4_breathing_stack.gif"), writer=animation.PillowWriter(fps=10))
    plt.close(fig)
    print("   wrote G1-G3 png and G4 gif")


if __name__ == "__main__":
    part_1(); part_2(); ns, betas = part_3(); part_4(ns, betas)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "gowdy_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
