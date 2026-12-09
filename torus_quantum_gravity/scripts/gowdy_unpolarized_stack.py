"""
The unpolarized Gowdy torus stack: both gravitational-wave polarizations, and the colour
imbalance of the author's wp' quadrant colouring.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, wp'
      quadrant colouring, meridian <-> parallel swap).

Metric (T^3 Gowdy, both polarizations):
    ds^2 = e^{lambda/2} t^{-1/2} (-dt^2 + dtheta^2) + t [ e^P (dsigma + Q ddelta)^2 + e^{-P} ddelta^2 ]
Layer theta is a flat torus with modulus  tau = Q + i e^{-P}:
    Q  = Re tau  (the twist, i.e. the second "cross" polarization),
    e^{-P} = Im tau (the shape, the "plus" polarization of the earlier stack).
Field equations (a wave map from the (t, theta) cylinder into the hyperbolic plane of tau):
    P_tt + P_t/t - P_thth = e^{2P} (Q_t^2 - Q_th^2)
    Q_tt + Q_t/t - Q_thth = -2 (P_t Q_t - P_th Q_th)
    lambda_t  = t [P_t^2 + P_th^2 + e^{2P} (Q_t^2 + Q_th^2)]
    lambda_th = 2 t [P_t P_th + e^{2P} Q_t Q_th]

Run:  python scripts/gowdy_unpolarized_stack.py   (writes figures/U*, data/unpolarized_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import RegularGridInterpolator

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_torus_stack import ricci, P_field, P_t as P_t_exact  # noqa: E402
from gowdy_quadrant_colouring import (wp_prime, quadrant, area_fractions, layer_zeta,  # noqa: E402
                                      COLORS)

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
CREDIT = ("© 2026 Shaimaa Said Soltan — unpolarized Gowdy torus stack with the author's wp' colouring "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def tall_axes(fig, cx, bottom, height):
    """3D axes draw into a square; make the box as wide as it is tall (in inches), centred at cx, so a
    tall stack is not clipped. Neighbouring boxes may overlap: they are transparent."""
    W, H = fig.get_size_inches()
    w = height * H / W
    ax = fig.add_axes([cx - w / 2, bottom, w, height], projection="3d")
    ax.set_facecolor("none")
    return ax


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# PART 1. Symbolic: the two-polarization stack solves the vacuum Einstein equations
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: Einstein equations with both polarizations ===")
    t, th, s, d = sp.symbols("t theta sigma delta", positive=True)
    X = [t, th, s, d]
    P, Q, lam = [sp.Function(n)(t, th) for n in ("P", "Q", "lam")]
    g = sp.zeros(4)
    g[0, 0] = -sp.exp(lam / 2) / sp.sqrt(t); g[1, 1] = sp.exp(lam / 2) / sp.sqrt(t)
    g[2, 2] = t * sp.exp(P); g[2, 3] = g[3, 2] = t * sp.exp(P) * Q
    g[3, 3] = t * (sp.exp(P) * Q ** 2 + sp.exp(-P))
    Ric, _ = ricci(g, X)
    Pt, Pth, Qt, Qth = sp.diff(P, t), sp.diff(P, th), sp.diff(Q, t), sp.diff(Q, th)
    E = sp.exp(2 * P)
    lt = t * (Pt ** 2 + Pth ** 2 + E * (Qt ** 2 + Qth ** 2))
    lth = 2 * t * (Pt * Pth + E * Qt * Qth)
    r2 = {sp.Derivative(lam, (t, 2)): sp.diff(lt, t), sp.Derivative(lam, (th, 2)): sp.diff(lth, th),
          sp.Derivative(lam, t, th): sp.diff(lt, th)}
    r1 = {sp.Derivative(lam, t): lt, sp.Derivative(lam, th): lth}
    wave = {sp.Derivative(P, (t, 2)): sp.diff(P, th, 2) - Pt / t + E * (Qt ** 2 - Qth ** 2),
            sp.Derivative(Q, (t, 2)): sp.diff(Q, th, 2) - Qt / t - 2 * (Pt * Qt - Pth * Qth)}
    nonzero = sum(int(sp.simplify(sp.expand(Ric[i, j].subs(r2).subs(r1).subs(wave))) != 0)
                  for i in range(4) for j in range(i, 4))
    check("U1 all 10 Ricci components vanish when (P, Q) obey the coupled wave equations and lambda its "
          "two constraint equations (vacuum Einstein, both polarizations)", nonzero, 0, 0)
    # Integrability of lambda: d/dth lambda_t = d/dt lambda_th on solutions
    integr = sp.simplify(sp.expand((sp.diff(lt, th) - sp.diff(lth, t)).subs(wave)))
    check("U2 the two lambda equations are compatible (lambda_t,th = lambda_th,t) exactly on solutions",
          int(integr != 0), 0, 0)
    # Layer modulus: the (sigma, delta) metric is t e^P |dsigma + tau ddelta|^2 with tau = Q + i e^{-P}
    p, q = sp.symbols("p q", real=True)
    tau = q + sp.I * sp.exp(-p)
    M = t * sp.exp(p) * sp.Matrix([[1, sp.re(tau)], [sp.re(tau), sp.Abs(tau) ** 2]])
    diff_ = (M - g[2:4, 2:4].subs({P: p, Q: q})).applyfunc(sp.simplify)
    check("U3 each layer is the flat torus t e^P |dsigma + tau ddelta|^2 with tau = Q + i e^{-P}",
          int(any(sp.simplify(v) != 0 for v in diff_)), 0, 0)


# ---------------------------------------------------------------------------
# PART 2. Pseudo-spectral evolution in theta, adaptive RK in t
# ---------------------------------------------------------------------------
T0 = 1.0
T_MIN, T_MAX = 0.1, 12.0


def _k(N):
    k = np.fft.rfftfreq(N, d=1.0 / N)
    k1 = 1j * k.copy(); k1[-1] = 0.0          # zero the Nyquist mode for the first derivative
    return k1, -k ** 2


def d_th(f, k1):
    return np.fft.irfft(k1 * np.fft.rfft(f), n=len(f))


def rhs_factory(N):
    k1, k2 = _k(N)

    def rhs(t, y):
        P, Q, Pi, Om = y[:N], y[N:2 * N], y[2 * N:3 * N], y[3 * N:4 * N]
        Pf, Qf = np.fft.rfft(P), np.fft.rfft(Q)
        Pth, Qth = np.fft.irfft(k1 * Pf, n=N), np.fft.irfft(k1 * Qf, n=N)
        Pthth, Qthth = np.fft.irfft(k2 * Pf, n=N), np.fft.irfft(k2 * Qf, n=N)
        E = np.exp(2 * P)
        dPi = -Pi / t + Pthth + E * (Om ** 2 - Qth ** 2)
        dOm = -Om / t + Qthth - 2 * (Pi * Om - Pth * Qth)
        # lambda along theta = 0 and theta = pi (for the path-independence check)
        lt = t * (Pi ** 2 + Pth ** 2 + E * (Om ** 2 + Qth ** 2))
        return np.concatenate([Pi, Om, dPi, dOm, [lt[0], lt[N // 2]]])
    return rhs


def initial_data(th, polarized=False):
    """Generic (no parity) data for both polarizations. One coefficient c of Q_t is solved for so that the
    gluing constraint  K = (t/2) oint lambda_theta = 0  holds; K is then conserved exactly by the evolution."""
    if polarized:
        return P_field(T0, th), 0 * th, P_t_exact(T0, th), 0 * th
    P = 0.45 * np.cos(th) + 0.25 * np.cos(2 * th + 0.7) - 0.15 * np.sin(3 * th)
    Pt = 0.30 * np.cos(th + 0.3) - 0.20 * np.cos(3 * th)
    Q = 0.20 + 0.70 * np.sin(th) + 0.25 * np.cos(2 * th - 0.4)
    Qt0 = 0.40 * np.sin(2 * th) - 0.15 * np.cos(th)
    shape = np.sin(th + 1.1)
    N = len(th); k1, _ = _k(N); E = np.exp(2 * P)
    K = lambda Qt: np.mean(Pt * d_th(P, k1) + E * Qt * d_th(Q, k1))
    c = -K(Qt0) / (K(Qt0 + shape) - K(Qt0))
    return P, Q, Pt, Qt0 + c * shape


def evolve(N, t_eval, polarized=False, rtol=1e-11, atol=1e-12):
    th = 2 * np.pi * np.arange(N) / N
    P, Q, Pt, Qt = initial_data(th, polarized)
    y0 = np.concatenate([P, Q, Pt, Qt, [0.0, 0.0]])
    rhs = rhs_factory(N)
    out = {}
    fwd = t_eval[t_eval >= T0]; bwd = t_eval[t_eval < T0][::-1]
    sols = []
    for span, te in (((T0, t_eval.max()), fwd), ((T0, t_eval.min()), bwd)):
        if len(te) == 0:
            continue
        s = solve_ivp(rhs, span, y0, t_eval=te, method="DOP853", rtol=rtol, atol=atol)
        assert s.success, s.message
        sols.append((s.t, s.y))
    ts = np.concatenate([x[0] for x in sols]); ys = np.concatenate([x[1] for x in sols], axis=1)
    order = np.argsort(ts)
    ts, ys = ts[order], ys[:, order]
    out.update(t=ts, th=th, P=ys[:N].T, Q=ys[N:2 * N].T, Pt=ys[2 * N:3 * N].T, Qt=ys[3 * N:4 * N].T,
               lam0=ys[4 * N], lampi=ys[4 * N + 1])
    return out


def charges(S, i):
    """theta-momentum K and the three SL(2,R) (hyperbolic-plane isometry) charges A, B, C."""
    N = len(S["th"]); k1, _ = _k(N); t = S["t"][i]
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    E = np.exp(2 * P)
    mean = lambda f: 2 * np.pi * np.mean(f)          # spectrally exact integral over the circle
    K = t * mean(Pi * d_th(P, k1) + E * Om * d_th(Q, k1))
    A = t * mean(E * Om)
    B = t * mean(E * Q * Om - Pi)
    C = t * mean((E * Q ** 2 - 1) * Om - 2 * Q * Pi)
    return np.array([K, A, B, C])


def lam_theta_integral(S, i, j_end):
    """int_0^{theta_j} lambda_theta dtheta, spectrally."""
    N = len(S["th"]); k1, _ = _k(N); t = S["t"][i]
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    f = 2 * t * (Pi * d_th(P, k1) + np.exp(2 * P) * Om * d_th(Q, k1))
    F = np.fft.rfft(f); k = np.fft.rfftfreq(N, 1.0 / N)
    th = S["th"][j_end]
    # antiderivative of the zero-mean Fourier series (mean is 0 by the gluing constraint)
    val = F[0].real / N * th
    for m in range(1, len(k)):
        c = F[m] / N * (1 if m == len(k) - 1 else 2)
        val += (c * (np.exp(1j * m * th) - 1) / (1j * m)).real
    return val


def part_2():
    print("\n=== PART 2: numerical evolution of the unpolarized stack ===")
    t_eval = np.unique(np.concatenate([np.geomspace(T_MIN, T0, 60), np.linspace(T0, T_MAX, 221)]))
    S = evolve(256, t_eval)
    S2 = evolve(512, t_eval)
    err = max(np.max(np.abs(S2["P"][:, ::2] - S["P"])), np.max(np.abs(S2["Q"][:, ::2] - S["Q"])))
    RESULTS["spectral_N256_vs_N512"] = float(err)
    check("U4 spectral convergence: N = 256 and N = 512 agree for all t in [0.1, 12]", err, 0, 1e-8)

    # polarized limit reproduces the exact Bessel standing waves of the earlier stack
    Sp = evolve(128, t_eval, polarized=True)
    errp = np.max(np.abs(Sp["P"] - P_field(Sp["t"][:, None], Sp["th"][None, :])))
    errq = np.max(np.abs(Sp["Q"]))
    check("U5 with Q = 0 the evolution reproduces the exact Bessel stack P = sum a_n J0(nt) cos(n theta)",
          errp, 0, 1e-8)
    check("U6 Q = 0 stays 0 (the polarized stack is a consistent truncation)", errq, 0, 1e-14)

    ch = np.array([charges(S, i) for i in range(len(S["t"]))])
    RESULTS["charges_at_t0"] = dict(zip("KABC", ch[np.argmin(abs(S["t"] - T0))].tolist()))
    check("U7 gluing constraint: theta-momentum K = (1/2) oint lambda_theta = 0 for all t",
          np.max(np.abs(ch[:, 0])), 0, 1e-9)
    for j, nm in ((1, "A (shift of Re tau)"), (2, "B (rescaling of tau)"), (3, "C (inversion of tau)")):
        drift = np.max(np.abs(ch[:, j] - ch[0, j]))
        check(f"U{7 + j} conserved hyperbolic-plane charge {nm}: drift over t in [0.1, 12]", drift, 0, 1e-8)
    # lambda is path independent: theta=0 -> pi by integrating lambda_t on two lines vs lambda_theta
    i_end = len(S["t"]) - 1; i0 = np.argmin(abs(S["t"] - T0))
    lhs = (S["lampi"][i_end] - S["lam0"][i_end]) - (S["lampi"][i0] - S["lam0"][i0])
    rhs = lam_theta_integral(S, i_end, 128) - lam_theta_integral(S, i0, 128)
    check("U11 lambda is single-valued: closing the loop (t: 1 -> 12) x (theta: 0 -> pi) gives zero",
          lhs - rhs, 0, 1e-7)
    RESULTS["tau_range"] = {"ReTau": [float(S["Q"].min()), float(S["Q"].max())],
                            "ImTau": [float(np.exp(-S["P"]).min()), float(np.exp(-S["P"]).max())]}
    return S


# ---------------------------------------------------------------------------
# PART 3. The colour imbalance: the author's colouring sees the second polarization
# ---------------------------------------------------------------------------
def fraction_table(n=200):
    """Quadrant area fractions on a (Re tau, ln Im tau) grid; periodic in Re tau with period 1."""
    x = np.linspace(-0.5, 0.5, 41)
    ly = np.linspace(math.log(0.12), math.log(3.0), 42)
    F = np.zeros((len(x), len(ly), 4))
    for i, a in enumerate(x):
        for j, b in enumerate(ly):
            F[i, j] = area_fractions(a + 1j * math.exp(b), n=n)
    return x, ly, F


def make_lookup(x, ly, F):
    interp = RegularGridInterpolator((x, ly), F, bounds_error=False, fill_value=None)

    def frac(tau):
        tau = np.asarray(tau)
        a = tau.real - np.floor(tau.real + 0.5)
        b = np.log(tau.imag)
        return interp(np.stack([a.ravel(), b.ravel()], -1)).reshape(tau.shape + (4,))
    return frac


def part_3(S):
    print("\n=== PART 3: colour imbalance from the second polarization ===")
    t1, t2 = 0.37 + 1.2j, 1.0j * 0.8
    f, fp = area_fractions(t1), area_fractions(t1 + 1)
    check("U12 colour fractions depend on the lattice, not the basis: tau -> tau + 1 leaves them unchanged",
          np.max(np.abs(f - fp)), 0, 2e-3)
    fr = area_fractions(-np.conj(t1))
    check("U13 mirror layer tau -> -conj(tau) (Q -> -Q) exchanges I <-> II and III <-> IV",
          np.max(np.abs(fr - f[[1, 0, 3, 2]])), 0, 2e-3)
    f_half = area_fractions(0.5 + 1.2j)
    check("U14 Re tau = 1/2 (the other mirror-symmetric lattice) is balanced again: 1/4 each",
          np.max(np.abs(f_half - 0.25)), 0, 2e-3)
    del t2

    print("   building the fraction table ...")
    x, ly, F = fraction_table()
    frac = make_lookup(x, ly, F)
    tau = S["Q"] + 1j * np.exp(-S["P"])
    FR = frac(tau)                                      # (nt, N, 4)
    imb = FR[..., 0] - FR[..., 1]                       # I - II: the colour imbalance
    RESULTS["max_imbalance_I_minus_II"] = float(np.max(np.abs(imb)))
    check("U15 the unpolarized stack has unequal colours: max |area(I) - area(II)| over layers and times > 0.02",
          float(np.max(np.abs(imb)) > 0.02), 1.0, 0)
    check("U16 ...while I = III and II = IV on every layer (wp' is odd)",
          np.max(np.abs(FR[..., 0] - FR[..., 2])), 0, 3e-3)
    i0 = np.argmin(abs(x)); bal = max(np.max(np.abs(F[i0, :, 0] - F[i0, :, 1])),
                                       np.max(np.abs(F[0, :, 0] - F[0, :, 1])))
    check("U17 imbalance vanishes for every Im tau exactly when Re tau = 0 or 1/2 (mod 1): it is a pure "
          "twist (second-polarization) effect", bal, 0, 3e-3)
    RESULTS["imbalance_vs_ReTau_at_ImTau_1"] = {
        f"{a:+.3f}": float(v) for a, v in zip(x[::5], (F[:, np.argmin(abs(ly)), 0] - F[:, np.argmin(abs(ly)), 1])[::5])}
    # direct evaluation agrees with the table on sample layers
    worst = 0
    for i in (5, 100, 250):
        for j in (17, 60, 200):
            worst = max(worst, np.max(np.abs(area_fractions(tau[i, j]) - FR[i, j])))
    check("U18 interpolated fraction table agrees with direct wp' colouring on sample layers", worst, 0, 6e-3)
    return frac, FR, imb


# ---------------------------------------------------------------------------
# PART 4. Figures
# ---------------------------------------------------------------------------
def layer_index(S, nlayers=8):
    N = len(S["th"])
    return (np.arange(nlayers) * N) // nlayers


def proper_positions(S, i, idx):
    """Proper distance along the stack from lambda_theta; normalised to 1."""
    N = len(S["th"]); k1, _ = _k(N); t = S["t"][i]
    P, Q, Pi, Om = S["P"][i], S["Q"][i], S["Pt"][i], S["Qt"][i]
    lth = 2 * t * (Pi * d_th(P, k1) + np.exp(2 * P) * Om * d_th(Q, k1))
    th = np.append(S["th"], 2 * np.pi)
    lam = S["lam0"][i] + cumulative_trapezoid(np.append(lth, lth[0]), th, initial=0)
    w = np.exp(lam / 4) * t ** -0.25
    z = cumulative_trapezoid(w, th, initial=0)
    return z[idx] / z[-1]


def layer_colours_tau(tau, nu=56, nv=84):
    """Author's B=0 torus drawn with R/r from Im tau; colours from Y = wp'(a + b tau) with the full tau."""
    Rh = math.sqrt(1 + 1 / tau.imag ** 2)
    u, v = np.meshgrid((np.arange(nu) + 0.5) * 2 * np.pi / nu, (np.arange(nv) + 0.5) * 2 * np.pi / nv,
                       indexing="ij")
    a, b = layer_zeta(u, v, Rh)
    z = (a - np.floor(a + 0.5)) + tau * (b - np.floor(b + 0.5))
    return u, v, Rh, quadrant(wp_prime(z, tau))


def draw_stack(ax, S, i, height=15.0):
    idx = layer_index(S)
    zs = proper_positions(S, i, idx) * height
    for j, z0 in zip(idx, zs):
        tau = S["Q"][i, j] + 1j * math.exp(-S["P"][i, j])
        u, v, Rh, C = layer_colours_tau(tau)
        r = 0.8 / math.sqrt(Rh); R = Rh * r
        X = (R + r * np.cos(u)) * np.cos(v); Y = (R + r * np.cos(u)) * np.sin(v); Z = z0 + r * np.sin(u)
        ax.plot_surface(X, Y, Z, facecolors=COLORS[C], rstride=1, cstride=1, linewidth=0,
                        antialiased=False, shade=True)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_zlim(-0.8, height + 0.8)
    ax.set_box_aspect((1, 1, 3.2), zoom=1.0); ax.view_init(elev=22, azim=-60); ax.set_axis_off()


def flat_layer(ax, tau, n=200):
    x, y = np.meshgrid((np.arange(n + 1)) / n - 0.5, (np.arange(n + 1)) / n - 0.5)
    xc, yc = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    C = quadrant(wp_prime(xc + yc * tau, tau))
    from matplotlib.colors import ListedColormap
    ax.pcolormesh(x + y * tau.real, y * tau.imag, C, cmap=ListedColormap(COLORS), vmin=-0.5, vmax=3.5,
                  shading="flat", rasterized=True)
    ax.set_aspect("equal"); ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.3, 1.3); ax.set_xticks([]); ax.set_yticks([])


def part_4(S, FR, imb):
    print("\n=== PART 4: figures ===")
    t, th = S["t"], S["th"]
    ext = (0, 2 * np.pi, t.min(), t.max())
    # U1: fields and imbalance over the (theta, t) cylinder
    fig, ax = plt.subplots(1, 3, figsize=(15, 5.4))
    TH, TT = np.meshgrid(np.append(th, 2 * np.pi), t)
    wrap = lambda A: np.concatenate([A, A[:, :1]], axis=1)
    for a_, A, ttl, cm in ((ax[0], np.exp(-S["P"]), "Im tau = e^{-P}  (shape, + polarization)", "viridis"),
                           (ax[1], S["Q"], "Re tau = Q  (twist, x polarization)", "RdBu_r"),
                           (ax[2], imb, "colour imbalance  area(I) - area(II)", "PuOr_r")):
        kw = {}
        if cm != "viridis":
            m = np.max(np.abs(A)); kw = dict(vmin=-m, vmax=m)
        pc = a_.pcolormesh(TH, TT, wrap(A), cmap=cm, shading="gouraud", **kw)
        fig.colorbar(pc, ax=a_, shrink=0.85)
        a_.set_title(ttl, fontsize=10); a_.set_xlabel("theta (layer)"); a_.set_ylabel("t")
        a_.set_yscale("log")
    fig.suptitle("Unpolarized Gowdy torus stack: the twist Re tau switches on the colour imbalance "
                 "of the author's wp' colouring", fontsize=11)
    fig.tight_layout(rect=(0, 0.02, 1, 0.94)); _credit(fig)
    fig.savefig(os.path.join(FIG, "U1_fields_and_imbalance.png"), dpi=140); plt.close(fig)

    # U2: flat (sheared) layers at three times
    idx = layer_index(S)
    times = (0.1, 1.0, 6.0)
    fig, axes = plt.subplots(3, 8, figsize=(16, 9.0))
    for row, tv in enumerate(times):
        i = int(np.argmin(abs(t - tv)))
        for c, j in enumerate(idx):
            tau = S["Q"][i, j] + 1j * math.exp(-S["P"][i, j])
            flat_layer(axes[row, c], tau)
            fr = FR[i, j]
            axes[row, c].set_title(f"layer {c}  tau={tau.real:+.2f}+{tau.imag:.2f}i\n"
                                   f"I {fr[0]:.3f} / II {fr[1]:.3f}", fontsize=7)
        axes[row, 0].set_ylabel(f"t = {t[i]:.2f}", fontsize=10)
    fig.suptitle("Each flat layer is a parallelogram (1, tau); the twist Re tau shears it and breaks the "
                 "1/4-1/4-1/4-1/4 balance (I = III, II = IV still)", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95), h_pad=2.2); _credit(fig)
    fig.savefig(os.path.join(FIG, "U2_sheared_layers.png"), dpi=140); plt.close(fig)

    # U3: 3D coloured stack snapshots
    fig = plt.figure(figsize=(15, 9))
    for k, tv in enumerate((0.1, 0.5, 1.0, 4.0, 11.0)):
        i = int(np.argmin(abs(t - tv)))
        a_ = tall_axes(fig, 0.1 + 0.2 * k, 0.03, 0.85)
        draw_stack(a_, S, i)
        fig.text(0.1 + 0.2 * k, 0.88, f"t = {t[i]:.2f}", ha="center", fontsize=11)
    fig.suptitle("Unpolarized Gowdy torus stack, author's colouring Y = wp'(a + b tau) with tau = Q + i e^{-P}\n"
                 "torus shape shows Im tau; the colours also carry Re tau (the second polarization)", fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "U3_unpolarized_coloured_stack.png"), dpi=140); plt.close(fig)

    # U4: animation
    fig = plt.figure(figsize=(5, 9))
    a_ = tall_axes(fig, 0.5, 0.04, 0.9)
    ttl = fig.text(0.5, 0.965, "", ha="center", fontsize=10)
    frames = np.unique(np.concatenate([np.arange(0, 60, 3), np.arange(60, len(t), 5)]))

    def frame(k):
        a_.cla(); a_.set_facecolor("none"); draw_stack(a_, S, frames[k])
        ttl.set_text(f"Unpolarized Gowdy torus stack   t = {t[frames[k]]:.2f}")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(frames), blit=False).save(
        os.path.join(FIG, "U4_unpolarized_breathing_stack.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote U1-U3 png and U4 gif")


if __name__ == "__main__":
    part_1()
    S = part_2()
    frac, FR, imb = part_3(S)
    part_4(S, FR, imb)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "unpolarized_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
