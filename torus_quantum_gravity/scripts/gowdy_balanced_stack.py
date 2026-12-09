"""
The balanced stack: the author's B and A waves trade places around the stack while lambda stays balanced.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (B, A = p/d, the GeoGebra torus model).

The author's balance (sec. 13.19, BR9): lambda = C (T^{1/4} - 1)/Im tau [B^2 + A_eff^2] with
A_eff = d WA sqrt(1 + A^2 Im tau^2), so for a given lambda, B = rho cos(theta) and A_eff = rho sin(theta).
Here theta is the stack angle itself: layer theta carries the B wave with size rho cos(theta) and the A wave with
size rho sin(theta), so every layer carries the same total.

Because the sizes now change along the stack, each wave also has one wave around the stack (n = 1):
    W'' + W'/T + (1 + K^2 T^{-3/2}) W = 0,
and lambda(T, theta) must satisfy two equations together (layer-averaged; c = 2 as in sec. 13.19):
    time:      lambda_t     = T c < P_t^2 + P_theta^2 + T^{-3/2} |grad_layer P|^2 >     (the sec. 13.19 model)
    momentum:  lambda_theta = 2 T c < P_t P_theta >                                       (momentum constraint)
With P(T, theta) = a_B cos(theta) W_B(T) s_B + a_A sin(theta) W_A(T) s_A everything reduces to 1D integrals:
    lambda(T, theta) = cos^2(theta) [I_B + J_A] + sin^2(theta) [I_A + J_B],
    I_X = int T c a_X^2 (W_X'^2 + K_X^2 T^{-3/2} W_X^2),   J_X = int T c a_X^2 W_X^2.

  BS1  lambda closes around the stack: the momentum constraint integrates to zero over theta
  BS2  without the layer waves (K = 0, pure Gowdy) the time and momentum equations for lambda agree exactly
  BS3  with the layer waves they do not agree; the gap is exactly 2 c a^2 K^2 T^{-1/2} W^2 integrated (2x for the
       sec. 13.19 model, 1x if lambda keeps only P_t^2 + P_theta^2). This gap is the missing back-reaction on the
       area clock: the waves' energy along the layers bends the layer area itself, so the area is no longer
       exactly the clock T (Box R != 0). It must be included before lambda can be trusted along the stack.
  BS4  the balance: how uniform lambda is around the stack, at the author's default sliders, over t_c = 0..4 pi
  BS5  the balance dips once the wave around the stack (n = 1) outweighs the layer wave (K^2 T^{-3/2} < 1),
       between T = K_B^{4/3} = 18.6 and K_A^{4/3} = 140, and then restores itself: late on each wave shares its
       energy equally between motion (on the cos^2 layers) and the stack gradient (on the sin^2 layers)

Run:  python scripts/gowdy_balanced_stack.py   (writes figures/BS1_balanced_stack.png, data/balanced_stack_checks.json)
"""
import json
import math
import os

import numpy as np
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
CREDIT = "© 2026 Shaimaa Said Soltan — the balanced stack: B and A trade places around the stack (extends Unfolding and torus geometry) — CC BY 4.0"
CHECKS, RESULTS = [], {}
C = 2.0
KAPPA = 0.3187
Y = 0.49354158790847524


def check(name, ok, info=""):
    CHECKS.append({"name": name, "passed": bool(ok), "info": info})
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {info}")


def run(K2, a, T1, n=1, T_eval=None):
    """One wave with layer wave number^2 K2, stack wave number n, size a. Returns T and the integrals."""
    def rhs(T, z):
        W, Wd = z[0], z[1]
        Wdd = -Wd / T - (n * n + K2 * T ** -1.5) * W
        return [Wd, Wdd,
                T * C * a * a * Wd * Wd,                              # kinetic part of I
                T * C * a * a * K2 * T ** -1.5 * W * W,               # layer-gradient part of I
                T * C * a * a * n * n * W * W,                        # J (gradient around the stack)
                C * a * a * K2 * T ** -0.5 * W * W]                   # the gap integrand / 2
    if T_eval is None:
        T_eval = np.linspace(1, T1, 1500)
    s = solve_ivp(rhs, (1, T1), [1.0, 0.0, 0, 0, 0, 0], t_eval=T_eval, method="DOP853", rtol=1e-11, atol=1e-14)
    W, Wd, Ik, Ip, J, G = s.y
    return dict(T=s.t, W=W, Wd=Wd, Ik=Ik, Ip=Ip, J=J, G=G, a=a)


