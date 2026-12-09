"""
The area clock: the author's B and A waves also bend the layer area, R = T + r.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (the clock S, B, A = p/d, the GeoGebra model).

Step 1 of the plan for the Hamiltonian constraint H = 0 (sec. 13.21). Sec. 13.20 found that once the waves vary
around the stack, the two equations for lambda (time and momentum constraint) disagree by exactly the waves'
energy along the layers. The cure: the layer area R is no longer exactly the clock T. With
    ds^2 = e^{2a} (-dT^2 + dtheta^2) + R h,   a = -(1/4) ln T + lambda/4,   R = T + r,
the 4D Einstein equations R_{++} = R_{--} = 0 at second order give (verified symbolically, AC1)
    d_pm lambda = 2 T c <(d_pm P)^2> + 4 d_pm^2 r - d_pm r / T + r / (2 T^2),        d_pm = (d_T +- d_theta)/2,
so lambda_T = T c <P_T^2 + P_theta^2> + 2 (r_TT + r_thth) - r_T/T + r/T^2,
   lambda_theta = 2 T c <P_T P_theta> + 4 r_Ttheta - r_theta/T.
They fit together only if the area obeys
    r_TT - r_thth = (1/2) c K^2 T^{-1/2} <P^2>         (the waves' energy along the layers bends the area)
with r = r_T = 0 at T = 1 (the area starts equal to the clock).

  AC1  the second-order lambda equation follows from the 4D Einstein equations (sympy, exact)
  AC2  a constant rescaling of the area (r = eps T) changes nothing (pure gauge), exactly
  AC3  the balanced stack (sec. 13.20): with the area equation, the two lambda equations agree (the 6 % gap closes)
  AC4  without it, the old gap of sec. 13.20 comes back (consistency with BS3)
  AC5  uniform stack: the corrected lambda is the sec. 13.19 lambda minus r/T, exactly
  AC6  the corrected lambda is still a Pythagorean sum (no cross term; same time function for every wave)
  AC7  the corrected prefactor: C' = lambda / [(T^{1/4} - 1)/Im tau (B^2 + A_eff^2)] at t_c = 4 pi and late times,
       against the predicted late value 0.8 x 32.1 = 25.7
  AC8  the area runs ahead of the clock: r/T at the author's defaults; the balanced stack's lambda stays uniform

Run:  python scripts/gowdy_area_clock.py   (writes figures/AC1_area_clock.png, data/area_clock_checks.json)
"""
import json
import math
import os

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data and figures CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the "
            "torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
}
CREDIT = "© 2026 Shaimaa Said Soltan — the area clock: the B and A waves bend the layer area (extends Unfolding and torus geometry) — CC BY 4.0"
CHECKS, RESULTS = [], {}
C = 2.0
KAPPA = 0.3187
Y = 0.49354158790847524
T1 = 1 + 4 * math.pi


def check(name, ok, info=""):
    CHECKS.append({"name": name, "passed": bool(ok), "info": info})
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {info}")


def symbolic_checks():
    xp, xm, eps = sp.symbols("x_p x_m epsilon", positive=True)
    t = (xp + xm) / 2                                  # x_pm = T +- theta, so d_pm T = 1/2
    r = sp.Function("r")(xp, xm); lam = sp.Function("lam")(xp, xm); Q = sp.Function("Q")(xp, xm)
    R = t + eps * r; a = -sp.log(t) / 4 + eps * lam / 4
    ok1, ok2 = True, True
    for d in (xp, xm):
        # R_{pm pm} of the 4D metric e^{2a}(-dT^2 + dth^2) + R h, h unimodular; eps*Q = (1/4) tr(h^-1 d h)^2
        E = (2 * sp.diff(a, d) * sp.diff(R, d) - sp.diff(R, d, 2)) / R + sp.diff(R, d) ** 2 / (2 * R ** 2) - eps * Q
        e = sp.series(E, eps, 0, 2).removeO()
        ok1 &= sp.simplify(e.coeff(eps, 0)) == 0
        dlam = sp.solve(sp.Eq(e.coeff(eps, 1), 0), sp.diff(lam, d))[0]
        mine = 4 * t * Q + 4 * sp.diff(r, d, 2) - sp.diff(r, d) / t + r / (2 * t ** 2)
        ok1 &= sp.simplify(dlam - mine) == 0
        # gauge: r = T (constant rescaling of the area), no waves: lambda must not change
        g = mine.subs(Q, 0).subs(r, t).doit()
        ok2 &= sp.simplify(g) == 0
    return ok1, ok2


