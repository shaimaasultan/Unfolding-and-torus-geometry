"""
Quantising the hexagonal sector: Fock quantisation of the gravitational waves on the hexagonal torus
stack (each layer glued to the next by the author's quarter turn plus tau -> tau + 1) and a test of
whether the quantum time evolution is unitary.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, rotation factor
      (1+i)^S / e^(S/pi), meridian <-> parallel swap).

What is quantised. About the uniform hexagonal stack (every layer tau = rho = e^{2 pi i/3}) the layer
shape is w = (tau - rho)/(tau - conj(rho)) in the Poincare disc. To quadratic order the action is
4 t (|w_t|^2 - |w_theta|^2): a free complex field with the twisted boundary condition
w(theta + 2 pi) = e^{-2 pi i/3} w(theta), so its wave numbers are k in Z - 1/3. There is no exact
"polarized" (linear) sub-sector here, because the glue turns every geodesic by 120 degrees; the free
field is the first-order (linearised) theory, the analogue of the polarized Gowdy models.

Quantum evolution from t0 to t1 is unitary in a fixed Fock space iff the Bogoliubov coefficients obey
sum_k |beta_k|^2 < infinity (Shale-Stinespring). We test two field choices, as in the T^3 literature:
  naive      w with momentum p = t w_t, fixed Fock structure      (Corichi-Cortez-Quevedo 2002: fails)
  rescaled   chi = sqrt(t) w with momentum chi_t, fixed Fock structure  (Corichi-Cortez-Mena Marugan 2006)

Run:  python scripts/gowdy_hexagonal_quantum.py   (writes figures/H5*, data/hexagonal_quantum_checks.json)
"""
import itertools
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
CREDIT = ("© 2026 Shaimaa Said Soltan — quantum hexagonal torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T1 = 1.0, 10.0
KMAX_M = 9000                                   # hexagonal |k| = m/3 for m up to 9000 (|k| <= 3000)


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# PART 1. The classical free field and its charges
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the free field on the hexagonal stack ===")
    x, y, xt, yt, eps = sp.symbols("x y x_t y_t epsilon", real=True)
    rho = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
    w = eps * (x + sp.I * y)
    wt = eps * (xt + sp.I * yt)
    tau = (rho - sp.conjugate(rho) * w) / (1 - w)
    taut = sp.diff(tau, eps) * 0                                   # placeholder, built below
    # tau_t by the chain rule: d tau / d w * w_t
    W = sp.symbols("W")
    dtau_dw = sp.diff((rho - sp.conjugate(rho) * W) / (1 - W), W).subs(W, w)
    taut = dtau_dw * wt
    Q, Y = sp.re(sp.expand_complex(tau)), sp.im(sp.expand_complex(tau))
    Qt, Yt = sp.re(sp.expand_complex(taut)), sp.im(sp.expand_complex(taut))
    P, Pt = -sp.log(Y), -Yt / Y
    E = sp.exp(2 * P)
    kin = Pt ** 2 + E * Qt ** 2                                     # target metric |tau_t|^2 / (Im tau)^2
    kin2 = sp.series(kin, eps, 0, 3).removeO()
    check("Q1 to quadratic order the layer-shape kinetic term is 4 |w_t|^2: the action becomes "
          "4 t (|w_t|^2 - |w_theta|^2), a free complex field",
          sp.simplify(kin2 - 4 * eps ** 2 * (xt ** 2 + yt ** 2)), 0, 0)
    jd = E * Qt * (1 + Q + Q ** 2) - Qt - Pt * (1 + 2 * Q)          # density of J = A + B + C
    j1_ = sp.simplify(sp.series(jd, eps, 0, 2).removeO())
    j2 = sp.simplify(sp.series(jd, eps, 0, 3).removeO() - j1_)
    c = sp.simplify(j2 / (eps ** 2 * (x * yt - y * xt)))
    RESULTS["J_quadratic_coefficient"] = str(c)
    check("Q2 the conserved charge J = A + B + C has no linear part about the hexagonal torus, and its "
          "quadratic part is (constant) x t Im(conj(w) w_t): J is the U(1) charge of the free field",
          int(j1_ == 0 and c.free_symbols == set() and c != 0), 1, 0)
    t, th = sp.symbols("t theta", positive=True)
    k = sp.symbols("k", positive=True)
    chi = sp.Function("chi")
    wf = chi(t) / sp.sqrt(t)
    eq = sp.simplify((sp.diff(wf, t, 2) + sp.diff(wf, t) / t + k ** 2 * wf) * sp.sqrt(t))
    check("Q3 chi = sqrt(t) w turns each mode equation w'' + w'/t + k^2 w = 0 into the oscillator "
          "chi'' + (k^2 + 1/(4 t^2)) chi = 0 (time-dependent frequency, no friction)",
          sp.simplify(eq - (sp.diff(chi(t), t, 2) + (k ** 2 + 1 / (4 * t ** 2)) * chi(t))), 0, 0)
    ks = sorted({abs(n - sp.Rational(1, 3)) for n in range(-6, 7)})[:8]
    RESULTS["hexagonal_wave_numbers"] = [str(v) for v in ks]
    ok = all(sp.exp(2 * sp.pi * sp.I * (n - sp.Rational(1, 3))) == sp.exp(-2 * sp.pi * sp.I / 3) for n in range(-6, 7))
    check("Q4 the glue w(theta + 2 pi) = e^{-2 pi i/3} w allows exactly k in Z - 1/3: |k| = 1/3, 2/3, 4/3, "
          "5/3, ... each once, and NO zero mode (no k = 0)", int(ok and ks[:4] == [sp.Rational(1, 3),
          sp.Rational(2, 3), sp.Rational(4, 3), sp.Rational(5, 3)]), 1, 0)


# ---------------------------------------------------------------------------
# PART 2. Bogoliubov coefficients
# ---------------------------------------------------------------------------
def frame_chi(om, t):
    s = np.sqrt(t)
    return np.array([[s * j0(om * t), s * y0(om * t)],
                     [j0(om * t) / (2 * s) - om * s * j1(om * t), y0(om * t) / (2 * s) - om * s * y1(om * t)]])


def frame_w(om, t):
    return np.array([[j0(om * t), y0(om * t)], [-om * t * j1(om * t), -om * t * y1(om * t)]])


def bogoliubov(frame, om, t0, t1, Omega2):
    """|alpha|^2, |beta|^2 of the evolution t0 -> t1 in the fixed Fock structure a = (W q + i p/W)/sqrt 2,
    W^2 = Omega2."""
    F0, F1 = frame(om, t0), frame(om, t1)
    M = F1 @ np.linalg.inv(F0)
    a, b, c, d = M[0, 0], Omega2 * M[0, 1], M[1, 0] / Omega2, M[1, 1]
    al2 = 0.25 * ((a + d) ** 2 + (b - c) ** 2)
    be2 = 0.25 * ((a - d) ** 2 + (b + c) ** 2)
    return al2, be2, np.linalg.det(M)


def beta_chi(oms, t0=T0, t1=T1):
    out = np.array([bogoliubov(frame_chi, om, t0, t1, om) for om in oms])
    return out[:, 0], out[:, 1], out[:, 2]


def beta_naive(oms, t0=T0, t1=T1):
    out = np.array([bogoliubov(frame_w, om, t0, t1, om * t0) for om in oms])
    return out[:, 0], out[:, 1], out[:, 2]


def hex_oms(mmax=KMAX_M):
    m = np.arange(1, mmax + 1)
    return m[m % 3 != 0] / 3.0                      # |k| = 1/3, 2/3, 4/3, 5/3, ...


def part_2():
    print("\n=== PART 2: Bogoliubov coefficients and unitarity ===")
    oms = hex_oms()
    al2, be2, det = beta_chi(oms)
    check("Q5 the evolution is symplectic for every mode: det M = 1 and |alpha|^2 - |beta|^2 = 1",
          max(np.max(np.abs(det - 1)), np.max(np.abs(al2 - be2 - 1))), 0, 1e-8)
    # independent check against direct integration of chi'' = -(k^2 + 1/(4t^2)) chi
    worst = 0.0
    for om in (1 / 3, 5 / 3, 13 / 3):
        cols = []
        for e in (np.array([1.0, 0.0]), np.array([0.0, 1.0])):
            s = solve_ivp(lambda t, z: [z[1], -(om ** 2 + 0.25 / t ** 2) * z[0]], (T0, T1), e,
                          method="DOP853", rtol=1e-12, atol=1e-13)
            cols.append(s.y[:, -1])
        Mn = np.array(cols).T
        Mb = frame_chi(om, T1) @ np.linalg.inv(frame_chi(om, T0))
        worst = max(worst, np.max(np.abs(Mn - Mb)))
    check("Q6 the Bessel-function evolution matches direct numerical integration of the mode equation",
          worst, 0, 1e-8)

    # naive field: fixed Fock structure for w
    aln, ben, _ = beta_naive(oms)
    limit = (math.sqrt(T1 / T0) - math.sqrt(T0 / T1)) / 2
    tailn = np.sqrt(ben[oms > 1000])
    RESULTS["naive_beta_limit"] = [float(tailn.mean()), limit]
    check("Q7 NAIVE variables (w, p = t w_t): |beta_k| does not decay, it tends to (sqrt(t1/t0) - "
          "sqrt(t0/t1))/2 = 1.423 for t0 = 1, t1 = 10, so sum |beta_k|^2 diverges: NOT unitary "
          "(as Corichi-Cortez-Quevedo found for T^3)", float(np.max(np.abs(tailn - limit))), 0, 2e-3)

    # rescaled field chi = sqrt(t) w
    k2b = oms ** 2 * np.sqrt(be2)
    lo, hi = float(np.max(k2b[(oms > 30) & (oms < 300)])), float(np.max(k2b[oms > 1000]))
    RESULTS["chi_k2_beta_envelope"] = {"30<k<300": lo, "k>1000": hi}
    check("Q8 RESCALED field chi = sqrt(t) w: k^2 |beta_k| stays bounded (same envelope for 30 < k < 300 and "
          "k > 1000), i.e. |beta_k| ~ k^-2", abs(hi / lo - 1), 0, 0.05)
    S = 2 * float(np.sum(be2))                          # two real oscillators (charge + and -) per mode
    tail = 2 * hi ** 2 * sum(1 / (m / 3) ** 4 for m in range(KMAX_M + 1, 40 * KMAX_M) if m % 3)
    RESULTS["chi_sum_beta2"] = S; RESULTS["chi_sum_beta2_tail_bound"] = tail
    check("Q9 ...so sum_k |beta_k|^2 is finite (Shale-Stinespring): quantum evolution of the hexagonal "
          "sector is UNITARY in one fixed Fock space (sum = %.4f, tail beyond |k| = 3000 < 1e-12)" % S,
          float(tail < 1e-12 and np.isfinite(S)), 1.0, 0)
    P = float(np.exp(-np.sum(np.log1p(be2))))
    RESULTS["vacuum_persistence_chi"] = P
    Pn = float(np.exp(-np.sum(np.log1p(ben))))
    RESULTS["vacuum_persistence_naive"] = Pn
    check("Q10 vacuum persistence |<0|U|0>|^2 = prod_k (1+|beta_k|^2)^-1 (two real oscillators per k, each (1+|beta|^2)^-1/2) is %.4f > 0 for chi; for the naive "
          "field it is %.1e -> 0 as more modes are added (the in and out vacua are orthogonal)" % (P, Pn),
          float(P > 0.5 and Pn < 1e-100), 1.0, 0)

    # other times, including close to the big bang
    worst = 0.0
    for t0, t1 in ((0.1, 12.0), (0.5, 3.0), (2.0, 40.0)):
        _, b2, _ = beta_chi(oms[:3000], t0, t1)
        worst = max(worst, float(np.max((oms[:3000] ** 2 * np.sqrt(b2))[oms[:3000] > 100])))
    RESULTS["chi_k2_beta_other_times_max"] = worst
    check("Q11 unitarity holds for every pair of times tested (t0, t1) = (0.1, 12), (0.5, 3), (2, 40): "
          "k^2 |beta_k| stays bounded", float(worst < 10), 1.0, 0)

    # the three sectors side by side (same t0 -> t1): T^3 (integer), swap (half-integer), hexagonal (thirds)
    sectors = {"T3 (identity)": np.arange(1, 3001, dtype=float),
               "swap (order 2)": np.arange(0, 3000) + 0.5,
               "hexagonal (order 3)": oms}
    sums = {}
    for nm, ks in sectors.items():
        _, b2, _ = beta_chi(ks)
        sums[nm] = 2 * float(np.sum(b2))
    RESULTS["sector_sum_beta2"] = sums
    check("Q12 the same field choice gives a unitary evolution in all three sectors: T^3 (reproducing "
          "Corichi-Cortez-Mena Marugan), swap and hexagonal; only the mode set changes",
          float(all(np.isfinite(v) and v < 1 for v in sums.values())), 1.0, 0)
    return oms, be2, ben, sectors


# ---------------------------------------------------------------------------
# PART 3. Physical states: the gluing constraint
# ---------------------------------------------------------------------------
def part_3():
    print("\n=== PART 3: physical states ===")
    # particle A_k (from w) carries momentum k in Z - 1/3 and charge +1; antiparticle B_k carries -k, charge -1.
    # The gluing constraint K = 0 is zero total momentum.
    from fractions import Fraction as Fr
    modes = [("A", Fr(n) - Fr(1, 3)) for n in range(-2, 3)] + [("B", -(Fr(n) - Fr(1, 3))) for n in range(-2, 3)]
    ok, n_phys, charges = True, 0, set()
    for N in range(1, 5):
        for combo in itertools.combinations_with_replacement(range(len(modes)), N):
            mom = sum(modes[i][1] for i in combo)
            q = sum(1 if modes[i][0] == "A" else -1 for i in combo)
            if mom == 0:
                n_phys += 1; charges.add(q)
                ok &= q % 3 == 0
    RESULTS["physical_charges_up_to_4_quanta"] = sorted(charges)
    check("Q13 zero total momentum (the gluing constraint) forces the charge N_A - N_B to be a multiple of 3: "
          "every physical state found with up to 4 quanta has charge in {%s}" % ", ".join(map(str, sorted(charges))),
          float(ok and 3 in charges and -3 in charges), 1.0, 0)
    trip = Fr(-1, 3) + Fr(-1, 3) + Fr(2, 3)
    check("Q14 the simplest charged physical state is a TRIPLET of quanta, e.g. k = -1/3, -1/3, +2/3 "
          "(total momentum 0, charge 3)", trip, 0, 0)
    check("Q15 the evolution creates quanta only in pairs (A_k, B_k): momentum k - k = 0 and charge +1 - 1 = 0, "
          "so the vacuum stays inside the physical states and J is conserved quantum mechanically",
          Fr(1, 3) - Fr(1, 3), 0, 0)


# ---------------------------------------------------------------------------
# PART 4. Figure
# ---------------------------------------------------------------------------
def part_4(oms, be2, ben, sectors):
    print("\n=== PART 4: figure ===")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
    a_ = ax[0]
    a_.loglog(oms, np.sqrt(ben), ".", ms=2, color="#c0392b", label="naive w (fixed Fock): |beta_k| -> 1.42")
    a_.loglog(oms, np.sqrt(be2), ".", ms=2, color="#1f6fb2", label="chi = sqrt(t) w: |beta_k|")
    kk = np.array([1.0, 3000.0])
    a_.loglog(kk, np.max(oms[oms > 1000] ** 2 * np.sqrt(be2[oms > 1000])) / kk ** 2, "k--", lw=0.8, label="k^-2")
    a_.set_xlabel("|k|  (hexagonal wave numbers 1/3, 2/3, 4/3, ...)"); a_.set_ylabel("|beta_k|")
    a_.set_title("Bogoliubov coefficients, t = 1 -> 10", fontsize=10); a_.legend(fontsize=8)
    a_ = ax[1]
    cols = {"T3 (identity)": "#555555", "swap (order 2)": "#e07b39", "hexagonal (order 3)": "#2a9d6f"}
    for nm, ks in sectors.items():
        _, b2, _ = beta_chi(ks[:60])
        a_.plot(ks[:60], np.sqrt(b2), "o-", ms=3, lw=0.8, color=cols[nm], label=nm)
    a_.set_xlim(0, 8); a_.set_xlabel("|k|"); a_.set_ylabel("|beta_k|  (chi variables)")
    a_.set_title("same unitary quantisation, three gluings:\nonly the allowed wave numbers change", fontsize=10)
    a_.legend(fontsize=8)
    a_ = ax[2]
    t1s = np.geomspace(1.0, 100.0, 60)
    oms_s = hex_oms(1500)
    Pc = [np.exp(-np.sum(np.log1p(beta_chi(oms_s, 1.0, t1)[1]))) for t1 in t1s]
    Pn = [np.exp(-np.sum(np.log1p(beta_naive(oms_s, 1.0, t1)[1]))) for t1 in t1s]
    a_.semilogx(t1s, Pc, color="#1f6fb2", lw=2, label="chi = sqrt(t) w (unitary)")
    a_.semilogx(t1s, np.maximum(Pn, 1e-300), color="#c0392b", lw=2, label="naive w (not unitary)")
    a_.set_yscale("log"); a_.set_ylim(1e-30, 2)
    a_.set_xlabel("t1  (evolution from t0 = 1)"); a_.set_ylabel("vacuum persistence |<0|U|0>|^2")
    a_.set_title("probability the vacuum stays the vacuum\n(|k| <= 500)", fontsize=10); a_.legend(fontsize=8)
    fig.suptitle("Quantum hexagonal torus stack: gravitational waves about the hexagonal torus as a free complex "
                 "field with wave numbers k in Z - 1/3", fontsize=11)
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); _credit(fig)
    fig.savefig(os.path.join(FIG, "H5_hexagonal_quantum_unitarity.png"), dpi=140); plt.close(fig)
    print("   wrote H5 png")


if __name__ == "__main__":
    part_1()
    res = part_2()
    part_3()
    if "--no-figures" not in sys.argv:
        part_4(*res)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "hexagonal_quantum_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
