"""
The unpolarized quantum torus stack with the 90-degree (meridian <-> parallel swap) gluing
tau(theta + 2 pi) = -1/tau(theta): the second polarisation quantised on a wavy polarized background, the
mode-mixing unitarity test, and the one-loop renormalised backreaction, all compatible with the quarter turn.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P};
      the meridian <-> parallel swap).

Key facts (checked in G1-G3):
  * chi_hat = e^P Q flips sign EXACTLY across the glue, and so does p~ = P - (1/2) ln(1 + e^{2P} Q^2).
  * So the quantum field chi = sqrt(t) e^P Q lives on half-integer modes k = 1/2, 3/2, ... (no zero mode), on a
    polarized background P that is itself antiperiodic (half-integer waves, no Kasner part).
  * The backreaction is solved for p~ (antiperiodic): box p~ = F, with box = d_tt + d_t/t - d_thth and
    F = (P_t/t^2) chi^2 - (2/t) P_t chi chi_t + (2/t) P_theta chi chi_theta   (exact at second order),
    and P = p~ + <chi^2>/(2t). The divergences: <chi^2> ~ ln N/(2 pi), <F> ~ ln N P_t/(2 pi t^2).
Scope: one loop, midisuperspace, Hadamard state (vacuum of -d^2 + V at t0 = 1), hbar = 1.

Run:  python scripts/gowdy_swap_unpolarized_quantum.py   (writes figures/W5*, data/swap_unpolarized_quantum_checks.json)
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
CREDIT = ("© 2026 Shaimaa Said Soltan — 90° swap-glued unpolarized quantum torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
WAVES = [(0.5, 0.6, 0.0), (1.5, 0.35, 0.9)]      # half-integer polarized waves: P(theta + 2 pi) = -P(theta)
T0, T1 = 1.0, 10.0


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def Pb(t, th):
    return sum(a * j0(k * t) * np.cos(k * th + ph) for k, a, ph in WAVES)


def Pb_t(t, th):
    return sum(-a * k * j1(k * t) * np.cos(k * th + ph) for k, a, ph in WAVES)


def Pb_th(t, th):
    return sum(-a * k * j0(k * t) * np.sin(k * th + ph) for k, a, ph in WAVES)


def V(t, th):
    return 0.25 / t ** 2 + Pb_th(t, th) ** 2 - Pb_t(t, th) ** 2


# ---------------------------------------------------------------------------
# PART 1. Symbolic: how the quarter turn acts on the quantum fields
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the quarter-turn gluing on P and Q ===")
    P, Q = sp.symbols("P Q", real=True)
    tp = -1 / (Q + sp.I * sp.exp(-P))
    Qp = sp.simplify(sp.re(sp.expand_complex(tp)))
    Pp = sp.simplify(-sp.log(sp.im(sp.expand_complex(tp))))
    check("G1 across the 90-degree glue tau -> -1/tau, chi_hat = e^P Q flips sign EXACTLY (all orders): the quantum "
          "second polarisation is a Mobius field with half-integer modes and no zero mode",
          sp.simplify(sp.exp(Pp) * Qp + sp.exp(P) * Q), 0, 0)
    pt = lambda P_, Q_: P_ - sp.log(1 + sp.exp(2 * P_) * Q_ ** 2) / 2
    check("G2 and p~ = P - (1/2) ln(1 + e^{2P} Q^2) flips sign exactly: P itself does not (P -> -P + "
          "ln(1 + e^{2P}Q^2)), so the backreaction must be solved for p~, with P = p~ + <chi^2>/(2t) + O(Q^4)",
          sp.simplify(pt(Pp, Qp) + pt(P, Q)), 0, 0)
    t, th = sp.symbols("t theta", positive=True)
    P0, X = sp.Function("P")(t, th), sp.Function("chi")(t, th)
    q = X * sp.exp(-P0) / sp.sqrt(t)
    box = lambda f: sp.diff(f, t, 2) + sp.diff(f, t) / t - sp.diff(f, th, 2)
    S = sp.exp(2 * P0) * (sp.diff(q, t) ** 2 - sp.diff(q, th) ** 2)
    Vs = 1 / (4 * t ** 2) + sp.diff(P0, th) ** 2 - sp.diff(P0, t) ** 2
    F = (S - box(X ** 2 / (2 * t))).subs(sp.Derivative(X, (t, 2)), sp.diff(X, th, 2) - Vs * X)
    Ft = (sp.diff(P0, t) * X ** 2 / t ** 2 - 2 * sp.diff(P0, t) * X * sp.diff(X, t) / t
          + 2 * sp.diff(P0, th) * X * sp.diff(X, th) / t)
    check("G3 the second-order equation for p~ is box p~ = F with F = (P_t/t^2) chi^2 - (2/t) P_t chi chi_t + "
          "(2/t) P_theta chi chi_theta: every term is (antiperiodic P) x (periodic chi chi), so F flips sign across "
          "the glue as an operator identity, and its divergence ln N P_t/(2 pi t^2) does too: the one-loop "
          "counterterm is compatible with the quarter turn", sp.simplify(sp.expand(F - Ft)), 0, 0)
    tt = np.array([0.5, 2.0, 7.0])[:, None]; thv = np.linspace(0, 4 * np.pi, 9)[None, :]
    h = 1e-5
    Ptt = (Pb(tt + h, thv) - 2 * Pb(tt, thv) + Pb(tt - h, thv)) / h ** 2
    Pthth = (Pb(tt, thv + h) - 2 * Pb(tt, thv) + Pb(tt, thv - h)) / h ** 2
    res = float(np.max(np.abs(Ptt + Pb_t(tt, thv) / tt - Pthth)))
    anti = float(np.max(np.abs(Pb(tt, thv + 2 * np.pi) + Pb(tt, thv))))
    check("G4 the background P = 0.6 J0(t/2) cos(theta/2) + 0.35 J0(3t/2) cos(3 theta/2 + 0.9) solves the polarized "
          "Einstein equation and flips sign across the glue (no Kasner part is allowed, W5)", max(res, anti), 0, 1e-4)


# ---------------------------------------------------------------------------
# PART 2. Mode mixing and unitarity on half-integer modes
# ---------------------------------------------------------------------------
def basis(N, th):
    k = np.arange(N) + 0.5
    B = np.empty((len(th), 2 * N)); dB = np.empty_like(B)
    B[:, 0::2] = np.cos(np.outer(th, k)) / math.sqrt(np.pi); B[:, 1::2] = np.sin(np.outer(th, k)) / math.sqrt(np.pi)
    dB[:, 0::2] = -k * B[:, 1::2]; dB[:, 1::2] = k * B[:, 0::2]
    return B, dB                                                # orthonormal on [0, 2 pi)


def freqs(N):
    return np.repeat(np.arange(N) + 0.5, 2)


def grid(N):
    M = 4 * N + 32
    return 2 * np.pi * np.arange(M) / M


def Vmat(t, N, th, B):
    return (B.T * (V(t, th) * 2 * np.pi / len(th))) @ B


def G0_of(N, kind="hadamard", t0=T0):
    om = freqs(N)
    if kind == "fixed":
        return np.diag(np.concatenate([0.5 / om, 0.5 * om]))
    th = grid(N); B, _ = basis(N, th)
    ev, U = np.linalg.eigh(Vmat(t0, N, th, B) + np.diag(om ** 2))
    assert ev.min() > 0
    Om = U @ np.diag(np.sqrt(ev)) @ U.T; Oi = U @ np.diag(1 / np.sqrt(ev)) @ U.T
    Z = np.zeros_like(Om)
    G = np.block([[0.5 * Oi, Z], [Z, 0.5 * Om]])
    if kind == "hadamard2":
        D = len(om); Sq = np.eye(2 * D)
        for j in range(5):
            Sq[j, j], Sq[D + j, D + j] = 1.6, 1 / 1.6
        G = Sq @ G @ Sq.T
    return G


def mode_rhs(N):
    th = grid(N); B, _ = basis(N, th); k2 = freqs(N) ** 2; D = 2 * N

    def rhs(t, Y):
        X, Xd = Y[:D], Y[D:]
        return np.concatenate([Xd, -(k2[:, None] * X) - Vmat(t, N, th, B) @ X])
    return rhs, D


def evolve(N, t0, t1, ts=None):
    rhs, D = mode_rhs(N)
    f = lambda t, y: rhs(t, y.reshape(2 * D, 2 * D)).ravel()
    s = solve_ivp(f, (t0, t1), np.eye(2 * D).ravel(), t_eval=ts, method="DOP853", rtol=1e-10, atol=1e-12)
    assert s.success
    return s.t, [s.y[:, i].reshape(2 * D, 2 * D) for i in range(len(s.t))]


def bogoliubov(Mc, N):
    s = np.sqrt(freqs(N))
    Mh = np.diag(np.concatenate([s, 1 / s])) @ Mc @ np.diag(np.concatenate([1 / s, s]))
    D = 2 * N
    A, Bq, C, Dd = Mh[:D, :D], Mh[:D, D:], Mh[D:, :D], Mh[D:, D:]
    return 0.5 * (A + Dd + 1j * (C - Bq)), 0.5 * (A - Dd + 1j * (C + Bq))


def part_2():
    print("\n=== PART 2: unitarity with mode mixing on the 90-degree stack ===")
    res = {}
    for N in (12, 24, 48):
        _, Ms = evolve(N, T0, T1, ts=[T1])
        res[N] = bogoliubov(Ms[-1], N)
        print(f"   N = {N}: ||beta||^2 = {np.sum(np.abs(res[N][1]) ** 2):.8f}")
    al, be = res[48]
    D = al.shape[0]
    u = max(np.max(np.abs(al @ al.conj().T - be @ be.conj().T - np.eye(D))), np.max(np.abs(al @ be.T - be @ al.T)))
    check("G5 the mode-mixing evolution is symplectic (96 half-integer oscillators, t = 1 -> 10)", u, 0, 1e-7)
    off = float((np.abs(al) * (1 - np.eye(D))).max())
    RESULTS["max_offdiag_alpha"] = off
    check("G6 the half-integer background waves scatter quanta k -> k +- 1/2 +- ... (off-diagonal |alpha| up to "
          "%.3f): pairs carry the background's half-integer momentum" % off, float(off > 0.01), 1.0, 0)
    HS = {N: float(np.sum(np.abs(res[N][1]) ** 2)) for N in res}
    RESULTS["HS_norm2_by_N"] = HS
    d1, d2 = abs(HS[24] - HS[12]), abs(HS[48] - HS[24])
    check("G7 sum |beta|^2 converges as modes are added (N = 12, 24, 48: %.6f, %.6f, %.6f) - with no zero-mode "
          "block at all, since the quarter turn removes the zero mode" % (HS[12], HS[24], HS[48]),
          float(d2 <= d1 and d2 < 1e-3 * HS[48]), 1.0, 0)
    om = freqs(48); rows = np.sqrt(np.sum(np.abs(be) ** 2, axis=1))
    sel = (om >= 3) & (om <= 24)
    slope = float(np.polyfit(np.log(om[sel]), np.log(rows[sel]), 1)[0])
    RESULTS["row_norm_slope"] = slope
    check("G8 the pair-creation rows fall like k^-2 (slope %.2f): sum |beta|^2 = %.4f is finite, so the 90-degree "
          "unpolarized evolution at first nonlinear order is UNITARY in one fixed Fock space" % (slope, HS[48]),
          float(-2.4 < slope < -1.7), 1.0, 0)
    return res


# ---------------------------------------------------------------------------
# PART 3. Full nonlinear Einstein evolution on the doubled circle
# ---------------------------------------------------------------------------
def nonlinear_rhs(M):
    k = np.fft.rfftfreq(M, d=4 * np.pi / M) * 2 * np.pi        # doubled circle [0, 4 pi): k = j/2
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


def glued_data(th, eps):
    """Exactly glued initial data: chi_hat = e^P Q and p~ antiperiodic, built from P0 and an antiperiodic q."""
    ch = eps * (0.7 * np.cos(1.5 * th) + 0.4 * np.sin(2.5 * th + 0.3))
    ch_t = eps * (0.5 * np.sin(0.5 * th) - 0.2 * np.cos(3.5 * th))
    pt, pt_t = Pb(T0, th), Pb_t(T0, th)
    L = 0.5 * np.log1p(ch ** 2); L_t = ch * ch_t / (1 + ch ** 2)
    P = pt + L; P_t = pt_t + L_t
    Q = ch * np.exp(-P); Q_t = (ch_t - P_t * ch) * np.exp(-P)
    return np.concatenate([P, Q, P_t, Q_t]), ch, ch_t


def part_3():
    print("\n=== PART 3: cross-check with full nonlinear Einstein evolution ===")
    M = 256
    th = 4 * np.pi * np.arange(M) / M
    out = {}
    for eps in (1e-5, 0.3):
        y0, ch, ch_t = glued_data(th, eps)
        s = solve_ivp(nonlinear_rhs(M), (T0, T1), y0, method="DOP853", rtol=1e-12, atol=1e-14)
        assert s.success
        out[eps] = (s.y[:, -1], ch, ch_t)
    # gluing preserved by full gravity, non-perturbatively (eps = 0.3)
    y = out[0.3][0]; P, Q = y[:M], y[M:2 * M]
    chh = np.exp(P) * Q; ptl = P - 0.5 * np.log1p(chh ** 2)
    h = M // 2
    g = float(max(np.max(np.abs(chh[h:] + chh[:h])), np.max(np.abs(ptl[h:] + ptl[:h]))))
    tau = Q + 1j * np.exp(-P)
    g2 = float(np.max(np.abs(tau[h:] + 1 / tau[:h])))
    RESULTS["nonlinear_glue_error"] = max(g, g2)
    check("G9 full nonlinear Einstein evolution (Q of size 0.3, t = 1 -> 10) keeps tau(theta + 2 pi) = -1/tau(theta), "
          "chi_hat and p~ antiperiodic to %.1e: the variables used for quantisation respect the quarter turn "
          "exactly" % max(g, g2), max(g, g2), 0, 1e-8)
    # linear prediction for small Q
    N = 40
    _, Ms = evolve(N, T0, T1, ts=[T1]); Mc = Ms[-1]
    yl, ch, ch_t = out[1e-5]
    thp = th[:h]; B, _ = basis(N, thp); w = 2 * np.pi / h
    chi0 = math.sqrt(T0) * ch[:h]
    chit0 = 0.5 / math.sqrt(T0) * ch[:h] + math.sqrt(T0) * ch_t[:h]
    z1 = Mc @ np.concatenate([B.T @ chi0 * w, B.T @ chit0 * w])
    Qlin = (B @ z1[:2 * N]) * np.exp(-Pb(T1, thp)) / math.sqrt(T1)
    rel = float(np.max(np.abs(yl[M:M + h] - Qlin)) / np.max(np.abs(Qlin)))
    RESULTS["linear_vs_nonlinear_rel"] = rel
    check("G10 the quantised field's classical evolution agrees with full nonlinear gravity on the 90-degree stack "
          "(Q of size 1e-5) to relative %.1e" % rel, rel, 0, 1e-3)


# ---------------------------------------------------------------------------
# PART 4. One-loop backreaction, renormalised compatibly with the quarter turn
# ---------------------------------------------------------------------------
def observables(G, t, th, N):
    B, dB = basis(N, th); D = 2 * N
    Gxx, Gxp, Gpp = G[:D, :D], 0.5 * (G[:D, D:] + G[D:, :D].T), G[D:, D:]
    xx = np.einsum("ij,jk,ik->i", B, Gxx, B)
    xp = np.einsum("ij,jk,ik->i", B, Gxp, B)
    xd = np.einsum("ij,jk,ik->i", B, Gxx, dB)
    F = Pb_t(t, th) * xx / t ** 2 - 2 * Pb_t(t, th) * xp / t + 2 * Pb_th(t, th) * xd / t
    return xx, F


def Cdiv_F(t, th):
    return Pb_t(t, th) / (2 * np.pi * t ** 2)


def part_4():
    print("\n=== PART 4: one-loop backreaction on the 90-degree stack ===")
    ts = 1 + np.pi * np.array([0.5, 1.0, 1.5, 2.0, 2.5])
    thd = 4 * np.pi * np.arange(128) / 128                    # doubled circle, to see the gluing
    kinds = ("hadamard", "hadamard2", "fixed")
    X, F = {k: {} for k in kinds}, {k: {} for k in kinds}
    for N in (12, 24, 48):
        _, Ms = evolve(N, T0, T1, ts=ts)
        for kd in kinds:
            G0 = G0_of(N, kd)
            o = [observables(Mt @ G0 @ Mt.T, t, thd, N) for Mt, t in zip(Ms, ts)]
            X[kd][N] = np.array([a for a, _ in o]); F[kd][N] = np.array([b for _, b in o])
        print(f"   N = {N} done")
    Cg = np.array([Cdiv_F(t, thd) for t in ts]); sc = np.max(np.abs(Cg), axis=1)
    s1 = (F["hadamard"][24] - F["hadamard"][12]) / math.log(2); s2 = (F["hadamard"][48] - F["hadamard"][24]) / math.log(2)
    e1 = np.max(np.abs(s1 - Cg), axis=1) / sc; e2 = np.max(np.abs(s2 - Cg), axis=1) / sc
    x1 = (X["hadamard"][48] - X["hadamard"][24]) / math.log(2)
    ex = float(np.max(np.abs(x1 - 1 / (2 * np.pi))) * 2 * np.pi)
    RESULTS["F_log_coeff"] = {"t": ts.tolist(), "err_12_24": e1.tolist(), "err_24_48": e2.tolist()}
    RESULTS["chi2_log_coeff_rel_err_24_48"] = ex
    check("G11 for the Hadamard state the divergences are exactly the predicted local logs: <chi^2> ~ ln N/(2 pi) "
          "(to %.1f%% at N = 24 -> 48) and <F> ~ ln N P_t/(2 pi t^2) (worst %.2f%% at N = 24 -> 48 over t = 2.6-8.9, "
          "shrinking %.0f-%.0fx per doubling of N, i.e. like 1/N^2)" % (100 * ex, 100 * e2.max(), (e1 / e2).min(),
                                                                       (e1 / e2).max()),
          float(ex < 0.05 and e2.max() < 0.01 and np.all(e2 < 0.65 * e1)), 1.0, 0)
    h = len(thd) // 2
    Fren = {N: F["hadamard"][N] - Cg * math.log(N) for N in (12, 24, 48)}
    anti = float(np.max(np.abs(Fren[48][:, h:] + Fren[48][:, :h])))
    RESULTS["Fren_antiperiodicity"] = anti
    check("G12 the renormalised source flips sign across the glue, F_ren(theta + 2 pi) = -F_ren(theta) to %.1e: "
          "renormalisation respects the 90-degree gluing (the counterterm is itself a half-integer wave)" % anti,
          anti, 0, 1e-10)
    d_raw = float(np.max(np.abs(F["hadamard"][48] - F["hadamard"][24]))); d_ren = float(np.max(np.abs(Fren[48] - Fren[24])))
    dS = {N: F["hadamard2"][N] - F["hadamard"][N] for N in (24, 48)}
    dd = float(np.max(np.abs(dS[48] - dS[24])))
    RESULTS["F_raw_change"], RESULTS["F_ren_change"], RESULTS["state_diff_change"] = d_raw, d_ren, dd
    check("G13 one state-independent counterterm: after subtraction the source changes %.1fx less from N = 24 to 48, "
          "and the difference between two Hadamard states is cut-off independent to %.1e"
          % (d_raw / d_ren, dd), float(d_ren < 0.1 * d_raw and dd < 1e-3 * d_raw), 1.0, 0)
    f1 = (F["fixed"][24] - F["fixed"][12]) / math.log(2); f2 = (F["fixed"][48] - F["fixed"][24]) / math.log(2)
    g1 = np.max(np.abs(f1 - Cg), axis=1) / sc; g2 = np.max(np.abs(f2 - Cg), axis=1) / sc
    RESULTS["fixed_vacuum_err"] = {"err_12_24": g1.tolist(), "err_24_48": g2.tolist()}
    check("G14 even the naive (non-Hadamard) vacuum omega_k = k gives a convergent p~ source (worst %.2f%%, also at "
          "the refocusing times t - 1 = pi, 2 pi): the light-cone singularity of a non-Hadamard state sits entirely in "
          "the total-derivative term box(<chi^2>/2t) of the P source (G3), which the p~ split removes from the "
          "source" % (100 * g2.max()), float(g2.max() < 0.01 and np.all(g2 < 0.65 * g1)), 1.0, 0)
    return ts, thd, F["hadamard"], Fren, Cg


def solve_ptilde(N, mu=1.0, nt=91):
    """Mode matrix and p~ together; p~ in half-integer modes: c'' + c'/t + k^2 c = <F_ren>_k."""
    rhs, D = mode_rhs(N)
    th = grid(N); B, _ = basis(N, th); w = 2 * np.pi / len(th)
    k2 = freqs(N) ** 2; G0 = G0_of(N); n2 = (2 * D) ** 2

    def f(t, y):
        Y = y[:n2].reshape(2 * D, 2 * D)
        c, cd = y[n2:n2 + D], y[n2 + D:]
        _, F = observables(Y @ G0 @ Y.T, t, th, N)
        Fk = B.T @ ((F - Cdiv_F(t, th) * math.log(N / mu)) * w)
        return np.concatenate([rhs(t, Y).ravel(), cd, -cd / t - k2 * c + Fk])
    ts = np.linspace(T0, T1, nt)
    s = solve_ivp(f, (T0, T1), np.concatenate([np.eye(2 * D).ravel(), np.zeros(2 * D)]), t_eval=ts,
                  method="DOP853", rtol=1e-9, atol=1e-11)
    assert s.success
    return s.t, s.y[n2:n2 + D].T                              # mode coefficients of p~


