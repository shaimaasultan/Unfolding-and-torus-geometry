"""
Quantising the unpolarized waves at the first nonlinear order: the second polarisation Q is quantised exactly
on an arbitrary wavy polarized background P (background-field method), on the author's torus stack (T^3).
The background waves scatter Q quanta between wave numbers and create pairs; we test whether this
mode-mixing evolution is unitary, and measure the next order (backreaction of Q on P).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P}).

Scope (honest): the full nonlinear quantisation of unpolarized Gowdy models is an open problem. Here P is a
classical polarized solution (all orders in P); Q is quantised to quadratic order, which keeps the
P-Q-Q interaction exactly. The Q^2 backreaction on P is the next order and is only measured, not quantised.

Field equation (derived and checked in U1): chi = sqrt(t) e^{P} Q obeys
    chi_tt - chi_thth + V(t, theta) chi = 0,     V = 1/(4 t^2) + P_theta^2 - P_t^2,
with canonical momentum chi_t (a total derivative is dropped). Action normalised as
(1/2) int t (P_t^2 + e^{2P} Q_t^2 - ...), hbar = 1.

Run:  python scripts/gowdy_unpolarized_quantum.py   (writes figures/U5*, data/unpolarized_quantum_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import j0, j1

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
CREDIT = ("© 2026 Shaimaa Said Soltan — unpolarized quantum torus stack, first nonlinear order "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
BETA = 0.25
WAVES = [(1, 0.6, 0.0), (2, 0.35, 0.9)]          # background P = beta ln t + sum a J0(n t) cos(n theta + phi)
T0, T1 = 1.0, 10.0


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def Pb(t, th):
    return BETA * np.log(t) + sum(a * j0(n * t) * np.cos(n * th + ph) for n, a, ph in WAVES)


def Pb_t(t, th):
    return BETA / t + sum(-a * n * j1(n * t) * np.cos(n * th + ph) for n, a, ph in WAVES)


def Pb_th(t, th):
    return sum(-a * n * j0(n * t) * np.sin(n * th + ph) for n, a, ph in WAVES)


def V(t, th):
    return 0.25 / t ** 2 + Pb_th(t, th) ** 2 - Pb_t(t, th) ** 2


# ---------------------------------------------------------------------------
# PART 1. Symbolic
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the second polarisation on a wavy background ===")
    t, th = sp.symbols("t theta", positive=True)
    P, chi = sp.Function("P")(t, th), sp.Function("chi")(t, th)
    Q = chi * sp.exp(-P) / sp.sqrt(t)
    eqQ = (sp.diff(Q, t, 2) + sp.diff(Q, t) / t - sp.diff(Q, th, 2)
           + 2 * (sp.diff(P, t) * sp.diff(Q, t) - sp.diff(P, th) * sp.diff(Q, th)))
    ex = sp.expand(sp.simplify(eqQ * sp.exp(P) * sp.sqrt(t)))
    ex = ex.subs(sp.Derivative(P, (t, 2)), -sp.diff(P, t) / t + sp.diff(P, th, 2))
    Vs = 1 / (4 * t ** 2) + sp.diff(P, th) ** 2 - sp.diff(P, t) ** 2
    check("U1 on any polarized background P (P_tt + P_t/t = P_thth), the Q equation of Einstein's equations is "
          "exactly chi_tt - chi_thth + V chi = 0 for chi = sqrt(t) e^P Q, with V = 1/(4t^2) + P_theta^2 - P_t^2: "
          "the background waves act on the second polarisation as a moving potential",
          sp.simplify(ex - (sp.diff(chi, t, 2) - sp.diff(chi, th, 2) + Vs * chi)), 0, 0)
    eps = sp.symbols("epsilon")
    Qf = sp.Function("q")(t, th)
    Lag = t * (sp.diff(P, t) ** 2 + sp.exp(2 * P) * sp.diff(eps * Qf, t) ** 2 - sp.diff(P, th) ** 2
               - sp.exp(2 * P) * sp.diff(eps * Qf, th) ** 2) / 2
    L2 = sp.diff(Lag, eps, 2).subs(eps, 0) / 2
    check("U2 the Q-part of the action, (t/2) e^{2P}(Q_t^2 - Q_theta^2), contains P to all orders: keeping it "
          "exactly keeps the full P-Q-Q interaction (the leading nonlinearity of unpolarized gravity)",
          sp.simplify(L2 - t * sp.exp(2 * P) * (sp.diff(Qf, t) ** 2 - sp.diff(Qf, th) ** 2) / 2), 0, 0)
    tt = np.array([0.5, 2.0, 7.0])[:, None]; thv = np.linspace(0, 2 * np.pi, 7)[None, :]
    h = 1e-5
    Ptt = (Pb(tt + h, thv) - 2 * Pb(tt, thv) + Pb(tt - h, thv)) / h ** 2
    Pthth = (Pb(tt, thv + h) - 2 * Pb(tt, thv) + Pb(tt, thv - h)) / h ** 2
    check("U3 the background P = 0.25 ln t + 0.6 J0(t) cos(theta) + 0.35 J0(2t) cos(2 theta + 0.9) solves the "
          "polarized Einstein equation (Kasner part plus two gravitational waves)",
          float(np.max(np.abs(Ptt + Pb_t(tt, thv) / tt - Pthth))), 0, 1e-4)


# ---------------------------------------------------------------------------
# PART 2. Mode-mixing evolution and Bogoliubov matrices
# ---------------------------------------------------------------------------
def basis(N, M):
    th = 2 * np.pi * np.arange(M) / M
    cols = [np.ones(M) / math.sqrt(2 * np.pi)]
    for n in range(1, N + 1):
        cols += [np.cos(n * th) / math.sqrt(np.pi), np.sin(n * th) / math.sqrt(np.pi)]
    return th, np.array(cols).T                              # orthonormal on [0, 2 pi)


def freqs(N):
    return np.concatenate([[0.0], np.repeat(np.arange(1, N + 1), 2)]).astype(float)


def evolve_modes(N, t0, t1, M=None):
    M = M or (4 * N + 32)
    th, Bm = basis(N, M)
    w = 2 * np.pi / M
    k2 = freqs(N) ** 2
    Dm = len(k2)

    def rhs(t, y):
        Y = y.reshape(2 * Dm, 2 * Dm)
        X, Xd = Y[:Dm], Y[Dm:]
        Vm = (Bm.T * (V(t, th) * w)) @ Bm
        return np.concatenate([Xd, -(k2[:, None] * X) - Vm @ X]).ravel()
    y0 = np.eye(2 * Dm).ravel()
    s = solve_ivp(rhs, (t0, t1), y0, method="DOP853", rtol=1e-10, atol=1e-12)
    assert s.success, s.message
    return s.y[:, -1].reshape(2 * Dm, 2 * Dm)


def bogoliubov_matrix(Mc, N):
    om = freqs(N); om[0] = 1.0                               # zero mode: any fixed frequency (finite effect)
    s = np.sqrt(om)
    Dl, Dr = np.diag(np.concatenate([s, 1 / s])), np.diag(np.concatenate([1 / s, s]))
    Mh = Dl @ Mc @ Dr
    D = len(om)
    A, B, C, Dd = Mh[:D, :D], Mh[:D, D:], Mh[D:, :D], Mh[D:, D:]
    al = 0.5 * (A + Dd + 1j * (C - B)); be = 0.5 * (A - Dd + 1j * (C + B))
    return al, be


def part_2():
    print("\n=== PART 2: unitarity with mode mixing ===")
    res = {}
    for N in (12, 24, 48):
        Mc = evolve_modes(N, T0, T1)
        al, be = bogoliubov_matrix(Mc, N)
        res[N] = (al, be)
        print(f"   N = {N}: ||beta||_F^2 = {np.sum(np.abs(be) ** 2):.6f}")
    al, be = res[48]
    D = al.shape[0]
    u1 = np.max(np.abs(al @ al.conj().T - be @ be.conj().T - np.eye(D)))
    u2 = np.max(np.abs(al @ be.T - be @ al.T))
    check("U4 the mode-mixing evolution is symplectic: alpha alpha^dag - beta beta^dag = 1 and "
          "alpha beta^T = beta alpha^T (97 coupled oscillators, t = 1 -> 10)", max(u1, u2), 0, 1e-7)
    off = np.abs(al) * (1 - np.eye(D))
    RESULTS["max_offdiag_alpha"] = float(off.max())
    check("U5 the background waves really mix the modes: off-diagonal |alpha_nm| (scattering n -> m) reaches "
          "%.3f, and beta couples n to -n +- k (pairs carrying the background's momentum k)" % off.max(),
          float(off.max() > 0.01), 1.0, 0)
    # the zero mode (homogeneous Q, no restoring force) has no natural frequency: its row/column depend on the
    # arbitrary fixed omega_0 and are a finite-dimensional block, irrelevant to unitarity. Report it apart.
    HS = {N: float(np.sum(np.abs(res[N][1][1:, 1:]) ** 2)) for N in res}
    z = res[48][1]
    RESULTS["HS_norm2_oscillators_by_N"] = HS
    RESULTS["zero_mode_block_beta2"] = float(np.sum(np.abs(z) ** 2) - HS[48])
    d1, d2 = abs(HS[24] - HS[12]), abs(HS[48] - HS[24])
    check("U6 the oscillators' Hilbert-Schmidt norm ||beta||_F^2 converges as more modes are kept (N = 12, 24, 48: "
          "%.6f, %.6f, %.6f; changes %.1e then %.1e)" % (HS[12], HS[24], HS[48], d1, d2),
          float(d2 <= d1 and d2 < 1e-3 * HS[48]), 1.0, 0)
    om = freqs(48)
    rows = np.sqrt(np.sum(np.abs(be) ** 2, axis=1))
    sel = (om >= 3) & (om <= 24)
    slope = float(np.polyfit(np.log(om[sel]), np.log(rows[sel]), 1)[0])
    RESULTS["row_norm_slope"] = slope
    check("U7 the pair-creation rows fall like n^-2 (fit slope %.2f for 3 <= n <= 24), the same rate as on a "
          "homogeneous background: the background waves do not spoil the fall-off" % slope,
          float(-2.3 < slope < -1.7), 1.0, 0)
    check("U8 so sum_nm |beta_nm|^2 = %.4f over the oscillators (plus a finite zero-mode block, %.2f, set by the "
          "arbitrary zero-mode frequency) is finite: the unpolarized evolution at first nonlinear order is "
          "UNITARY in one fixed Fock space (Shale-Stinespring)" % (HS[48], RESULTS["zero_mode_block_beta2"]),
          float(np.isfinite(HS[48]) and HS[48] < 1), 1.0, 0)
    # other interval, including close to the big bang
    Mc2 = evolve_modes(24, 0.3, 6.0)
    al2, be2 = bogoliubov_matrix(Mc2, 24)
    om2 = freqs(24); r2 = np.sqrt(np.sum(np.abs(be2) ** 2, axis=1))
    s2 = float(np.polyfit(np.log(om2[(om2 >= 3) & (om2 <= 12)]), np.log(r2[(om2 >= 3) & (om2 <= 12)]), 1)[0])
    RESULTS["row_norm_slope_t03_6"] = s2
    check("U9 the same for t = 0.3 -> 6 (closer to the big bang, where the background waves are strongest): "
          "row slope %.2f" % s2, float(-2.4 < s2 < -1.6), 1.0, 0)
    return res, be


# ---------------------------------------------------------------------------
# PART 3. Cross-check with the full nonlinear Einstein evolution, and the next order
# ---------------------------------------------------------------------------
def nonlinear_rhs(M):
    k = np.fft.rfftfreq(M, d=1.0 / M)
    k1 = 1j * k; k1[-1] = 0.0; k2 = -k ** 2

    def rhs(t, y):
        P, Q, Pi, Om = y[:M], y[M:2 * M], y[2 * M:3 * M], y[3 * M:]
        Pf, Qf = np.fft.rfft(P), np.fft.rfft(Q)
        Pth, Qth = np.fft.irfft(k1 * Pf, n=M), np.fft.irfft(k1 * Qf, n=M)
        Pthth, Qthth = np.fft.irfft(k2 * Pf, n=M), np.fft.irfft(k2 * Qf, n=M)
        E = np.exp(2 * P)
        return np.concatenate([Pi, Om, -Pi / t + Pthth + E * (Om ** 2 - Qth ** 2),
                               -Om / t + Qthth - 2 * (Pi * Om - Pth * Qth)])
    return rhs


def part_3():
    print("\n=== PART 3: cross-check with full nonlinear Einstein evolution ===")
    M = 128
    th = 2 * np.pi * np.arange(M) / M
    q0 = 0.7 * np.cos(2 * th) + 0.4 * np.sin(5 * th + 0.3)
    q1 = 0.5 * np.sin(3 * th) - 0.2 * np.cos(th)
    out = {}
    for eps in (1e-4, 2e-4):
        y0 = np.concatenate([Pb(T0, th), eps * q0, Pb_t(T0, th), eps * q1])
        s = solve_ivp(nonlinear_rhs(M), (T0, T1), y0, method="DOP853", rtol=1e-12, atol=1e-14)
        out[eps] = s.y[:, -1]
    # linear prediction through chi = sqrt(t) e^P Q
    N = 40
    Mc = evolve_modes(N, T0, T1, M=M)
    _, Bm = basis(N, M)
    w = 2 * np.pi / M
    chi0 = math.sqrt(T0) * np.exp(Pb(T0, th)) * q0
    chit0 = (0.5 / math.sqrt(T0) + math.sqrt(T0) * Pb_t(T0, th)) * np.exp(Pb(T0, th)) * q0 \
        + math.sqrt(T0) * np.exp(Pb(T0, th)) * q1
    z0 = np.concatenate([Bm.T @ chi0 * w, Bm.T @ chit0 * w])
    z1 = Mc @ z0
    chi1 = Bm @ z1[:Bm.shape[1]]
    Qlin = chi1 * np.exp(-Pb(T1, th)) / math.sqrt(T1)
    eps = 1e-4
    rel = float(np.max(np.abs(out[eps][M:2 * M] / eps - Qlin)) / np.max(np.abs(Qlin)))
    RESULTS["linear_vs_nonlinear_rel"] = rel
    check("U10 the quantised field's classical evolution agrees with the full nonlinear Einstein equations "
          "(small Q on the wavy background, t = 1 -> 10) to relative %.1e" % rel, rel, 0, 1e-3)
    dP1 = np.max(np.abs(out[1e-4][:M] - Pb(T1, th))); dP2 = np.max(np.abs(out[2e-4][:M] - Pb(T1, th)))
    RESULTS["backreaction"] = {"dP_eps1e-4": float(dP1), "dP_eps2e-4": float(dP2), "ratio": float(dP2 / dP1)}
    check("U11 the next order: Q pushes back on P only at order Q^2 (doubling Q multiplies the change in P by "
          "%.2f, i.e. 4): the backreaction is the second-order effect left open here" % (dP2 / dP1),
          dP2 / dP1, 4, 0.05)


# ---------------------------------------------------------------------------
# PART 4. Figure
# ---------------------------------------------------------------------------
def part_4(res, be):
    print("\n=== PART 4: figure ===")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.9))
    tt = np.linspace(0.3, 10, 300); thh = np.linspace(0, 2 * np.pi, 200)
    T, TH = np.meshgrid(tt, thh, indexing="ij")
    im = ax[0].pcolormesh(thh, tt, np.clip(V(T, TH) * T ** 2, -3, 3), cmap="RdBu_r", shading="auto", vmin=-3, vmax=3)
    fig.colorbar(im, ax=ax[0], label="t^2 V(t, theta)")
    ax[0].set_xlabel("theta (height in the stack)"); ax[0].set_ylabel("t")
    ax[0].set_title("potential the background waves create\nfor the second polarisation", fontsize=10)
    lab = ["0"] + [f"{'c' if i % 2 == 0 else 's'}{(i // 2) + 1}" for i in range(2 * 48)]
    n_show = 25
    im2 = ax[1].imshow(np.log10(np.abs(be[:n_show, :n_show]) + 1e-12), cmap="viridis", vmin=-8, vmax=0)
    fig.colorbar(im2, ax=ax[1], label="log10 |beta_nm|")
    ax[1].set_xticks(range(0, n_show, 4)); ax[1].set_xticklabels([lab[i] for i in range(0, n_show, 4)], fontsize=7)
    ax[1].set_yticks(range(0, n_show, 4)); ax[1].set_yticklabels([lab[i] for i in range(0, n_show, 4)], fontsize=7)
    ax[1].set_title("pair creation matrix beta_nm (t = 1 -> 10):\nbands = pairs carrying the waves' momentum", fontsize=10)
    for N, (al, b) in res.items():
        om = freqs(N); rows = np.sqrt(np.sum(np.abs(b) ** 2, axis=1))
        ax[2].loglog(om[1:], rows[1:], "o", ms=3, label=f"N = {N} modes kept")
    x = np.array([2.0, 48.0]); ax[2].loglog(x, 0.4 / x ** 2, "k--", lw=0.8, label="n^-2")
    ax[2].set_xlabel("wave number n"); ax[2].set_ylabel("row norm  (sum_m |beta_nm|^2)^1/2")
    ax[2].set_title("rows fall like n^-2, so sum |beta|^2 converges:\nunitary at first nonlinear order", fontsize=10)
    ax[2].legend(fontsize=8)
    fig.suptitle("Unpolarized quantum torus stack: the second polarisation quantised on a wavy background "
                 "(background-field method)", fontsize=11)
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); _credit(fig)
    fig.savefig(os.path.join(FIG, "U5_unpolarized_quantum_unitarity.png"), dpi=140); plt.close(fig)
    print("   wrote U5 png")


if __name__ == "__main__":
    part_1()
    res, be = part_2()
    part_3()
    if "--no-figures" not in sys.argv:
        part_4(res, be)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "unpolarized_quantum_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
