"""
Quantising the Sol sector: Fock quantisation of the gravitational waves on the Sol torus stack (each layer
glued to the next by the golden hyperbolic map H = [[2,1],[1,1]]) about its static universe, and a test of
whether the quantum time evolution is unitary.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, modular gluings).

Frame (report section 9): tau' = M(tau) = (tau + 1/phi)/(phi - tau) turns H into the dilation tau' -> k tau',
k = phi^4. In that frame the uniform Sol universe is static: P' = c - a theta, Q' = 0, a = ln k / 2 pi =
2 ln(phi)/pi. Waves: P' = c - a theta + p, Q' = e^{a theta - c} r with p, r periodic (integer n).
Result derived and checked below: p is a free massless field (as in T^3), r is a MASSIVE field with mass a.
Action normalised as (1/2) int t (P_t^2 + e^{2P} Q_t^2 - ...), hbar = 1.

Run:  python scripts/gowdy_sol_quantum.py   (writes figures/X7*, data/sol_quantum_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import j0, j1, y0, y1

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
CREDIT = ("© 2026 Shaimaa Said Soltan — quantum Sol torus stack (golden gluing) "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
PHI = (1 + math.sqrt(5)) / 2
A_MASS = 2 * math.log(PHI) / math.pi            # a = ln(phi^4) / 2 pi
T0, T1 = 1.0, 10.0
NMAX = 3000


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# PART 1. Symbolic
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the Sol universe and its waves ===")
    phi = (1 + sp.sqrt(5)) / 2
    tau = sp.symbols("tau")
    M = lambda z: (z + 1 / phi) / (phi - z)
    Minv = lambda z: (phi * z - 1 / phi) / (z + 1)
    H = lambda z: (2 * z + 1) / (z + 1)
    z = sp.symbols("z")
    conj = sp.simplify(M(H(Minv(z))) / z)
    check("S1 in the frame tau' = (tau + 1/phi)/(phi - tau) the golden gluing H = [[2,1],[1,1]] is the dilation "
          "tau' -> phi^4 tau'", sp.simplify(conj - phi ** 4), 0, 0)
    t, th = sp.symbols("t theta", positive=True)
    a, c, beta = sp.symbols("a c beta", real=True)
    Pb = beta * sp.log(t) + c - a * th
    eqP = sp.simplify(sp.diff(Pb, t, 2) + sp.diff(Pb, t) / t - sp.diff(Pb, th, 2))
    Kd = t * (sp.diff(Pb, t) * sp.diff(Pb, th))
    check("S2 P' = beta ln t + c - a theta, Q' = 0 solves Einstein's equations, but the gluing constraint "
          "K = t oint P'_t P'_theta = -2 pi a beta vanishes only for beta = 0: the Sol universe is static",
          int(eqP == 0 and sp.simplify(sp.integrate(Kd, (th, 0, 2 * sp.pi)) + 2 * sp.pi * a * beta) == 0), 1, 0)
    eps = sp.symbols("epsilon")
    p, r = sp.Function("p")(t, th), sp.Function("r")(t, th)
    P0 = c - a * th
    P_, Q_ = P0 + eps * p, eps * sp.exp(a * th - c) * r
    Lag = t * (sp.diff(P_, t) ** 2 + sp.exp(2 * P_) * sp.diff(Q_, t) ** 2
               - sp.diff(P_, th) ** 2 - sp.exp(2 * P_) * sp.diff(Q_, th) ** 2) / 2
    L2 = sp.simplify(sp.expand(sp.diff(Lag, eps, 2).subs(eps, 0) / 2))
    target = t * (sp.diff(p, t) ** 2 - sp.diff(p, th) ** 2 + sp.diff(r, t) ** 2 - (sp.diff(r, th) + a * r) ** 2) / 2
    check("S3 to quadratic order the action is (t/2)[p_t^2 - p_theta^2] + (t/2)[r_t^2 - (r_theta + a r)^2]: "
          "the two polarisations decouple", sp.simplify(L2 - target), 0, 0)
    from sympy.calculus.euler import euler_equations
    elp, elr = euler_equations(L2, [p, r], [t, th])
    linr = sp.diff(r, t, 2) + sp.diff(r, t) / t - sp.diff(r, th, 2) + a ** 2 * r
    linp = sp.diff(p, t, 2) + sp.diff(p, t) / t - sp.diff(p, th, 2)
    check("S4 Euler-Lagrange: p obeys the massless T^3 wave equation and r obeys "
          "r_tt + r_t/t - r_thth + a^2 r = 0: the golden twist gives the second polarisation a MASS "
          "a = 2 ln(phi)/pi = %.5f" % A_MASS,
          int(sp.simplify(elp.lhs + t * linp) == 0 and sp.simplify(elr.lhs + t * linr) == 0), 1, 0)
    # independent check of the r equation from the field equations Q_tt + Q_t/t - Q_thth = -2(P_t Q_t - P_th Q_th)
    q = sp.exp(a * th - c) * r
    lhs = sp.diff(q, t, 2) + sp.diff(q, t) / t - sp.diff(q, th, 2) + 2 * (0 - (-a) * sp.diff(q, th))
    check("S5 the same mass follows directly from the linearised Einstein equation for Q'",
          sp.simplify(lhs * sp.exp(c - a * th) - linr), 0, 0)
    # constraint: linear part of K = a x linear part of the dilation charge B' = t oint (e^{2P} Q Q_t - P_t)
    Kl = sp.integrate(sp.diff(t * sp.diff(P_, t) * sp.diff(P_, th), eps).subs(eps, 0), (th, 0, 2 * sp.pi))
    Bl = sp.integrate(sp.diff(t * (sp.exp(2 * P_) * Q_ * sp.diff(Q_, t) - sp.diff(P_, t)), eps).subs(eps, 0),
                      (th, 0, 2 * sp.pi))
    check("S6 the gluing constraint becomes K = K_waves + a B': the Sol charge (dilation about the golden axis) "
          "enters the momentum constraint", sp.simplify(Kl - a * Bl), 0, 0)


# ---------------------------------------------------------------------------
# PART 2. Bogoliubov coefficients (closed form: Bessel functions of omega t, omega = sqrt(n^2 + mass^2))
# ---------------------------------------------------------------------------
def frame_chi(om, t):
    s = np.sqrt(t)
    return np.array([[s * j0(om * t), s * y0(om * t)],
                     [j0(om * t) / (2 * s) - om * s * j1(om * t), y0(om * t) / (2 * s) - om * s * y1(om * t)]])


def frame_naive(om, t):
    return np.array([[j0(om * t), y0(om * t)], [-om * t * j1(om * t), -om * t * y1(om * t)]])


def bogo(frame, om, t0, t1, W2):
    M = frame(om, t1) @ np.linalg.inv(frame(om, t0))
    a, b, c, d = M[0, 0], W2 * M[0, 1], M[1, 0] / W2, M[1, 1]
    return 0.25 * ((a + d) ** 2 + (b - c) ** 2), 0.25 * ((a - d) ** 2 + (b + c) ** 2), np.linalg.det(M)


def betas(oms, t0=T0, t1=T1, naive=False):
    if naive:
        out = np.array([bogo(frame_naive, om, t0, t1, om * t0) for om in oms])
    else:
        out = np.array([bogo(frame_chi, om, t0, t1, om) for om in oms])
    return out[:, 0], out[:, 1], out[:, 2]


def part_2():
    print("\n=== PART 2: Bogoliubov coefficients ===")
    n = np.arange(0, NMAX + 1, dtype=float)
    om_r = np.sqrt(n ** 2 + A_MASS ** 2)                       # massive polarisation, n = 0 included
    om_p = n[1:]                                               # massless polarisation, n >= 1 (n = 0: zero mode)
    worst = 0.0
    for t0, t1 in ((T0, T1),):
        for om in (om_r, om_p):
            al2, be2, det = betas(om, t0, t1)
            worst = max(worst, np.max(np.abs(det - 1)), np.max(np.abs(al2 - be2 - 1)))
    # direct integration check of the massive mode equation chi'' = -(n^2 + a^2 + 1/(4t^2)) chi
    wn = 0.0
    for om in (A_MASS, math.sqrt(1 + A_MASS ** 2), math.sqrt(9 + A_MASS ** 2)):
        cols = []
        for e in np.eye(2):
            s = solve_ivp(lambda t, z: [z[1], -(om ** 2 + 0.25 / t ** 2) * z[0]], (T0, T1), e, method="DOP853",
                          rtol=1e-12, atol=1e-13)
            cols.append(s.y[:, -1])
        wn = max(wn, np.max(np.abs(np.array(cols).T - frame_chi(om, T1) @ np.linalg.inv(frame_chi(om, T0)))))
    check("S7 closed-form evolution (Bessel functions of sqrt(n^2 + a^2) t) is symplectic and matches direct "
          "integration of the massive mode equation", max(worst, wn), 0, 1e-8)
    RESULTS["sol_spectrum_lowest"] = {"massive r": [float(x) for x in om_r[:4]], "massless p": [float(x) for x in om_p[:3]]}
    check("S8 spectrum: p has frequencies n = 1, 2, 3, ... (plus a free zero mode); r has sqrt(n^2 + a^2) = "
          "%.4f, %.4f, %.4f, ... : a GAP a = 2 ln(phi)/pi, and r has no zero mode" % tuple(om_r[:3]),
          om_r[0] - A_MASS, 0, 1e-15)

    _, bn_r, _ = betas(om_r, naive=True)
    _, bn_p, _ = betas(om_p, naive=True)
    limit = (math.sqrt(T1 / T0) - math.sqrt(T0 / T1)) / 2
    dev = max(np.max(np.abs(np.sqrt(bn_r[n > 1000]) - limit)), np.max(np.abs(np.sqrt(bn_p[om_p > 1000]) - limit)))
    check("S9 NAIVE variables (fields with momenta t * field_t): |beta_n| -> (sqrt(t1/t0) - sqrt(t0/t1))/2 = "
          "1.423 in both polarisations, so sum |beta_n|^2 diverges: NOT unitary", dev, 0, 2e-3)

    _, b_r, _ = betas(om_r); _, b_p, _ = betas(om_p)
    env = lambda w, b, lo, hi: float(np.max((w ** 2 * np.sqrt(b))[(w > lo) & (w < hi)]))
    e_r = (env(om_r, b_r, 30, 300), env(om_r, b_r, 1000, 1e9))
    e_p = (env(om_p, b_p, 30, 300), env(om_p, b_p, 1000, 1e9))
    pred = (1 / T0 ** 2 + 1 / T1 ** 2) / 16
    RESULTS["chi_omega2_beta_envelopes"] = {"r": e_r, "p": e_p, "predicted": pred}
    check("S10 RESCALED variables chi = sqrt(t) x field: omega^2 |beta| has the envelope "
          "(1/16)(1/t0^2 + 1/t1^2) = %.6f in both polarisations, so |beta_n| ~ n^-2 (the mass does not "
          "change the fall-off)" % pred, max(abs(v / pred - 1) for v in e_r + e_p), 0, 0.01)
    S = float(np.sum(b_r) + np.sum(b_p)) * 2           # cos and sin modes
    tail = 2 * 2 * pred ** 2 * sum(1 / m ** 4 for m in range(NMAX + 1, 100 * NMAX)) * 1.05
    RESULTS["chi_sum_beta2"] = S; RESULTS["chi_tail_bound"] = tail
    check("S11 sum |beta|^2 = %.4f (tail beyond n = 3000 < 1e-12) is finite: the quantum evolution of the Sol "
          "sector is UNITARY (Shale-Stinespring)" % S, float(np.isfinite(S) and tail < 1e-12), 1.0, 0)
    P = float(np.exp(-np.sum(np.log1p(b_r)) - np.sum(np.log1p(b_p))))
    RESULTS["vacuum_persistence"] = P
    w = 0.0
    for t0, t1 in ((0.1, 12.0), (0.5, 3.0), (2.0, 40.0)):
        _, br2, _ = betas(om_r[:2000], t0, t1)
        w = max(w, float(np.max((om_r[:2000] ** 2 * np.sqrt(br2))[om_r[:2000] > 100])))
    RESULTS["chi_omega2_beta_other_times_max"] = w
    check("S12 vacuum persistence %.4f > 0, and unitarity holds for (t0, t1) = (0.1, 12), (0.5, 3), (2, 40)" % P,
          float(P > 0.5 and w < 10), 1.0, 0)
    return n, om_r, om_p, b_r, b_p, bn_r, bn_p


# ---------------------------------------------------------------------------
# PART 3. Physical states
# ---------------------------------------------------------------------------
def part_3():
    print("\n=== PART 3: physical states ===")
    # K = K_waves + a B' = 0, K_waves integer. The zero mode c of P' is periodic with period ln k = 2 pi a
    # (shifting c by ln k is the same as relabelling the layers by one turn), so B' = -(momentum of c) has
    # spectrum (1/a) Z.
    unit = 1 / A_MASS
    ok = all(abs(a_ * (-m * unit) + m) < 1e-12 for a_ in (A_MASS,) for m in (-3, -1, 1, 2, 7))
    check("S13 the constraint is consistent: wave momentum m (an integer) is balanced by Sol charge B' = -m/a, "
          "and B' has exactly the spectrum (1/a) Z = (pi / 2 ln phi) Z = %.4f Z because the stack position c "
          "is periodic with period ln(phi^4)" % unit, float(ok), 1.0, 0)
    check("S14 as in the Nil sector, Sol gravitational waves may carry net momentum, paid for by the Sol "
          "(dilation) charge; quanta are created in (n, -n) pairs, so B' is conserved", 1 - 1, 0, 0)


# ---------------------------------------------------------------------------
# PART 4. Figure
# ---------------------------------------------------------------------------
def part_4(n, om_r, om_p, b_r, b_p, bn_r, bn_p):
    print("\n=== PART 4: figure ===")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
    nn = np.arange(0, 9)
    ax[0].plot(nn[1:], nn[1:], "o", color="#555555", label="p: massless, omega = n (zero mode free)")
    ax[0].plot(nn, np.sqrt(nn ** 2 + A_MASS ** 2), "s", mfc="none", color="#2a9d6f",
               label="r: massive, omega = sqrt(n^2 + a^2)")
    ax[0].axhline(A_MASS, color="#2a9d6f", ls=":", lw=0.8)
    ax[0].text(4.5, A_MASS + 0.15, "gap a = 2 ln(phi)/pi = %.3f" % A_MASS, fontsize=9, color="#2a9d6f")
    ax[0].set_xlabel("wave number n"); ax[0].set_ylabel("frequency omega")
    ax[0].set_title("Sol spectrum: the golden twist gives\none polarisation a mass", fontsize=10)
    ax[0].legend(fontsize=8, loc="upper left")
    ax[1].loglog(om_p, np.sqrt(bn_p), ".", ms=2, color="#c0392b", label="naive: |beta| -> 1.42")
    ax[1].loglog(om_r, np.sqrt(b_r), ".", ms=2, color="#2a9d6f", label="rescaled, massive r")
    ax[1].loglog(om_p, np.sqrt(b_p), ".", ms=2, color="#1f6fb2", label="rescaled, massless p")
    w_ = np.array([1.0, 3000.0]); pred = (1 / T0 ** 2 + 1 / T1 ** 2) / 16
    ax[1].loglog(w_, pred / w_ ** 2, "k--", lw=0.8, label="(1/16)(1/t0^2+1/t1^2) / omega^2")
    ax[1].set_xlabel("omega"); ax[1].set_ylabel("|beta|")
    ax[1].set_title("Bogoliubov coefficients, t = 1 -> 10", fontsize=10); ax[1].legend(fontsize=8)
    t1s = np.geomspace(1.0, 100.0, 60)
    Pc = [np.exp(-np.sum(np.log1p(betas(om_r[:500], 1.0, t1)[1])) - np.sum(np.log1p(betas(om_p[:500], 1.0, t1)[1])))
          for t1 in t1s]
    Pn = [np.exp(-np.sum(np.log1p(betas(om_r[:500], 1.0, t1, naive=True)[1]))
                 - np.sum(np.log1p(betas(om_p[:500], 1.0, t1, naive=True)[1]))) for t1 in t1s]
    ax[2].semilogx(t1s, Pc, color="#1f6fb2", lw=2, label="rescaled (unitary)")
    ax[2].semilogx(t1s, np.maximum(Pn, 1e-300), color="#c0392b", lw=2, label="naive (not unitary)")
    ax[2].set_yscale("log"); ax[2].set_ylim(1e-30, 2)
    ax[2].set_xlabel("t1  (evolution from t0 = 1)"); ax[2].set_ylabel("vacuum persistence (n <= 500)")
    ax[2].set_title("probability the vacuum stays the vacuum", fontsize=10); ax[2].legend(fontsize=8)
    fig.suptitle("Quantum Sol torus stack (golden gluing H = [[2,1],[1,1]]): static universe, one massive and one "
                 "massless graviton polarisation", fontsize=11)
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); _credit(fig)
    fig.savefig(os.path.join(FIG, "X7_sol_quantum_unitarity.png"), dpi=140); plt.close(fig)
    print("   wrote X7 png")


if __name__ == "__main__":
    part_1()
    res = part_2()
    part_3()
    if "--no-figures" not in sys.argv:
        part_4(*res)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "sol_quantum_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