def part_5():
    print("\n=== PART 5: the corrected background ===")
    thd = 4 * np.pi * np.arange(256) / 256
    sol = {N: solve_ptilde(N) for N in (16, 32)}
    _, c16 = sol[16]; ts, c32 = sol[32]
    p16 = c16 @ basis(16, thd)[0].T; p32 = c32 @ basis(32, thd)[0].T
    amp = float(np.max(np.abs(p32))); rel = float(np.max(np.abs(p32 - p16)) / amp)
    RESULTS["ptilde_max"], RESULTS["ptilde_cutoff_rel_change"] = amp, rel
    check("G15 the one-loop correction delta p~ is finite and cut-off independent (max %.3f, changes %.1g%% from 16 to "
          "32 modes) and automatically flips sign across the glue (it is built from half-integer modes)"
          % (amp, 100 * rel), float(np.isfinite(amp) and rel < 0.05), 1.0, 0)
    _, cmu = solve_ptilde(16, mu=math.e)
    pmu = cmu @ basis(16, thd)[0].T
    shift = float(np.max(np.abs(pmu - p16)))
    RESULTS["ptilde_mu_shift"] = shift
    check("G16 changing the renormalisation scale mu by e shifts delta p~ by a finite %.3f, again a half-integer wave: "
          "the scheme freedom is compatible with the quarter turn" % shift, float(np.isfinite(shift)), 1.0, 0)
    # renormalised <chi^2> (for P = p~ + <chi^2>_ren/(2t)) at t = 10
    _, Ms = evolve(32, T0, T1, ts=[T1])
    xx, _ = observables(Ms[-1] @ G0_of(32) @ Ms[-1].T, T1, thd, 32)
    Xren = xx - math.log(32) / (2 * np.pi)
    dP = p32[-1] + Xren / (2 * T1)
    return thd, ts, p32, pmu, p16, dP