# ---------------------------------------------------------------------------------------------- balanced stack
def balanced(aB, aA, KB2, KA2, T_end, with_area=True, n=1, T_eval=None):
    """Fourier components (1, cos 2 theta) of lambda and r for P = aB W_B cos(theta) s_B + aA W_A sin(theta) s_A."""
    s_area = 1.0 if with_area else 0.0

    def rhs(T, z):
        WB, WBd, WA, WAd, r0, r0d, r2, r2d, L0, L2 = z
        WBdd = -WBd / T - (n * n + KB2 * T ** -1.5) * WB
        WAdd = -WAd / T - (n * n + KA2 * T ** -1.5) * WA
        eB, eA = KB2 * aB * aB * WB * WB, KA2 * aA * aA * WA * WA
        S0 = 0.25 * C * T ** -0.5 * (eB + eA) * s_area
        S2 = 0.25 * C * T ** -0.5 * (eB - eA) * s_area
        r0dd = S0
        r2dd = S2 - 4 * r2
        kin0 = 0.5 * T * C * (aB * aB * WBd * WBd + aA * aA * WAd * WAd + aB * aB * WB * WB + aA * aA * WA * WA)
        kin2 = 0.5 * T * C * (aB * aB * WBd * WBd - aA * aA * WAd * WAd - aB * aB * WB * WB + aA * aA * WA * WA)
        L0d = kin0 + 2 * r0dd - r0d / T + r0 / T ** 2
        L2d = kin2 + 2 * (r2dd - 4 * r2) - r2d / T + r2 / T ** 2
        return [WBd, WBdd, WAd, WAdd, r0d, r0dd, r2d, r2dd, L0d, L2d]

    if T_eval is None:
        T_eval = np.linspace(1, T_end, 1500)
    s = solve_ivp(rhs, (1, T_end), [1, 0, 1, 0, 0, 0, 0, 0, 0, 0], t_eval=T_eval, method="DOP853",
                  rtol=1e-11, atol=1e-14)
    WB, WBd, WA, WAd, r0, r0d, r2, r2d, L0, L2 = s.y
    T = s.t
    # momentum constraint, sin(2 theta) coefficient, and d lambda / d theta from the time equation
    M = T * C * (-aB * aB * WB * WBd + aA * aA * WA * WAd) - 8 * r2d + 2 * r2 / T
    return dict(T=T, L0=L0, L2=L2, r0=r0, r2=r2, M=M, dth=-2 * L2)


# ---------------------------------------------------------------------------------------------- uniform stack
def uniform(waves, T_end, T_eval=None):
    """waves: list of (K2, W0). Returns lambda_13.19, lambda_true, r for a uniform stack (no theta dependence)."""
    nw = len(waves)

    def rhs(T, z):
        out = np.zeros_like(z)
        kin = pot = 0.0
        for j, (K2v, _) in enumerate(waves):
            W, Wd = z[2 * j], z[2 * j + 1]
            out[2 * j] = Wd
            out[2 * j + 1] = -Wd / T - K2v * T ** -1.5 * W
            kin += T * C * Wd * Wd
            pot += C * K2v * T ** -0.5 * W * W
        r, rd = z[2 * nw], z[2 * nw + 1]
        rdd = 0.5 * pot
        out[2 * nw], out[2 * nw + 1] = rd, rdd
        out[2 * nw + 2] = kin + pot                              # lambda of sec. 13.19
        out[2 * nw + 3] = kin + 2 * rdd - rd / T + r / T ** 2    # corrected lambda
        return out

    z0 = []
    for (_, W0) in waves:
        z0 += [W0, 0.0]
    z0 += [0, 0, 0, 0]
    if T_eval is None:
        T_eval = np.linspace(1, T_end, 1500)
    s = solve_ivp(rhs, (1, T_end), z0, t_eval=T_eval, method="DOP853", rtol=1e-11, atol=1e-14)
    return s.t, s.y[2 * nw], s.y[2 * nw + 2], s.y[2 * nw + 3]


