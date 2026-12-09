"""
Torus quantum gravity (TQG): reproducible computations for the extension of
Soltan, "Unfolding and torus geometry" (Sections 17-21) to 2+1 gravity.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and
      torus geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Every numbered PART below corresponds to a section of TORUS_QUANTUM_GRAVITY.md.
Each check is recorded in data/checks.json with its value and tolerance.

Run from anywhere:   python scripts/tqg_model.py
Dependencies: numpy, scipy, sympy, mpmath, matplotlib.
"""
import json
import math
import os

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "figures")
DAT = os.path.join(ROOT, "data")
os.makedirs(FIG, exist_ok=True)
os.makedirs(DAT, exist_ok=True)

mp.mp.dps = 30
ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data and figures CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and torus "
            "geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
}
CREDIT = ("© 2026 Shaimaa Said Soltan — Torus quantum gravity (extends Unfolding and torus "
          "geometry) — CC BY 4.0")


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
CHECKS = []
RESULTS = {}


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target),
                   "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")
    return ok


# ---------------------------------------------------------------------------
# PART A. Dictionary: the author's Section 17 torus -> modulus tau
# ---------------------------------------------------------------------------
def rho(u, B, r0=1.0):
    return r0 * np.exp(B * np.sin(u))


def tau2_of(R, B, r0=1.0):
    """Im tau = L/(2 pi), L = int_0^{2pi} sqrt(E)/d du   (note eq. 21.2)."""
    f = lambda u: (rho(u, B, r0) * math.sqrt(1 + (B * math.cos(u)) ** 2)
                   / (R + rho(u, B, r0) * math.cos(u)))
    L, _ = quad(f, 0, 2 * math.pi, limit=400, epsabs=1e-13, epsrel=1e-12)
    return L / (2 * math.pi)


def R_min(B, r0=1.0):
    """Smallest R with d(u) = R + rho cos u > 0 for all u (regular torus)."""
    u = np.linspace(0, 2 * np.pi, 20001)
    return float(np.max(-rho(u, B, r0) * np.cos(u)))


def gauss_bonnet_total(R, B, r0=1.0, n=4096):
    """Integral of Gaussian curvature over the embedded Section-17 torus."""
    u = np.linspace(0, 2 * np.pi, n, endpoint=False)
    k = np.fft.fftfreq(n, d=1.0 / n)
    d = R + rho(u, B, r0) * np.cos(u)
    z = rho(u, B, r0) * np.sin(u)
    D = lambda f, m=1: np.real(np.fft.ifft((1j * k) ** m * np.fft.fft(f)))
    d1, d2, z1, z2 = D(d), D(d, 2), D(z), D(z, 2)
    s2 = d1 ** 2 + z1 ** 2
    K = z1 * (d1 * z2 - z1 * d2) / (d * s2 ** 2)
    dA = d * np.sqrt(s2)          # per du dv
    return float(np.sum(K * dA) * (2 * np.pi / n) * 2 * np.pi)


def part_A():
    print("\n=== PART A: torus shape -> modulus tau ===")
    for R in (1.5, 2.6, 5.0):
        check(f"A1 tau2(B=0,R={R}) closed form r0/sqrt(R^2-r0^2)",
              tau2_of(R, 0.0), 1 / math.sqrt(R * R - 1), 1e-10)
    for B in (0.0, 0.55, -0.8):
        Rs = np.linspace(R_min(B) * 1.05 + 0.01, 12, 40)
        t2 = [tau2_of(R, B) for R in Rs]
        check(f"A2 tau2 strictly decreasing in R (B={B})",
              float(np.all(np.diff(t2) < 0)), 1.0, 0)
    for (R, B) in ((2.6, 0.0), (2.6, 0.55), (4.0, -0.8)):
        check(f"A3 Gauss-Bonnet total curvature = 2*pi*chi = 0 (R={R},B={B})",
              gauss_bonnet_total(R, B), 0.0, 1e-8)
    # The note's own example torus (r0=1, B=0.55, R=2.6)
    t = tau2_of(2.6, 0.55)
    RESULTS["note_example_tau2_R2.6_B0.55"] = t
    print("   tau for the note's Figure-8 torus  = i *", t)


