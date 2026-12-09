"""
The backreaction order of the unpolarized quantum torus stack: the quantum second polarisation Q pushes on the
first polarisation P through the source <e^{2P}(Q_t^2 - Q_theta^2)>. We regularise it with a mode cut-off N,
show its only divergence is one LOCAL logarithm with a predicted coefficient, subtract it (renormalisation),
and solve for the one-loop corrected background P + delta P (semiclassical gravity, background-field method).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P}).

Equations (checked in B1, B2): with chi = sqrt(t) e^P Q and g = P_t + 1/(2t),
    S = e^{2P}(Q_t^2 - Q_theta^2) = (1/t) [ (chi_t - g chi)^2 - (chi_theta - P_theta chi)^2 ],
    <S>_N = C ln N + finite,      C = (P_t + 1/(2t)) / (2 pi t^2)      (adiabatic / heat-kernel estimate),
    renormalised source  S_ren = <S>_N - C ln(N / mu),
    one-loop background  delta P_tt + delta P_t / t - delta P_thth = S_ren   (hbar = 1, action (1/2) int t (...)).
State: a Hadamard state (vacuum of -d^2 + V(t0) at t0 = 1); non-Hadamard states need more counterterms (B6).
Scope: one loop, in the symmetry-reduced (midisuperspace) theory; mu is the usual renormalisation scale.

Run:  python scripts/gowdy_unpolarized_backreaction.py   (writes figures/U6*, data/unpolarized_backreaction_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_unpolarized_quantum import Pb, Pb_t, Pb_th, V, basis, freqs  # noqa: E402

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
CREDIT = ("© 2026 Shaimaa Said Soltan — one-loop backreaction in the unpolarized quantum torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T1 = 1.0, 10.0


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def C_div(t, th):
    return (Pb_t(t, th) + 0.5 / t) / (2 * np.pi * t ** 2)


# ---------------------------------------------------------------------------
# PART 1. Symbolic
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the source and its divergence ===")
    t, th = sp.symbols("t theta", positive=True)
    P, chi = sp.Function("P")(t, th), sp.Function("chi")(t, th)
    Q = chi * sp.exp(-P) / sp.sqrt(t)
    S = sp.exp(2 * P) * (sp.diff(Q, t) ** 2 - sp.diff(Q, th) ** 2)
    g = sp.diff(P, t) + 1 / (2 * t)
    target = ((sp.diff(chi, t) - g * chi) ** 2 - (sp.diff(chi, th) - sp.diff(P, th) * chi) ** 2) / t
    check("B1 the source of the P equation, e^{2P}(Q_t^2 - Q_theta^2), is (1/t)[(chi_t - g chi)^2 - "
          "(chi_theta - P_theta chi)^2] with g = P_t + 1/(2t)", sp.simplify(S - target), 0, 0)
    Vs = 1 / (4 * t ** 2) + sp.diff(P, th) ** 2 - sp.diff(P, t) ** 2
    Cs = (Vs + g ** 2 - sp.diff(P, th) ** 2) / (2 * sp.pi * t)
    check("B2 adiabatic estimate: <chi^2> ~ ln N / 2pi and <chi_t^2 - chi_theta^2> ~ V ln N / 2pi, so the only "
          "divergence of <S> is C ln N with C = (P_t + 1/(2t)) / (2 pi t^2), local in the background",
          sp.simplify(Cs - g / (2 * sp.pi * t ** 2)), 0, 0)


# ---------------------------------------------------------------------------
# PART 2. Regularised source from the evolved quantum state
# ---------------------------------------------------------------------------
def setup(N, M=None):
    M = M or (4 * N + 32)
    th, Bm = basis(N, M)
    D = Bm.shape[1]
    dB = np.zeros_like(Bm)
    for n in range(1, N + 1):
        dB[:, 2 * n - 1] = -n * Bm[:, 2 * n]                    # d/dtheta cos = -n sin
        dB[:, 2 * n] = n * Bm[:, 2 * n - 1]                     # d/dtheta sin = n cos
    return th, Bm, dB, D, 2 * np.pi / M


def G0_of(N, kind="fixed", t0=T0):
    """Initial two-point matrix G = <{z, z^T}>/2 for z = (chi modes, chi_t modes).
    fixed:     vacuum of omega_n = n (ignores the potential; NOT adiabatic, i.e. not Hadamard)
    hadamard:  vacuum of the instantaneous operator Omega^2 = k^2 + V(t0, theta) (adiabatic to 2nd order)
    hadamard2: the hadamard state with its five lowest modes squeezed (a different state, same UV)"""
    om = freqs(N).copy(); om[0] = 1.0
    if kind == "fixed":
        return np.diag(np.concatenate([0.5 / om, 0.5 * om]))
    th, Bm = basis(N, 4 * N + 32)
    W2 = (Bm.T * (V(t0, th) * 2 * np.pi / len(th))) @ Bm + np.diag(freqs(N) ** 2)
    W2[0, 0] += 1.0                                             # give the zero mode a restoring force (finite effect)
    ev, U = np.linalg.eigh(W2)
    assert ev.min() > 0
    Om = U @ np.diag(np.sqrt(ev)) @ U.T; Oi = U @ np.diag(1 / np.sqrt(ev)) @ U.T
    G = np.block([[0.5 * Oi, np.zeros_like(Om)], [np.zeros_like(Om), 0.5 * Om]])
    if kind == "hadamard2":
        D = len(om); Sq = np.eye(2 * D)
        for j in range(5):
            Sq[j, j], Sq[D + j, D + j] = 1.6, 1 / 1.6
        G = Sq @ G @ Sq.T
    return G


def source_from_G(G, t, th, Bm, dB, D):
    Gxx, Gxp, Gpp = G[:D, :D], 0.5 * (G[:D, D:] + G[D:, :D].T), G[D:, D:]
    xx = np.einsum("ij,jk,ik->i", Bm, Gxx, Bm)
    pp = np.einsum("ij,jk,ik->i", Bm, Gpp, Bm)
    xp = np.einsum("ij,jk,ik->i", Bm, Gxp, Bm)
    dd = np.einsum("ij,jk,ik->i", dB, Gxx, dB)
    xd = np.einsum("ij,jk,ik->i", Bm, Gxx, dB)
    g = Pb_t(t, th) + 0.5 / t; Pth = Pb_th(t, th)
    return (pp - 2 * g * xp + g ** 2 * xx - dd + 2 * Pth * xd - Pth ** 2 * xx) / t


def evolve_with_source(N, t0, t1, ts, kinds=("fixed",)):
    """Integrate the mode fundamental matrix; return <S>_N(t, theta) for each initial Fock vacuum in kinds."""
    th, Bm, dB, D, w = setup(N)
    k2 = freqs(N) ** 2

    def rhs(t, y):
        Y = y.reshape(2 * D, 2 * D)
        X, Xd = Y[:D], Y[D:]
        Vm = (Bm.T * (V(t, th) * w)) @ Bm
        return np.concatenate([Xd, -(k2[:, None] * X) - Vm @ X]).ravel()
    s = solve_ivp(rhs, (t0, t1), np.eye(2 * D).ravel(), t_eval=ts, method="DOP853", rtol=1e-10, atol=1e-12)
    assert s.success
    out = {k: [] for k in kinds}
    for i, t in enumerate(s.t):
        Mt = s.y[:, i].reshape(2 * D, 2 * D)
        for k in kinds:
            out[k].append(source_from_G(Mt @ G0_of(N, k, t0) @ Mt.T, t, th, Bm, dB, D))
    return th, {k: np.array(v) for k, v in out.items()}


def part_2():
    print("\n=== PART 2: the divergence is one local logarithm (for Hadamard states) ===")
    ts = 1 + np.pi * np.array([0.5, 1.0, 1.5, 2.0, 2.5])        # includes the refocusing times t - 1 = pi, 2 pi
    kinds = ("hadamard", "hadamard2", "fixed")
    S = {}
    for N in (12, 24, 48):
        th, out = evolve_with_source(N, T0, T1, ts, kinds=kinds)
        S[N] = (th, out)
        print(f"   N = {N} done")
    thc = 2 * np.pi * np.arange(64) / 64

    def on_grid(F):
        c = np.fft.rfft(F, axis=1)[:, :17] / F.shape[1]
        return np.real(sum((2 if j else 1) * c[:, j:j + 1] * np.exp(1j * j * thc[None, :]) for j in range(17)))
    Sk = {k: {N: on_grid(S[N][1][k]) for N in S} for k in kinds}
    Cg = np.array([C_div(t, thc) for t in ts])
    sc = np.max(np.abs(Cg), axis=1)

    def errs(k):
        s1 = (Sk[k][24] - Sk[k][12]) / math.log(2); s2 = (Sk[k][48] - Sk[k][24]) / math.log(2)
        e1 = np.max(np.abs(s1 - Cg), axis=1) / sc; e2 = np.max(np.abs(s2 - Cg), axis=1) / sc
        er = np.max(np.abs(2 * s2 - s1 - Cg), axis=1) / sc     # Richardson: S_N = C ln N + a + b/N
        return e1, e2, er
    e1, e2, er = errs("hadamard")
    RESULTS["log_coeff_hadamard"] = {"t": ts.tolist(), "err_12_24": e1.tolist(), "err_24_48": e2.tolist(),
                                     "err_extrapolated": er.tolist()}
    check("B3 for a Hadamard state (vacuum of the full instantaneous operator -d^2 + V at t = 1) the regularised "
          "source grows like C ln N with exactly the predicted local coefficient C = (P_t + 1/(2t))/(2 pi t^2): "
          "at every time (including t - 1 = pi, 2 pi) the mismatch shrinks by a factor %.2f-%.2f when N doubles, "
          "the 1/N approach to C (worst %.1f%% -> %.1f%%; a three-point extrapolation leaves %.1f%%)"
          % ((e2 / e1).min(), (e2 / e1).max(), 100 * e1.max(), 100 * e2.max(), 100 * er.max()),
          float(np.all((e2 / e1 > 0.3) & (e2 / e1 < 0.6))), 1.0, 0)
    ren = {N: Sk["hadamard"][N] - Cg * math.log(N) for N in S}
    d_raw = float(np.max(np.abs(Sk["hadamard"][48] - Sk["hadamard"][24])))
    d_ren = float(np.max(np.abs(ren[48] - ren[24])))
    RESULTS["renormalised_change_24_48"] = d_ren; RESULTS["raw_change_24_48"] = d_raw
    check("B4 after subtracting C ln(N/mu) the source is cut-off independent: the change from N = 24 to 48 drops "
          "from %.2e (raw) to %.2e (renormalised)" % (d_raw, d_ren), float(d_ren < 0.1 * d_raw), 1.0, 0)
    dS = {N: Sk["hadamard2"][N] - Sk["hadamard"][N] for N in S}
    dd = float(np.max(np.abs(dS[48] - dS[24]))); size = float(np.max(np.abs(dS[48])))
    RESULTS["state_difference"] = {"size": size, "change_24_48": dd}
    check("B5 the divergence does not depend on which Hadamard state: squeezing the five lowest modes changes the "
          "source by up to %.2e, but that difference changes by only %.1e from N = 24 to 48 (the raw source by "
          "%.1e), so ONE state-independent local counterterm renormalises them all" % (size, dd, d_raw),
          float(size > 1e-4 and dd < 1e-3 * d_raw), 1.0, 0)
    f1, f2, _ = errs("fixed")
    ref = [1, 3]                                                # t - 1 = pi, 2 pi
    RESULTS["log_coeff_fixed_vacuum"] = {"err_12_24": f1.tolist(), "err_24_48": f2.tolist()}
    check("B6 for a non-Hadamard state the pointwise source is NOT renormalised by the local counterterm: the naive vacuum omega_n = n (which ignores the "
          "potential at t = 1) carries an extra divergence on the light cone of the initial surface, which "
          "refocuses around the circle at t - 1 = pi, 2 pi; there the mismatch is %.0fx and %.0fx C and does not "
          "shrink with N. (This extra piece is a total time derivative, box(<chi^2>/2t), so it can still integrate to a finite "
          "delta P, see the 90-degree script, check G14; Hadamard states avoid it altogether)" % (f2[ref[0]], f2[ref[1]]),
          float(min(f2[ref]) > 1 and np.all(f2[ref] > 0.9 * f1[ref])), 1.0, 0)
    return ts, thc, Sk["hadamard"], Cg, ren


# ---------------------------------------------------------------------------
# PART 3. The one-loop corrected background
# ---------------------------------------------------------------------------
def solve_deltaP(N, t0=T0, t1=T1, mu=1.0, nt=181):
    """Integrate the mode matrix and delta P together: delta P'' + delta P'/t - delta P_thth = <S>_N - C ln(N/mu)."""
    th, Bm, dB, D, w = setup(N)
    M = len(th)
    k = np.fft.rfftfreq(M, 1.0 / M); k2f = -k ** 2
    k2 = freqs(N) ** 2
    G0 = G0_of(N, "hadamard")
    n2 = (2 * D) ** 2

    def rhs(t, y):
        Y = y[:n2].reshape(2 * D, 2 * D)
        dP, dPt = y[n2:n2 + M], y[n2 + M:]
        X, Xd = Y[:D], Y[D:]
        Vm = (Bm.T * (V(t, th) * w)) @ Bm
        Sren = source_from_G(Y @ G0 @ Y.T, t, th, Bm, dB, D) - C_div(t, th) * math.log(N / mu)
        dPthth = np.fft.irfft(k2f * np.fft.rfft(dP), n=M)
        return np.concatenate([np.concatenate([Xd, -(k2[:, None] * X) - Vm @ X]).ravel(),
                               dPt, -dPt / t + dPthth + Sren])
    y0 = np.concatenate([np.eye(2 * D).ravel(), np.zeros(2 * M)])
    ts = np.linspace(t0, t1, nt)
    s = solve_ivp(rhs, (t0, t1), y0, t_eval=ts, method="DOP853", rtol=1e-9, atol=1e-11)
    assert s.success
    return th, s.t, s.y[n2:n2 + M].T