def lam_parts(rB, rA, model="full"):
    """Coefficients of cos^2 and sin^2 in lambda(T, theta), and the momentum-constraint coefficient of sin(2 theta)."""
    IB = rB["Ik"] + (rB["Ip"] if model == "full" else 0)
    IA = rA["Ik"] + (rA["Ip"] if model == "full" else 0)
    cos2 = IB + rA["J"]
    sin2 = IA + rB["J"]
    # d lambda/d theta from the time equation: (sin2 - cos2) sin(2 theta)
    dth_time = sin2 - cos2
    # momentum constraint: 2 T c <P_t P_theta> = T c sin(2 theta) (-aB^2 W_B W_B' + aA^2 W_A W_A')
    T = rB["T"]
    dth_mom = T * C * (-rB["a"] ** 2 * rB["W"] * rB["Wd"] + rA["a"] ** 2 * rA["W"] * rA["Wd"])
    return cos2, sin2, dth_time, dth_mom


def main():
    print("The balanced stack — Shaimaa Said Soltan")
    T1 = 1 + 4 * math.pi
    # the author's defaults set the radius rho and the A wave (A = 9, d = 1)
    p, d = 9, 1
    KB2 = 4 * math.pi ** 2 / Y
    KA2 = 4 * math.pi ** 2 * (d * d / Y + p * p * Y)
    Aeff = 0.15 * d * math.sqrt(1 + (p / d) ** 2 * Y ** 2)
    rho = math.hypot(0.55, Aeff)
    aB = KAPPA * rho                                   # B wave: size rho cos(theta)
    aA = KAPPA * rho / (d * math.sqrt(1 + (p / d) ** 2 * Y ** 2))   # A wave: A_eff = rho sin(theta)
    RESULTS["setup"] = {"rho": rho, "theta_defaults_deg": math.degrees(math.atan2(Aeff, 0.55)), "aB": aB, "aA": aA,
                        "KB2_aB2": KB2 * aB ** 2, "KA2_aA2": KA2 * aA ** 2}
    print("  balance: K_B^2 a_B^2 =", round(KB2 * aB ** 2, 6), " K_A^2 a_A^2 =", round(KA2 * aA ** 2, 6))

    rB = run(KB2, aB, T1); rA = run(KA2, aA, T1)

    # BS1
    th = np.linspace(0, 2 * math.pi, 257)[:-1]
    cos2, sin2, dth_time, dth_mom = lam_parts(rB, rA)
    dth = th[1] - th[0]   # periodic sum over the full circle
    clos = np.max(np.abs([np.sum(dth_mom[i] * np.sin(2 * th)) * dth for i in range(0, len(rB["T"]), 50)]))
    check("BS1 lambda closes around the stack (momentum constraint integrates to zero)", clos < 1e-10, f"max {clos:.1e}")

    # BS2: pure Gowdy limit
    g0 = run(0.0, aB, T1); g1 = run(0.0, aA * 1.7, T1)
    c2, s2, dt0, dm0 = lam_parts(g0, g1)
    e2 = np.max(np.abs(dt0 - dm0)) / np.max(np.abs(dm0))
    check("BS2 without layer waves the two lambda equations agree (pure Gowdy)", e2 < 1e-8, f"max rel. gap {e2:.1e}")

    # BS3: the gap equals the missing area-clock term
    gap_full = dth_time - dth_mom
    pred_full = 2 * (rA["G"] - rB["G"])            # 2 c a^2 K^2 T^{-1/2} W^2 integrated, A minus B
    c2k, s2k, dtk, dmk = lam_parts(rB, rA, model="kinetic")
    gap_kin = dtk - dmk
    pred_kin = rA["G"] - rB["G"]
    e3 = max(np.max(np.abs(gap_full - pred_full)), np.max(np.abs(gap_kin - pred_kin))) / np.max(np.abs(pred_full))
    rel_gap = np.max(np.abs(gap_full)) / np.max(0.5 * (cos2 + sin2))
    check("BS3 with layer waves the gap is exactly the missing area-clock term", e3 < 1e-7,
          f"identity holds to {e3:.1e}; the gap is {100*rel_gap:.0f}% of lambda (sec. 13.19 model), "
          f"{100*np.max(np.abs(gap_kin))/np.max(0.5*(c2k+s2k)):.0f}% (kinetic-only)")
    RESULTS["gap"] = {"identity_error": e3, "gap_over_lambda_full": rel_gap,
                      "gap_over_lambda_kinetic": float(np.max(np.abs(gap_kin)) / np.max(0.5 * (c2k + s2k)))}

    # BS4: the balance at the author's defaults, t_c = 0..4 pi
    mean = 0.5 * (cos2 + sin2)
    nonu = np.abs(cos2 - sin2) / np.where(mean > 0, mean, np.nan)
    i_end = -1
    check("BS4 the balance: lambda the same on every layer to within 10% over t_c = 0..4 pi",
          np.nanmax(nonu[rB["T"] > 1.5]) < 0.10,
          f"non-uniformity at t_c = 4 pi: {100*nonu[i_end]:.1f}% (max after t_c = 0.5: {100*np.nanmax(nonu[rB['T']>1.5]):.1f}%)")
    RESULTS["balance"] = {"nonuniformity_end": float(nonu[i_end]), "nonuniformity_max": float(np.nanmax(nonu[rB["T"] > 1.5]))}

    # BS5: late times, the stack wave takes over
    T2 = 3000.0
    Tl = np.geomspace(1.5, T2, 400)
    rB2 = run(KB2, aB, T2, T_eval=Tl); rA2 = run(KA2, aA, T2, T_eval=Tl)
    c2l, s2l, _, _ = lam_parts(rB2, rA2)
    nonl = np.abs(c2l - s2l) / (0.5 * (c2l + s2l))
    TB, TA = KB2 ** (2 / 3), KA2 ** (2 / 3)
    win = (Tl > TB) & (Tl < TA)
    peak = nonl[win].max(); Tpeak = Tl[win][np.argmax(nonl[win])]; late = nonl[Tl > 2000].max()
    check("BS5 the balance dips between the crossovers K_B^{4/3} and K_A^{4/3}, then restores itself late",
          peak > 0.10 and late < 0.05,
          f"K^(4/3): B {TB:.1f}, A {TA:.0f}; peak non-uniformity {100*peak:.0f}% at T = {Tpeak:.0f}; "
          f"{100*late:.1f}% at T > 2000 (each wave shares its energy equally between motion and the stack gradient)")
    RESULTS["late"] = {"T_cross_B": TB, "T_cross_A": TA, "peak_nonuniformity": float(peak), "T_peak": float(Tpeak),
                       "nonuniformity_late_max": float(late)}

    # figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    TT, Tm = np.meshgrid(rB["T"] - 1, th, indexing="ij")
    LAM = cos2[:, None] * np.cos(th)[None, :] ** 2 + sin2[:, None] * np.sin(th)[None, :] ** 2
    im = ax[0].pcolormesh(np.degrees(th), rB["T"] - 1, LAM, shading="auto", cmap="viridis")
    ax[0].set_xlabel("stack angle θ (°)  —  B wave at 0°, 180°; A wave at 90°, 270°"); ax[0].set_ylabel("t_c")
    ax[0].set_title("λ(t, θ) around the balanced stack"); fig.colorbar(im, ax=ax[0])
    ax[1].plot(Tl - 1, 100 * nonl, color="#8e44ad")
    ax[1].axvline(TB - 1, color="#8e44ad", ls=":", lw=1); ax[1].axvline(TA - 1, color="#e67e22", ls=":", lw=1)
    ax[1].set_xscale("log"); ax[1].set_xlabel("t_c"); ax[1].set_ylabel("non-uniformity of λ around the stack (%)")
    ax[1].set_title("balance dips between the crossovers (dotted: K^{4/3}), then returns")
    ax[2].plot(rB["T"] - 1, dth_mom, color="#2864c3", label="momentum constraint: ∂λ/∂θ")
    ax[2].plot(rB["T"] - 1, dth_time, color="#c01e2d", ls="--", label="time equation: ∂λ/∂θ")
    ax[2].plot(rB["T"] - 1, gap_full, color="#777", lw=0.8, label="gap = missing area-clock term")
    ax[2].set_xlabel("t_c"); ax[2].set_title("the two λ equations (coefficient of sin 2θ)"); ax[2].legend(fontsize=8)
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(ROOT, "figures", "BS1_balanced_stack.png"), dpi=130); plt.close(fig)

    npass = sum(c["passed"] for c in CHECKS)
    print(f"{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(ROOT, "data", "balanced_stack_checks.json"), "w", encoding="utf-8") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=2, default=float)


if __name__ == "__main__":
    main()