def main():
    print("The area clock (step 1 of H = 0) — Shaimaa Said Soltan")
    ok1, ok2 = symbolic_checks()
    check("AC1 the second-order lambda equation follows from the 4D Einstein equations (sympy)", ok1, "exact")
    check("AC2 a constant rescaling of the area changes nothing (pure gauge)", ok2, "exact")

    # balanced stack with the author's defaults (same set-up as sec. 13.20)
    p, d = 9, 1
    KB2 = 4 * math.pi ** 2 / Y
    KA2 = 4 * math.pi ** 2 * (d * d / Y + p * p * Y)
    Aeff = 0.15 * d * math.sqrt(1 + (p / d) ** 2 * Y ** 2)
    rho = math.hypot(0.55, Aeff)
    aB = KAPPA * rho
    aA = KAPPA * rho / (d * math.sqrt(1 + (p / d) ** 2 * Y ** 2))
    new = balanced(aB, aA, KB2, KA2, T1)
    old = balanced(aB, aA, KB2, KA2, T1, with_area=False)
    scale = np.max(np.abs(new["L0"]))
    gap_new = np.max(np.abs(new["dth"] - new["M"])) / scale
    gap_old = np.max(np.abs(old["dth"] - old["M"])) / np.max(np.abs(old["L0"]))
    check("AC3 with the area clock the two lambda equations agree (balanced stack)", gap_new < 1e-8,
          f"gap {gap_new:.1e} of lambda")
    check("AC4 without it the sec. 13.20 gap returns", 0.03 < gap_old < 0.12, f"gap {100*gap_old:.1f}% of lambda")
    RESULTS["gap"] = {"with_area_clock": gap_new, "without": gap_old}

    # uniform stack: identity, Pythagorean form, new prefactor
    tau_waves = lambda B, WA, pp, dd: ([(KB2, KAPPA * B)] if B else []) + \
        ([(4 * math.pi ** 2 * (dd * dd / Y + pp * pp * Y), KAPPA * WA)] if WA else [])
    Ts, r, l_old, l_new = uniform(tau_waves(0.55, 0.15, 9, 1), T1)
    e5 = np.max(np.abs(l_new - (l_old - r / Ts))) / np.max(np.abs(l_old))
    check("AC5 uniform stack: corrected lambda = sec. 13.19 lambda - r/T", e5 < 1e-9, f"{e5:.1e}")

    def bracket(B, WA, pp, dd):
        return B ** 2 + (dd * WA) ** 2 + ((pp / dd) * dd * WA * Y) ** 2

    cases = [(0.55, 0, 0, 1), (0, 0.15, 9, 1), (0.55, 0.15, 9, 1), (0.3, 0.1, 5, 5), (0.2, 0.1, -3, 2)]
    Tchk = np.array([1.0, T1, 1e2, 1e3])
    ratios = []
    for cs in cases:
        _, _, _, ln = uniform(tau_waves(*cs), 1e3, T_eval=Tchk)
        ratios.append(ln[1:] / ((Tchk[1:] ** 0.25 - 1) / Y * bracket(*cs)))
    ratios = np.array(ratios)
    spread = np.max(np.abs(ratios / ratios.mean(axis=0) - 1))
    lb = uniform(tau_waves(0.55, 0, 0, 1), T1, T_eval=[1, T1])[3][-1]
    la = uniform(tau_waves(0, 0.15, 9, 1), T1, T_eval=[1, T1])[3][-1]
    lab = uniform(tau_waves(0.55, 0.15, 9, 1), T1, T_eval=[1, T1])[3][-1]
    add = abs(lab - lb - la) / lab
    check("AC6 the corrected lambda is still a Pythagorean sum", spread < 3e-3 and add < 1e-10,
          f"same time function for all 5 cases to {spread:.1e}; cross term {add:.1e}")
    Cp = ratios.mean(axis=0)
    RESULTS["prefactor"] = {"T": Tchk[1:].tolist(), "C_corrected": Cp.tolist(), "C_old": 32.08, "late_prediction": 0.8 * 32.08}
    # late-time value from a long run (T up to 1e6)
    Tl = np.array([1.0, 1e4, 1e5, 1e6])
    _, _, _, lnl = uniform(tau_waves(0.55, 0, 0, 1), 1e6, T_eval=Tl)
    Cl = lnl[1:] / ((Tl[1:] ** 0.25 - 1) / Y * bracket(0.55, 0, 0, 1))
    check("AC7 the corrected prefactor tends to 0.8 x 32.1 = 25.7 at late times", abs(Cl[-1] / (0.8 * 32.08) - 1) < 0.03,
          f"C' = {Cp[0]:.1f} at t_c = 4 pi, {Cp[1]:.1f} (T = 100), {Cp[2]:.1f} (T = 1000), {Cl[-1]:.1f} (T = 10^6)")
    RESULTS["prefactor"]["C_late"] = Cl.tolist()

    # area runs ahead; balanced stack stays uniform
    Ts, r, l_old, l_new = uniform(tau_waves(0.55, 0.15, 9, 1), T1)
    with np.errstate(invalid="ignore", divide="ignore"):
        nonu = np.abs(new["L2"]) / np.abs(new["L0"])     # lambda = 0 at T = 1
    check("AC8 the area runs ahead of the clock; the balanced stack stays balanced",
          r[-1] > 0 and np.max(nonu[new["T"] > 1.5]) < 0.10,
          f"r/T = {r[-1]/Ts[-1]:.2f} at t_c = 4 pi (defaults); balanced-stack non-uniformity {100*np.max(nonu[new['T']>1.5]):.1f}%")
    lim = math.sqrt(0.1 / (r[-1] / Ts[-1]))      # r is quadratic in the wave sizes
    RESULTS["area_size_limit_10pct"] = {"B_slider_max": 0.55 * lim, "WA_slider_max": 0.15 * lim}
    print(f"  r/T stays below 10% up to t_c = 4 pi for B <= {0.55*lim:.3f}, WA <= {0.15*lim:.3f}")
    RESULTS["area"] = {"r_over_T_end": float(r[-1] / Ts[-1]), "lambda_old_end": float(l_old[-1]),
                       "lambda_new_end": float(l_new[-1]), "balanced_nonuniformity_max": float(np.max(nonu[new["T"] > 1.5]))}

    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    ax[0].plot(Ts - 1, r / Ts, color="#238c91")
    ax[0].set_title("the area runs ahead of the clock: r / T"); ax[0].set_xlabel("t_c")
    ax[1].plot(Ts - 1, l_old, color="#999", ls="--", label="λ of §13.19 (provisional)")
    ax[1].plot(Ts - 1, l_new, color="#2864c3", label="λ with the area clock")
    ax[1].set_title("λ at the default sliders"); ax[1].set_xlabel("t_c"); ax[1].legend(fontsize=8)
    ax[2].plot(old["T"] - 1, (old["dth"] - old["M"]) / np.max(np.abs(old["L0"])), color="#c01e2d", label="without the area clock (§13.20)")
    ax[2].plot(new["T"] - 1, (new["dth"] - new["M"]) / scale, color="#2864c3", label="with the area clock")
    ax[2].set_title("gap between the two λ equations (balanced stack)"); ax[2].set_xlabel("t_c"); ax[2].legend(fontsize=8)
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(ROOT, "figures", "AC1_area_clock.png"), dpi=130); plt.close(fig)

    npass = sum(c["passed"] for c in CHECKS)
    print(f"{npass}/{len(CHECKS)} checks passed")
    print("  results:", json.dumps(RESULTS, default=float)[:600])
    with open(os.path.join(ROOT, "data", "area_clock_checks.json"), "w", encoding="utf-8") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=2, default=float)


if __name__ == "__main__":
    main()