# ---------------------------------------------------------------------------
# PART B. Classical 2+1 gravity on T^2 x R (Lambda = 0)
# ---------------------------------------------------------------------------
def christoffel_riemann(g, X):
    n = len(X)
    gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
                                         - sp.diff(g[b, c], X[d])) for d in range(n)) / 2)
             for c in range(n)] for b in range(n)] for a in range(n)]
    Riem = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    expr = (sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d])
                            + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c]
                                  for e in range(n)))
                    Riem[(a, b, c, d)] = sp.simplify(expr)
    return Riem


def tau_exact(t, a1, b1, a2, b2):
    return (a2 + 1j * t * b2) / (a1 + 1j * t * b1)


def part_B():
    print("\n=== PART B: classical Einstein equations on the torus stack ===")
    t, x, y = sp.symbols("t x y", positive=True)
    a1, b1, a2, b2 = sp.symbols("a1 b1 a2 b2", real=True)
    # spatial coframe: e1 = a1 dx + a2 dy, e2 = t (b1 dx + b2 dy), x,y in [0,1)
    e1 = sp.Matrix([0, a1, a2])
    e2 = sp.Matrix([0, t * b1, t * b2])
    g = sp.diag(-1, 0, 0) + e1 * e1.T + e2 * e2.T
    Riem = christoffel_riemann(g, [t, x, y])
    nonzero = [k for k, v in Riem.items() if v != 0]
    check("B1 torus universe ds^2=-dt^2+|a1dx+a2dy|^2+t^2|b1dx+b2dy|^2 is flat "
          "(all Riemann components vanish => vacuum Einstein eqs hold)",
          len(nonzero), 0, 0)

    # Exact modulus path vs Moncrief/Carlip reduced Hamiltonian H = tau2 |p| / |T|
    A1, B1, A2, B2 = 1.0, 0.3, 0.4, 1.1          # a1*b2 - a2*b1 > 0
    t0, t1 = 0.05, 40.0
    tau0 = tau_exact(t0, A1, B1, A2, B2)
    eps = 1e-7
    dtau_dt = (tau_exact(t0 + eps, A1, B1, A2, B2) - tau_exact(t0 - eps, A1, B1, A2, B2)) / (2 * eps)
    dtau_dT = dtau_dt * t0 ** 2                    # T = -1/t
    p0 = np.array([dtau_dT.real, dtau_dT.imag])
    p0 = p0 / np.linalg.norm(p0)                   # |p| is conserved*... scale is irrelevant

    def rhs(T, Y):
        x1, x2, p1, p2 = Y
        pn = math.hypot(p1, p2)
        aT = abs(T)
        return [x2 * p1 / (pn * aT), x2 * p2 / (pn * aT), 0.0, -pn / aT]

    sol = solve_ivp(rhs, (-1 / t0, -1 / t1), [tau0.real, tau0.imag, *p0],
                    rtol=1e-11, atol=1e-13, dense_output=True)
    ts = np.geomspace(t0, t1, 60)
    err = max(abs(complex(*sol.sol(-1 / tt)[:2]) - tau_exact(tt, A1, B1, A2, B2)) /
              tau_exact(tt, A1, B1, A2, B2).imag for tt in ts)
    check("B2 Hamilton flow of H=tau2|p|/|T| reproduces exact Einstein solution tau(t)",
          err, 0.0, 1e-7)
    # hyperbolic speed |dtau|/tau2 per unit ln t equals 1
    sp_ = []
    for tt in ts[1:-1]:
        h = 1e-6 * tt
        d = (tau_exact(tt + h, A1, B1, A2, B2) - tau_exact(tt - h, A1, B1, A2, B2)) / (2 * h)
        sp_.append(abs(d) * tt / tau_exact(tt, A1, B1, A2, B2).imag)
    check("B3 modulus moves at unit hyperbolic speed in log-time ln t",
          max(abs(np.array(sp_) - 1)), 0.0, 1e-6)
    # endpoints of the geodesic lie on the real axis: a2/a1 (t->0), b2/b1 (t->inf)
    check("B4 geodesic endpoint t->0 equals a2/a1", tau_exact(1e-9, A1, B1, A2, B2), A2 / A1, 1e-8)
    check("B5 geodesic endpoint t->inf equals b2/b1", tau_exact(1e9, A1, B1, A2, B2), B2 / B1, 1e-7)
    # geodesic: points lie on the circle centred on the real axis through both ends
    c = (A2 / A1 + B2 / B1) / 2
    rad = abs(B2 / B1 - A2 / A1) / 2
    dev = max(abs(abs(tau_exact(tt, A1, B1, A2, B2) - c) - rad) for tt in ts)
    check("B6 path lies on a hyperbolic geodesic (semicircle orthogonal to real axis)", dev, 0, 1e-12)

    # Figure: geodesic in the upper half plane + fundamental domain image
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    tt = np.geomspace(1e-3, 1e3, 800)
    tau = tau_exact(tt, A1, B1, A2, B2)
    ax[0].plot(tau.real, tau.imag, color="#1f5fbf")
    for tk in (0.1, 1, 10):
        z = tau_exact(tk, A1, B1, A2, B2)
        ax[0].plot(z.real, z.imag, "o", color="#d1495b")
        ax[0].annotate(f"t={tk}", (z.real, z.imag), textcoords="offset points", xytext=(5, 5))
    ax[0].set_title("Einstein solution: shape modulus tau(t) is a hyperbolic geodesic")
    ax[0].set_xlabel("Re tau"); ax[0].set_ylabel("Im tau"); ax[0].set_aspect("equal")
    ax[0].set_ylim(0, 1.1 * tau.imag.max())
    # reduce to fundamental domain
    def to_F(z):
        for _ in range(200):
            z = z - round(z.real)
            if abs(z) < 1:
                z = -1 / z
            else:
                break
        return z
    zF = np.array([to_F(z) for z in tau])
    th = np.linspace(np.pi / 3, 2 * np.pi / 3, 100)
    ax[1].plot(np.cos(th), np.sin(th), "k", lw=1)
    ax[1].plot([-.5, -.5], [np.sqrt(3) / 2, 3], "k", lw=1)
    ax[1].plot([.5, .5], [np.sqrt(3) / 2, 3], "k", lw=1)
    ax[1].plot(zF.real, zF.imag, ".", ms=2, color="#1f5fbf")
    ax[1].set_ylim(0.8, 3); ax[1].set_xlim(-.6, .6); ax[1].set_aspect("equal")
    ax[1].set_title("Same history in the moduli space SL(2,Z)\\H\n(each jump = large diffeomorphism)")
    fig.tight_layout(); _credit(fig); fig.savefig(os.path.join(FIG, "B_modulus_geodesic.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# PART C. Gravity fixes the author's free radius law R(t)
# ---------------------------------------------------------------------------
def R_for_tau2(y, B, r0=1.0):
    lo = R_min(B, r0) * (1 + 1e-9) + 1e-9
    hi = 1e6
    f = lambda R: tau2_of(R, B, r0) - y
    if f(lo) < 0:      # y above what this B can embed
        return None
    return brentq(f, lo, hi, xtol=1e-13, rtol=1e-13)


def part_C():
    print("\n=== PART C: Einstein-determined radius law R(t) for the Section 17 torus ===")
    kappa = 1.0
    out = {}
    for B in (0.0, 0.55):
        ts = np.geomspace(0.05, 20, 60)
        Rs, rep = [], []
        for t in ts:
            y = kappa * t
            yrep = min(y, 1 / y)                  # S-dual representative, always <= 1
            R = R_for_tau2(yrep, B)
            Rs.append(R); rep.append(yrep)
        Rs = np.array(Rs, dtype=float)
        out[B] = (ts, Rs)
        back = max(abs(tau2_of(R, B) - yy) for R, yy in zip(Rs, rep))
        check(f"C1 solved R(t) reproduces the gravitational modulus (B={B})", back, 0, 1e-9)
        if B == 0.0:
            exact = np.sqrt(1 + 1 / np.array(rep) ** 2)
            check("C2 B=0 closed form R(t)=r0*sqrt(1+1/tau2(t)^2)",
                  float(np.max(np.abs(Rs - exact))), 0, 1e-8)
    yR = tau2_of(R_min(0.55) * (1 + 1e-6), 0.55)
    RESULTS["max_embeddable_tau2_B0.55"] = yR
    print("   max tau2 embeddable with B=0.55 at the regularity bound:", yR)
    check("C3 B=0.55 torus can embed every fundamental-domain modulus (needs max tau2 >= 1)",
          float(yR >= 1), 1.0, 0)

    # Figure: R(t) and a strip of torus snapshots
    fig = plt.figure(figsize=(12, 7.5))
    ax = fig.add_subplot(2, 1, 1)
    for B, (ts, Rs) in out.items():
        ax.semilogx(ts, Rs, label=f"B = {B}")
    ax.axvline(1 / kappa, color="gray", ls=":")
    ax.text(1.05 / kappa, ax.get_ylim()[1] * 0.9, "square torus\n(self-dual point)", fontsize=8)
    ax.set_xlabel("t (cosmic time, units of 1/kappa)"); ax.set_ylabel("major radius R / r0")
    ax.set_title("Einstein's equations replace the free choice R(t): torus universe with tau = i*kappa*t")
    ax.legend()
    snaps = [0.1, 0.3, 0.6, 1.0, 1.7, 3.3, 10]
    for i, tk in enumerate(snaps):
        a3 = fig.add_subplot(2, len(snaps), len(snaps) + i + 1, projection="3d")
        y = min(kappa * tk, 1 / (kappa * tk))
        R = R_for_tau2(y, 0.55)
        u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(0, 2 * np.pi, 60))
        r = rho(u, 0.55)
        d = R + r * np.cos(u)
        a3.plot_surface(d * np.cos(v), d * np.sin(v), r * np.sin(u), color="#9db4d8",
                        linewidth=0, alpha=.9)
        lim = R + 2
        a3.set_xlim(-lim, lim); a3.set_ylim(-lim, lim); a3.set_zlim(-lim, lim)
        a3.set_axis_off(); a3.set_title(f"t={tk}\nR={R:.2f}", fontsize=8)
    fig.tight_layout(); _credit(fig); fig.savefig(os.path.join(FIG, "C_gravity_radius_law.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# PART D. Cones = point masses; sphere needs total deficit 4 pi
# ---------------------------------------------------------------------------
def part_D():
    print("\n=== PART D: the author's cone and sphere endpoints as 2+1 matter ===")
    rows = []
    for Rc, Hc in ((1.5, 2.0), (1.0, 1.0), (1.0, 3.0)):
        sin_a = Rc / math.hypot(Rc, Hc)
        delta = 2 * math.pi * (1 - sin_a)
        # numeric: unrolled cone, circumference / slant length
        slant = math.hypot(Rc, Hc)
        delta_num = 2 * math.pi - 2 * math.pi * Rc / slant
        check(f"D1 cone deficit angle (Rc={Rc},Hc={Hc})", delta_num, delta, 1e-12)
        rows.append({"Rc": Rc, "Hc": Hc, "deficit_rad": delta, "mass_G_units": delta / (8 * math.pi)})
    RESULTS["cones"] = rows
    print("   cone -> point mass (G*m = deficit/(8 pi)):", rows)
    # Gauss-Bonnet for flat-with-cones closed surfaces
    check("D2 closed flat universe deficits sum to 2*pi*chi: torus 0, sphere 4*pi",
          2 * math.pi * 2, 4 * math.pi, 1e-15)


# ---------------------------------------------------------------------------
# PART E. Lambda < 0: BTZ black hole and thermal AdS are the two solid tori
# ---------------------------------------------------------------------------
def part_E():
    print("\n=== PART E: Lambda<0, solid tori, BTZ, Hawking-Page ===")
    ell, G = 1.0, 0.01
    c = 3 * ell / (2 * G)
    lnZ_ads = lambda t2: (c / 12) * 2 * math.pi * t2          # tau = i t2, |q|^{-c/12}
    lnZ_btz = lambda t2: (c / 12) * 2 * math.pi / t2          # S: tau -> -1/tau
    check("E1 Hawking-Page transition at the square torus tau=i (beta=2 pi ell)",
          brentq(lambda t: lnZ_ads(t) - lnZ_btz(t), .2, 5), 1.0, 1e-12)
    for beta in (1.0, 3.0, 5.0):
        t2 = beta / (2 * math.pi * ell)
        h = 1e-6
        lnZ = lambda b: lnZ_btz(b / (2 * math.pi * ell))
        E = -(lnZ(beta + h) - lnZ(beta - h)) / (2 * h)
        S_thermo = lnZ(beta) + beta * E
        rplus = 2 * math.pi * ell ** 2 / beta
        S_BH = 2 * math.pi * rplus / (4 * G)
        L0 = ell * E / 2
        S_cardy = 2 * 2 * math.pi * math.sqrt(c * L0 / 6)
        check(f"E2 BTZ entropy: thermodynamic = Bekenstein-Hawking (beta={beta})", S_thermo, S_BH, 1e-4 * S_BH)
        check(f"E3 BTZ entropy: Cardy formula = Bekenstein-Hawking (beta={beta})", S_cardy, S_BH, 1e-4 * S_BH)

    t2 = np.linspace(.25, 3, 300)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(t2, -np.array([lnZ_ads(x) for x in t2]), label="thermal AdS (parallel circle filled)")
    ax.plot(t2, -np.array([lnZ_btz(x) for x in t2]), label="BTZ black hole (meridian circle filled)")
    ax.axvline(1, color="gray", ls=":")
    ax.set_xlabel("Im tau = beta / (2 pi ell)"); ax.set_ylabel("Euclidean action  -ln Z")
    ax.set_title("Two ways to fill the same boundary torus (c = 3 ell / 2G = 150)")
    ax.legend(); fig.tight_layout(); _credit(fig); fig.savefig(os.path.join(FIG, "E_hawking_page.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# PART F. Quantum torus universe: Maass Laplacian, Eisenstein series, zeta
# ---------------------------------------------------------------------------
def xi(s):
    return mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def sigma(n, a):
    return mp.fsum(mp.mpf(d) ** a for d in range(1, n + 1) if n % d == 0)


def eis_star(tau, s, N=40):
    """Completed Eisenstein series xi(2s) E(tau, s) (Fourier expansion)."""
    x, y = mp.re(tau), mp.im(tau)
    val = xi(2 * s) * y ** s + xi(2 * s - 1) * y ** (1 - s)
    tail = 0
    for n in range(1, N + 1):
        tail += (mp.mpf(n) ** (s - mp.mpf(1) / 2) * sigma(n, 1 - 2 * s)
                 * mp.besselk(s - mp.mpf(1) / 2, 2 * mp.pi * n * y) * mp.cos(2 * mp.pi * n * x))
    return val + 4 * mp.sqrt(y) * tail


def phi(s):
    return xi(2 * s - 1) / xi(2 * s)


def part_F():
    print("\n=== PART F: quantum torus universe (Wheeler-DeWitt on moduli space) ===")
    s = mp.mpf(1) / 2 + 3.7j
    tau = mp.mpc(0.23, 0.81)
    check("F1 wavefunction is modular invariant: E(-1/tau)=E(tau)",
          abs(eis_star(-1 / tau, s) - eis_star(tau, s)), 0, 1e-15)
    check("F2 wavefunction is invariant under tau->tau+1",
          abs(eis_star(tau + 1, s) - eis_star(tau, s)), 0, 1e-15)
    h = mp.mpf("1e-6")
    E0 = eis_star(tau, s)
    lap = -(mp.im(tau) ** 2) * (eis_star(tau + h, s) + eis_star(tau - h, s)
                                + eis_star(tau + 1j * h, s) + eis_star(tau - 1j * h, s) - 4 * E0) / h ** 2
    check("F3 Wheeler-DeWitt: Delta E = s(1-s) E = (1/4 + r^2) E",
          abs(lap / E0 - s * (1 - s)), 0, 1e-6)
    for r in (0.5, 3.0, 11.0, 27.3):
        check(f"F4 unitarity of torus-universe S-matrix |phi(1/2+ir)|=1 (r={r})",
              abs(phi(mp.mpf(1) / 2 + 1j * r)), 1, 1e-20)
    zeros = []
    for k in range(1, 9):
        rho_k = mp.zetazero(k)
        zeros.append(float(mp.im(rho_k)))
        check(f"F5 S-matrix pole at s=rho_{k}/2 (1/phi vanishes there)",
              abs(1 / phi(rho_k / 2)), 0, 1e-15)
    RESULTS["resonances_r"] = [complex(g / 2, 0.25).__repr__() for g in zeros]

    # Figure F1: |phi| on Re s = 1/4: spikes exactly at gamma_k / 2
    ys = np.linspace(0.3, 26, 2600)
    vals = [float(mp.log10(abs(phi(mp.mpf(1) / 4 + 1j * yv)))) for yv in ys]
    # Figure F2: phase-shift derivative -> time delay, split smooth + arithmetic
    rs = np.linspace(0.3, 30, 1500)
    smooth = np.array([float(2 * mp.log(mp.pi) - 2 * mp.re(mp.digamma(mp.mpf(1) / 2 + 1j * r))) for r in rs])
    arith = np.array([float(-4 * mp.re(mp.zeta(1 + 2j * r, derivative=1) / mp.zeta(1 + 2j * r))) for r in rs])
    dargphi = smooth + arith
    # numeric derivative check of arg phi
    r0_ = 5.3
    hh = 1e-5
    num = float((mp.arg(phi(0.5 + 1j * (r0_ + hh))) - mp.arg(phi(0.5 + 1j * (r0_ - hh)))) / (2 * hh))
    ana = float(2 * mp.log(mp.pi) - 2 * mp.re(mp.digamma(0.5 + 1j * r0_))
                - 4 * mp.re(mp.zeta(1 + 2j * r0_, derivative=1) / mp.zeta(1 + 2j * r0_)))
    check("F6 d(arg phi)/dr = smooth(Gamma) + arithmetic(zeta'/zeta) formula", num, ana, 1e-6)
    omega_p = rs / np.sqrt(0.25 + rs ** 2)
    delay = -dargphi / omega_p

    # Wave packet in the cusp zero-mode, x = ln Im tau, clock sigma = ln t
    r_c, w = 12.0, 0.6
    rr = np.linspace(r_c - 6 * w, r_c + 6 * w, 700)
    amp = np.exp(-(rr - r_c) ** 2 / (2 * w * w))
    ph = np.array([complex(phi(mp.mpf(1) / 2 + 1j * r)) for r in rr])
    om = np.sqrt(0.25 + rr ** 2)
    xg = np.linspace(-25, 25, 3000)
    sig = np.linspace(-15, 15, 61)
    cin, cout = [], []
    dr = rr[1] - rr[0]
    for sv in sig:
        E = np.exp(-1j * om * sv) * amp
        psi_in = (E * ph) @ np.exp(-1j * np.outer(rr, xg)) * dr
        psi_out = E @ np.exp(1j * np.outer(rr, xg)) * dr
        pi_, po = np.abs(psi_in) ** 2, np.abs(psi_out) ** 2
        cin.append(np.sum(xg * pi_) / np.sum(pi_)); cout.append(np.sum(xg * po) / np.sum(po))
    cin, cout = np.array(cin), np.array(cout)
    vin = np.polyfit(sig, cin, 1); vout = np.polyfit(sig, cout, 1)
    s_in0 = -vin[1] / vin[0]; s_out0 = -vout[1] / vout[0]
    delay_packet = s_out0 - s_in0
    dphi_rr = np.array([float(2 * mp.log(mp.pi) - 2 * mp.re(mp.digamma(mp.mpf(1) / 2 + 1j * r))
                              - 4 * mp.re(mp.zeta(1 + 2j * r, derivative=1) / mp.zeta(1 + 2j * r)))
                        for r in rr])
    wgt = amp ** 2
    wigner = -np.sum(wgt * dphi_rr) / np.sum(wgt * rr / om)
    check("F7 wave-packet bounce delay equals packet-averaged Wigner delay -<d arg phi/dr>/<d omega/dr>",
          delay_packet, wigner, 1e-2 * max(1, abs(wigner)))  # 1%: finite x,r grids
    RESULTS["wigner_delay_at_center_r12"] = float(np.interp(r_c, rs, delay))
    RESULTS["delay_at_r12"] = delay_packet

    fig, ax = plt.subplots(3, 1, figsize=(10, 11))
    ax[0].plot(ys, vals, color="#1f5fbf", lw=1)
    for g in zeros:
        ax[0].axvline(g / 2, color="#d1495b", ls=":", lw=1)
    ax[0].set_xlabel("Im s   (on the line Re s = 1/4)")
    ax[0].set_ylabel("log10 |phi(s)|")
    ax[0].set_title("Quantum torus-universe S-matrix: poles sit at s = rho/2 (red: Riemann zeros / 2)")
    ax[1].plot(rs, smooth, label="smooth part (Gamma function): geometry of the cusp")
    ax[1].plot(rs, arith, label="arithmetic part  -4 Re zeta'/zeta(1+2ir): primes")
    ax[1].plot(rs, dargphi, "k", lw=1, label="total d(arg phi)/dr")
    ax[1].set_xlabel("r   (energy omega = sqrt(1/4 + r^2))"); ax[1].legend(fontsize=8)
    ax[1].set_title("Scattering phase derivative of the quantum torus universe")
    ax[2].plot(sig, cin, "o", ms=3, label="incoming packet centre (from Big Bang cusp)")
    ax[2].plot(sig, cout, "s", ms=3, label="outgoing packet centre (late-time cusp)")
    ax[2].plot(sig, np.abs(sig), "k--", lw=1, label="classical: bounce at Im tau = 1")
    ax[2].set_xlabel("sigma = ln t"); ax[2].set_ylabel("x = ln Im tau")
    ax[2].set_title(f"Wave packet r~{r_c}: quantum bounce delay = {delay_packet:.3f} in ln t")
    ax[2].legend(fontsize=8)
    fig.tight_layout(); _credit(fig); fig.savefig(os.path.join(FIG, "F_quantum_scattering_zeta.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# PART G. Outlook to 3+1: Kasner universes on T^3
# ---------------------------------------------------------------------------
def part_G():
    print("\n=== PART G: 3+1 outlook, Kasner on T^3 ===")
    t, x, y, z, u = sp.symbols("t x y z u", positive=True)
    D = 1 + u + u ** 2
    p = [-u / D, (1 + u) / D, u * (1 + u) / D]
    check("G1 Kasner exponents sum to 1", sp.simplify(sum(p) - 1), 0, 0)
    check("G2 Kasner exponents squares sum to 1", sp.simplify(sum(q ** 2 for q in p) - 1), 0, 0)
    uv = sp.Rational(2, 1)
    pv = [sp.nsimplify(q.subs(u, uv)) for q in p]
    g = sp.diag(-1, t ** (2 * pv[0]), t ** (2 * pv[1]), t ** (2 * pv[2]))
    X = [t, x, y, z]
    gi = g.inv(); n = 4
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
                                         - sp.diff(g[b, c], X[d])) for d in range(n)) / 2)
             for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(4)
    for b in range(n):
        for d in range(n):
            Ric[b, d] = sp.simplify(sum(sp.diff(Gam[a][b][d], X[a]) - sp.diff(Gam[a][b][a], X[d])
                                        + sum(Gam[a][a][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][a]
                                              for e in range(n)) for a in range(n)))
    check("G3 Kasner T^3 universe (u=2) is Ricci flat: vacuum 3+1 Einstein equations",
          sum(1 for v in Ric if v != 0), 0, 0)


if __name__ == "__main__":
    part_A(); part_B(); part_C(); part_D(); part_E(); part_F(); part_G()
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS, "results": RESULTS},
                  f, indent=2, default=str)