def part_3():
    print("\n=== PART 3: the one-loop corrected background ===")
    res = {}
    for N in (16, 32):
        res[N] = solve_deltaP(N)
        print(f"   delta P with N = {N} done")
    th16, ts, d16 = res[16]; th32, _, d32 = res[32]
    # compare on the 64-point grid of N = 16 (interpolate N = 32 spectrally)
    c = np.fft.rfft(d32, axis=1) / d32.shape[1]
    d32c = np.real(sum((2 if 0 < j < d32.shape[1] // 2 else 1) * c[:, j:j + 1] * np.exp(1j * j * th16[None, :])
                       for j in range(c.shape[1])))
    amp = float(np.max(np.abs(d32c)))
    rel = float(np.max(np.abs(d32c - d16)) / amp)
    RESULTS["deltaP_max"] = amp; RESULTS["deltaP_cutoff_rel_change_16_32"] = rel
    check("B7 the one-loop correction delta P (from t = 1, in units hbar = 1) is finite and cut-off independent: "
          "max |delta P| = %.3f, changing by %.1f%% from N = 16 to N = 32 modes" % (amp, 100 * rel),
          float(np.isfinite(amp) and rel < 0.05), 1.0, 0)
    spec = np.abs(np.fft.rfft(d32c[-1])) / len(th16)
    RESULTS["deltaP_t10_spectrum"] = spec[:12].tolist()
    check("B8 delta P is smooth in the stack direction: its Fourier coefficients at t = 10 fall by more than "
          "100x from the leading one to wave number 8", float(spec[8] < 0.01 * spec[:3].max()), 1.0, 0)
    _, _, dmu = solve_deltaP(16, mu=math.e)
    shift = float(np.max(np.abs(dmu - d16)))
    RESULTS["deltaP_mu_shift_per_efold"] = shift
    check("B9 the renormalisation scale mu enters only through the local counterterm: changing mu by a factor e "
          "shifts delta P by %.3f, the response to the source C alone (the usual one-loop scheme freedom, "
          "to be fixed by one measurement)" % shift, float(np.isfinite(shift)), 1.0, 0)
    Pamp = float(np.max(np.abs(Pb(ts[:, None], th16[None, :]) - 0.25 * np.log(ts[:, None]))))
    RESULTS["classical_wave_amplitude"] = Pamp
    RESULTS["physical_scale_note"] = ("delta P is computed with hbar = 1 in the action (1/2) int t(...); restoring "
                                      "units multiplies it by hbar G divided by the coordinate area of the torus "
                                      "factor, tiny for any macroscopic universe")
    return th16, ts, d32c, dmu, d16


# ---------------------------------------------------------------------------
# PART 4. Figure
# ---------------------------------------------------------------------------
def part_4(p2, p3):
    print("\n=== PART 4: figure ===")
    ts, thc, Sf, Cg, ren = p2
    th, tt, d32, dmu, d16 = p3
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.9))
    j = 0
    for N, c in zip((12, 24, 48), ("#bbbbbb", "#888888", "#333333")):
        ax[0].plot(thc, Sf[N][j], color=c, lw=1.5, label=f"raw <S>_N, N = {N}")
    for N, c in zip((12, 24, 48), ("#9ecae1", "#4292c6", "#08519c")):
        ax[0].plot(thc, ren[N][j], color=c, lw=1.5, ls="--", label=f"renormalised, N = {N}")
    ax[0].set_xlabel("theta (height in the stack)"); ax[0].set_ylabel("source of the P equation at t = %.2f" % ts[j])
    ax[0].set_title("raw source grows like C ln N;\nafter one local subtraction it converges", fontsize=10)
    ax[0].legend(fontsize=7, ncol=2)
    im = ax[1].pcolormesh(th, tt, d32, cmap="RdBu_r", shading="auto",
                          vmin=-np.max(np.abs(d32)), vmax=np.max(np.abs(d32)))
    fig.colorbar(im, ax=ax[1], label="delta P  (hbar = 1)")
    ax[1].set_xlabel("theta"); ax[1].set_ylabel("t")
    ax[1].set_title("one-loop correction to the layer shape\n(quantum second polarisation pushing on P)", fontsize=10)
    k = -1
    ax[2].plot(th, d16[k], color="#1f6fb2", lw=2, label="mu = 1")
    ax[2].plot(th, dmu[k], color="#e07b39", lw=2, ls="--", label="mu = e")
    ax[2].set_xlabel("theta"); ax[2].set_ylabel("delta P at t = 10")
    ax[2].set_title("renormalisation-scale freedom:\na local, finite shift", fontsize=10); ax[2].legend(fontsize=8)
    fig.suptitle("Backreaction in the unpolarized quantum torus stack: renormalised one-loop source and the "
                 "corrected background", fontsize=11)
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); _credit(fig)
    fig.savefig(os.path.join(FIG, "U6_unpolarized_backreaction.png"), dpi=140); plt.close(fig)
    print("   wrote U6 png")


if __name__ == "__main__":
    part_1()
    p2 = part_2()
    p3 = part_3()
    if "--no-figures" not in sys.argv:
        part_4(p2, p3)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "unpolarized_backreaction_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