# ---------------------------------------------------------------------------
# PART 6. Figure
# ---------------------------------------------------------------------------
def part_6(res, p4, p5):
    print("\n=== PART 6: figure ===")
    ts, thd, Fh, Fren, Cg = p4
    th5, tt, p32, pmu, p16, dP = p5
    fig, ax = plt.subplots(2, 2, figsize=(14, 9.6))
    a = ax[0, 0]
    t_ = np.linspace(0.3, 10, 250); T, TH = np.meshgrid(t_, th5, indexing="ij")
    im = a.pcolormesh(th5, t_, np.clip(V(T, TH) * T ** 2, -3, 3), cmap="RdBu_r", shading="auto", vmin=-3, vmax=3)
    fig.colorbar(im, ax=a, label="t^2 V")
    a.axvline(2 * np.pi, color="k", ls="--", lw=1)
    a.text(2 * np.pi + 0.1, 9.4, "glue (quarter turn)", fontsize=8)
    a.set_xlabel("theta on the doubled circle [0, 4 pi)"); a.set_ylabel("t")
    a.set_title("potential from half-integer background waves:\nP flips sign at the glue, V repeats", fontsize=10)
    a = ax[0, 1]
    for N, (al, b) in res.items():
        a.loglog(freqs(N), np.sqrt(np.sum(np.abs(b) ** 2, axis=1)), "o", ms=3, label=f"N = {N}")
    x = np.array([1.5, 48.0]); a.loglog(x, 0.2 / x ** 2, "k--", lw=0.8, label="k^-2")
    a.set_xlabel("half-integer wave number k"); a.set_ylabel("row norm of beta")
    a.set_title("pair creation falls like k^-2: unitary\n(no zero mode on the 90-degree stack)", fontsize=10)
    a.legend(fontsize=8)
    a = ax[1, 0]
    j = 0
    for N, c in zip((12, 24, 48), ("#bbbbbb", "#888888", "#333333")):
        a.plot(thd, Fh[N][j], color=c, lw=1.4, label=f"raw <F>_N, N = {N}")
    for N, c in zip((12, 24, 48), ("#9ecae1", "#4292c6", "#08519c")):
        a.plot(thd, Fren[N][j], color=c, lw=1.4, ls="--", label=f"renormalised, N = {N}")
    a.axvline(2 * np.pi, color="k", ls="--", lw=1)
    a.set_xlabel("theta on the doubled circle"); a.set_ylabel("source of p~ at t = %.2f" % ts[j])
    a.set_title("renormalised source converges and flips sign at the glue", fontsize=10)
    a.legend(fontsize=7, ncol=2)
    a = ax[1, 1]
    a.plot(th5, p16[-1], color="#1f6fb2", lw=2, label="delta p~ (mu = 1), flips sign")
    a.plot(th5, pmu[-1], color="#e07b39", lw=1.5, ls="--", label="delta p~ (mu = e)")
    a.plot(th5, dP, color="#2a9d4b", lw=1.5, label="delta P = delta p~ + <chi^2>_ren/(2t)")
    a.axvline(2 * np.pi, color="k", ls="--", lw=1); a.axhline(0, color="#999999", lw=0.6)
    a.set_xlabel("theta on the doubled circle"); a.set_ylabel("one-loop correction at t = 10")
    a.set_title("corrected background: p~ glues by the quarter turn,\nP picks up the quantum <chi^2> shift", fontsize=10)
    a.legend(fontsize=8)
    fig.suptitle("90-degree swap-glued stack: unpolarized waves quantised on a wavy background, and the one-loop "
                 "renormalised backreaction", fontsize=11)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95)); _credit(fig)
    fig.savefig(os.path.join(FIG, "W5_swap_unpolarized_quantum.png"), dpi=130); plt.close(fig)
    print("   wrote W5 png")


if __name__ == "__main__":
    part_1()
    res = part_2()
    part_3()
    p4 = part_4()
    p5 = part_5()
    if "--no-figures" not in sys.argv:
        part_6(res, p4, p5)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "swap_unpolarized_quantum_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
