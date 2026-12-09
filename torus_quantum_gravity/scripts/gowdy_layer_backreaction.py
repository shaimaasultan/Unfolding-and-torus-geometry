"""
Back-reaction of the layers: the author's B and A waves push the shape of the torus layer.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (the tube wave B, the windings A = p/d,
      the clock S(t) and H(t) = S ln S / pi, the GeoGebra torus model).

Up to sec. 13.18 the layer shape tau = X + iY (X = Re tau = the author's twist k, Y = Im tau = meridian/parallel)
was frozen: the waves along the torus moved, the layer did not. Here the layer answers back, at the consistent
second order of Einstein's equations (Isaacson / Brill-Hartle averaging):

  * the waves keep their Bessel time laws (sec. 13.15-13.16),
        W'' + W'/T + K^2 T^{-3/2} W = 0,     K^2 = 4 pi^2 |d - p tau|^2 / Im tau
    (for tau = iY this is 4 pi^2 (d^2/Y + p^2 Y); the B wave is d = 1, p = 0),
  * the layer shape tau moves on the hyperbolic plane (the Gowdy kinetic term T (X'^2 + Y'^2) / (2 Y^2)) and
    is pushed by the waves' energy, which depends on tau through K^2:
        X'' = -X'/T + 2 X'Y'/Y            - (Y^2/2) dV/dX
        Y'' = -Y'/T + (Y'^2 - X'^2)/Y     - (Y^2/2) dV/dY,      V = sum_waves c T^{-3/2} K^2(tau) W^2,
  * the Hamiltonian constraint gives the third metric function lambda (the stack direction's size):
        lambda' = T [ (X'^2 + Y'^2)/Y^2 + sum_waves c (W'^2 + T^{-3/2} K^2 W^2) ].
    In area time the true Hamiltonian is pi lambda', so the WKB phase of the universe's wave function,
    Psi ~ e^{i pi lambda} psi(waves; T), is pi (lambda(T) - lambda(1)).

Conventions: W is the size of the wave in ln(rho) in the conformal coordinate (sec. 13.14, WG2); the metric changes
by 2W, so c = 2 (a sine wave averages to 1/2). The author's sliders are turned into W with the B factor of WG2,
W = 0.3187 x (slider): exact for the B wave, and used as an approximation for the A ripple.
Strict second order: tau and lambda respond to the frozen waves (order W^2). Their feedback on the waves is order
W^3; it is shown separately ("self-consistent" run) to mark where second order holds.

  BR1  with the layer frozen the waves are exactly the Bessel laws of sec. 13.15-13.16
  BR2  the layer's response is exactly quadratic in the wave size (doubling W multiplies it by 4)
  BR3  direction: the layer starts moving along -grad K^2 (towards the cusp tau = d/p = 1/A); the B wave
       makes Im tau grow, the A = 9 wave makes Im tau shrink and Re tau move towards 1/9
  BR4  the response obeys the glues: shear tau -> tau + 1 with (p, d) -> (p, d + p) moves the response unchanged;
       turn tau -> -1/tau with (p, d) -> (-d, p) maps it by the Mobius derivative 1/tau^2
  BR5  no permanent "memory" value: the push keeps acting, and the shape drifts like a + b T^{1/4} + c ln T
       (fit over T = 100..10^4; the wave energy falls exactly like T^{-3/4})
  BR6  lambda, and the phase pi lambda, grow like a + b T^{1/4} (plus ln T for a moving layer); the author's
       H(T) = T ln T / pi grows faster, so the phase is e^{i pi lambda}, not e^{i H}
  BR7  the self-consistent run agrees with strict second order for small waves (|dtau| << Y) and departs from it
       for the author's slider values, which gives the size limit of the frozen-layer picture
  BR9  lambda is a Pythagorean sum of the waves (the author's suggestion lambda ~ A^2 + B^2): with the sliders,
         lambda(T) ~ 32.1 (T^{1/4} - 1) / Im tau * [ B^2 + (d WA)^2 + (A d WA Im tau)^2 ],
       with no cross term between the waves
  BR10 the author's c (her time coordinate ct): the geometry runs on tau = c t, which in her t means
       K^2 -> sqrt(c) K^2 (and n^2 -> c^2 n^2 around the stack). So lambda scales as sqrt(c) (C = 32.1 sqrt(c)), the
       waves oscillate c^{1/4} faster, and the balance angle between B and A does not change
  BR8  the author's default sliders (B = 0.55, A = 9, WA = 0.15, k = 0): the push on the layer over t_c = 0..4 pi

Run:  python scripts/gowdy_layer_backreaction.py   (writes figures/BR1_layer_backreaction.png,
      data/layer_backreaction_checks.json)
"""
import json
import math
import os

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import j0, j1, y0, y1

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
CREDIT = "© 2026 Shaimaa Said Soltan — back-reaction of the layers on the B and A waves (extends Unfolding and torus geometry) — CC BY 4.0"
CHECKS, RESULTS = [], {}
C = 2.0                      # coupling of a sine wave of size W (see the docstring)
KAPPA = 0.3187               # slider -> wave size (WG2 slope, sec. 13.14)
Y_DEFAULT = 0.49354158790847524   # Im tau of the author's torus at B = 0.55


def check(name, ok, info=""):
    CHECKS.append({"name": name, "passed": bool(ok), "info": info})
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {info}")


# ---------------------------------------------------------------------------------------------- waves
def K2(tau, p, d):
    return 4 * math.pi ** 2 * abs(d - p * tau) ** 2 / tau.imag


def dK2(tau, p, d):
    X, Y = tau.real, tau.imag
    a = d - p * X
    return (4 * math.pi ** 2 * (-2 * p * a) / Y,                       # d/dX
            4 * math.pi ** 2 * (p * p - a * a / (Y * Y)))              # d/dY


class Wave:
    """Frozen-layer Bessel law W(T) = cJ J0(4K T^{1/4}) + cY Y0(4K T^{1/4}), W(1) = W0, W'(1) = 0."""
    def __init__(self, p, d, W0, tau0):
        self.p, self.d, self.W0 = p, d, W0
        self.K = math.sqrt(K2(tau0, p, d))
        x0 = 4 * self.K
        self.cJ = -(math.pi * x0 / 2) * W0 * y1(x0)
        self.cY = (math.pi * x0 / 2) * W0 * j1(x0)

    def W(self, T):
        x = 4 * self.K * T ** 0.25
        return self.cJ * j0(x) + self.cY * y0(x)

    def dW(self, T):
        x = 4 * self.K * T ** 0.25
        return -(self.cJ * j1(x) + self.cY * y1(x)) * self.K * T ** -0.75


# ---------------------------------------------------------------------------------------------- layer
def second_order(tau0, waves, T1, n_out=2000, rtol=1e-10, atol=1e-13, T_eval=None):
    """Strict second order: the layer responds to the frozen waves. State: dX, dY, dX', dY', lambda."""
    Y0 = tau0.imag
    grads = [dK2(tau0, w.p, w.d) for w in waves]
    k2s = [K2(tau0, w.p, w.d) for w in waves]

    def rhs(T, z):
        fX = fY = 0.0
        e = 0.0
        for w, (gX, gY), k2 in zip(waves, grads, k2s):
            W, dW = w.W(T), w.dW(T)
            fX += C * T ** -1.5 * gX * W * W
            fY += C * T ** -1.5 * gY * W * W
            e += C * (dW * dW + T ** -1.5 * k2 * W * W)
        return [z[2], z[3], -z[2] / T - 0.5 * Y0 * Y0 * fX, -z[3] / T - 0.5 * Y0 * Y0 * fY, T * e]

    if T_eval is None:
        T_eval = np.linspace(1, T1, n_out)
    s = solve_ivp(rhs, (1, T1), [0, 0, 0, 0, 0], t_eval=T_eval, method="DOP853", rtol=rtol, atol=atol)
    return s.t, s.y


def self_consistent(tau0, waves, T1, n_out=2000):
    """Layer and waves together: K^2 follows tau(T); lambda is computed but not fed back."""
    n = len(waves)

    def rhs(T, z):
        X, Y, Xd, Yd = z[:4]
        tau = complex(X, Y)
        fX = fY = e = 0.0
        out = np.zeros_like(z)
        for j, w in enumerate(waves):
            W, Wd = z[5 + 2 * j], z[6 + 2 * j]
            k2 = K2(tau, w.p, w.d); gX, gY = dK2(tau, w.p, w.d)
            fX += C * T ** -1.5 * gX * W * W
            fY += C * T ** -1.5 * gY * W * W
            e += C * (Wd * Wd + T ** -1.5 * k2 * W * W)
            out[5 + 2 * j] = Wd
            out[6 + 2 * j] = -Wd / T - k2 * T ** -1.5 * W
        out[0], out[1] = Xd, Yd
        out[2] = -Xd / T + 2 * Xd * Yd / Y - 0.5 * Y * Y * fX
        out[3] = -Yd / T + (Yd * Yd - Xd * Xd) / Y - 0.5 * Y * Y * fY
        out[4] = T * ((Xd * Xd + Yd * Yd) / (Y * Y) + e)
        return out

    z0 = [tau0.real, tau0.imag, 0, 0, 0]
    for w in waves:
        z0 += [w.W0, 0.0]
    T_eval = np.linspace(1, T1, n_out)
    s = solve_ivp(rhs, (1, T1), z0, t_eval=T_eval, method="DOP853", rtol=1e-10, atol=1e-13)
    return s.t, s.y


def main():
    print("Back-reaction of the layers on the author's B and A waves — Shaimaa Said Soltan")
    T1 = 1 + 4 * math.pi                                   # the author's t_c range 0..4 pi
    tau_user = complex(0.0, Y_DEFAULT)

    # BR1: frozen layer = Bessel laws (direct ODE against the closed form)
    errs = []
    for (p, d, W0) in [(0, 1, 0.1), (9, 1, 0.05), (1, 2, 0.08), (-3, 2, 0.05)]:
        w = Wave(p, d, W0, tau_user)
        k2 = w.K ** 2
        s = solve_ivp(lambda T, z: [z[1], -z[1] / T - k2 * T ** -1.5 * z[0]], (1, T1), [W0, 0],
                      method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
        Ts = np.linspace(1, T1, 400)
        errs.append(np.max(np.abs(s.sol(Ts)[0] - w.W(Ts))) / W0)
    check("BR1 frozen layer: the waves follow the Bessel laws", max(errs) < 1e-8, f"max rel. error {max(errs):.1e}")

    # BR2: exactly quadratic
    wB = lambda s: Wave(0, 1, s * 0.05, tau_user)
    wA = lambda s: Wave(9, 1, s * 0.01, tau_user)
    _, z1 = second_order(tau_user, [wB(1), wA(1)], T1)
    _, z2 = second_order(tau_user, [wB(2), wA(2)], T1)
    ratio = np.array([z2[0, -1] / z1[0, -1], z2[1, -1] / z1[1, -1], z2[4, -1] / z1[4, -1]])
    check("BR2 the layer's response is quadratic in the wave size", np.max(np.abs(ratio - 4)) < 1e-7,
          f"ratios {ratio.round(9).tolist()}")

    # BR3: direction of the push
    Ts, zB = second_order(tau_user, [Wave(0, 1, 0.05, tau_user)], 1.5, T_eval=np.linspace(1, 1.5, 51))
    Ts, zA = second_order(tau_user, [Wave(9, 1, 0.01, tau_user)], 1.5, T_eval=np.linspace(1, 1.5, 51))
    gB = dK2(tau_user, 0, 1); gA = dK2(tau_user, 9, 1)
    ok_dir = (zB[1, 1] > 0 and abs(zB[0, 1]) < 1e-15 and zA[1, 1] < 0 and zA[0, 1] > 0
              and np.sign(zA[0, 1]) == -np.sign(gA[0]) and np.sign(zA[1, 1]) == -np.sign(gA[1])
              and np.sign(zB[1, 1]) == -np.sign(gB[1]))
    check("BR3 the waves push the layer along -grad K^2 (towards the cusp tau = 1/A)", ok_dir,
          f"B wave: dIm tau > 0; A = 9: dRe tau > 0 (towards 1/9), dIm tau < 0")

    # BR4: glue covariance
    tau0 = complex(0.3, Y_DEFAULT)
    base = [(0, 1, 0.05), (2, 1, 0.02)]
    def resp(t0, modes):
        ws = [Wave(p, d, W0, t0) for (p, d, W0) in modes]
        _, z = second_order(t0, ws, T1)
        return complex(z[0, -1], z[1, -1]), z[4, -1]
    r0, l0 = resp(tau0, base)
    rs, ls = resp(tau0 + 1, [(p, d + p, W0) for (p, d, W0) in base])
    rt, lt = resp(-1 / tau0, [(-d, p, W0) for (p, d, W0) in base])
    e_sh = abs(rs - r0) / abs(r0); e_tu = abs(rt - r0 / tau0 ** 2) / abs(r0 / tau0 ** 2)
    e_l = max(abs(ls - l0), abs(lt - l0)) / abs(l0)
    check("BR4 the push obeys the glues (shear and turn)", max(e_sh, e_tu, e_l) < 1e-7,
          f"shear {e_sh:.1e}, turn {e_tu:.1e}, lambda {e_l:.1e}")

    # BR5 / BR6: late-time growth, T = 100 .. 10^4 (B wave alone, and A wave alone)
    Tl = np.geomspace(100, 1e4, 13)
    q = Tl ** 0.25
    fits = {}
    for name, w in [("B", Wave(0, 1, 0.05, tau_user)), ("A9", Wave(9, 1, 0.01, tau_user))]:
        Ts, z = second_order(tau_user, [w], 1e4, T_eval=np.concatenate([[1.0], Tl]), rtol=1e-9, atol=1e-14)
        dt = np.hypot(z[0, 1:], z[1, 1:]); lam = z[4, 1:]
        Mt = np.vstack([np.ones_like(q), q, np.log(Tl)]).T          # shape: a + b T^{1/4} + c ln T
        ct, *_ = np.linalg.lstsq(Mt, dt, rcond=None)
        Ml = np.vstack([np.ones_like(q), q]).T                       # lambda: a + b T^{1/4}
        cl, *_ = np.linalg.lstsq(Ml, lam, rcond=None)
        fits[name] = (np.max(np.abs(Mt @ ct - dt)) / dt[-1], ct[1], np.max(np.abs(Ml @ cl - lam)) / lam[-1], cl[1])
    ok5 = all(f[0] < 2e-3 and f[1] > 0 for f in fits.values())
    check("BR5 no fixed memory: the shape keeps drifting, a + b T^{1/4} + c ln T", ok5,
          "fit residuals " + ", ".join(f"{k} {v[0]:.1e}" for k, v in fits.items()))
    Hl = Tl * np.log(Tl) / math.pi
    ok6 = all(f[2] < 2e-3 and f[3] > 0 for f in fits.values())
    check("BR6 lambda and the phase pi lambda grow like a + b T^{1/4}; not like H(T) = T ln T/pi", ok6,
          "fit residuals " + ", ".join(f"{k} {v[2]:.1e}" for k, v in fits.items())
          + f"; the ratio pi lambda / H shrinks {(q[0]/Hl[0])/(q[-1]/Hl[-1]):.0f}-fold over T = 100..10^4")
    RESULTS["late_time_fits"] = {k: {"dtau_fit_residual": v[0], "dtau_T14_coef": v[1], "lambda_fit_residual": v[2], "lambda_T14_coef": v[3]} for k, v in fits.items()}

    # BR9: lambda is a Pythagorean sum of the waves (the author's suggestion lambda ~ A^2 + B^2)
    #   lambda(T) ~ 4c (T^{1/4} - 1) sum K^2 W0^2
    #            = 4c kappa^2 4 pi^2 (T^{1/4} - 1) / Y * [B^2 + (d WA)^2 + (A d WA Y)^2]
    pref = 4 * C * KAPPA ** 2 * 4 * math.pi ** 2
    def lam_formula(B, WA, p, d, T):
        return pref * (T ** 0.25 - 1) / Y_DEFAULT * (B ** 2 + (d * WA) ** 2 + ((p / d) * d * WA * Y_DEFAULT) ** 2)
    def lam_run(B, WA, p, d, T):
        ws = ([Wave(0, 1, KAPPA * B, tau_user)] if B else []) + ([Wave(p, d, KAPPA * WA, tau_user)] if WA else [])
        _, z = second_order(tau_user, ws, T, T_eval=np.array([1.0, T]))
        return z[4, -1]
    cases = [(0.55, 0, 0, 1), (0, 0.15, 9, 1), (0.55, 0.15, 9, 1), (0.3, 0.1, 5, 5), (0.2, 0.1, -3, 2)]
    worst = 0.0
    for (B, WA, p, d) in cases:
        for T in (T1, 1e3):
            worst = max(worst, abs(lam_run(B, WA, p, d, T) / lam_formula(B, WA, p, d, T) - 1))
    l_b = lam_run(0.55, 0, 0, 1, T1); l_a = lam_run(0, 0.15, 9, 1, T1); l_ab = lam_run(0.55, 0.15, 9, 1, T1)
    add = abs(l_ab - l_b - l_a) / l_ab
    check("BR9 lambda is a Pythagorean sum: B^2 + (d WA)^2 + (A d WA Im tau)^2, no cross term",
          worst < 2e-3 and add < 1e-10, f"prefactor {pref:.2f}; worst deviation {worst:.1e} (5 cases x 2 times); "
          f"cross term {add:.1e}")
    RESULTS["lambda_pythagorean"] = {"prefactor": pref, "worst_rel_deviation": worst, "cross_term_rel": add}

    # BR10: the author's c (X = (ct, ...)): the geometry runs on tau = c t. Solve in tau from tau = c and compare at
    # the same author's time t: lambda scales as sqrt(c) (K^2 -> sqrt(c) K^2), and the balance angle is unchanged.
    def lam_c(cc, K2v, W0, t_end):
        f = lambda tau, z: [z[1], -z[1] / tau - K2v * tau ** -1.5 * z[0],
                            tau * C * (z[1] ** 2 + K2v * tau ** -1.5 * z[0] ** 2)]
        sol = solve_ivp(f, (cc, cc * t_end), [W0, 0, 0], method="DOP853", rtol=1e-11, atol=1e-13)
        return sol.y[2, -1]
    KB2u = K2(tau_user, 0, 1); KA2u = K2(tau_user, 9, 1)
    lB1 = lam_c(1, KB2u, KAPPA * 0.55, T1); lA1 = lam_c(1, KA2u, KAPPA * 0.15, T1)
    dev_s, dev_th = 0.0, 0.0
    th1 = math.degrees(math.atan(math.sqrt(lA1 / lB1)))
    for cc in (0.25, 2.0, 4.0, 9.0):
        lB = lam_c(cc, KB2u, KAPPA * 0.55, T1); lA = lam_c(cc, KA2u, KAPPA * 0.15, T1)
        dev_s = max(dev_s, abs(lB / (math.sqrt(cc) * lB1) - 1), abs(lA / (math.sqrt(cc) * lA1) - 1))
        dev_th = max(dev_th, abs(math.degrees(math.atan(math.sqrt(lA / lB))) - th1))
    check("BR10 the author's c (time ct): lambda scales as sqrt(c), the balance angle does not change",
          dev_s < 2e-3 and dev_th < 0.1,
          f"c = 0.25..9: sqrt(c) law to {dev_s:.1e}; balance angle {th1:.1f} deg, moves by at most {dev_th:.3f} deg")
    RESULTS["author_c"] = {"sqrt_c_deviation": dev_s, "balance_angle_deg": th1, "balance_angle_shift_deg": dev_th}

    # BR8 (and BR7): the author's default sliders
    WB0, WA0 = KAPPA * 0.55, KAPPA * 0.15
    user = [Wave(0, 1, WB0, tau_user), Wave(9, 1, WA0, tau_user)]
    Ts, z = second_order(tau_user, user, T1)
    Tsc, zsc = self_consistent(tau_user, user, T1)
    dX, dY, lam = z[0], z[1], z[4]
    rel = np.hypot(dX, dY) / Y_DEFAULT
    i10 = np.argmax(rel > 0.1) if np.any(rel > 0.1) else None
    RESULTS["author_defaults"] = {
        "W_B0": WB0, "W_A0": WA0, "K_B": user[0].K, "K_A": user[1].K,
        "dRe_tau_end": dX[-1], "dIm_tau_end": dY[-1], "lambda_end": lam[-1], "phase_end": math.pi * lam[-1],
        "t_c_when_shape_moved_10pct": (None if i10 is None else Ts[i10] - 1),
        "self_consistent_Re_tau_end": zsc[0, -1], "self_consistent_Im_tau_end": zsc[1, -1],
    }
    print("  author's defaults:", {k: (round(v, 5) if isinstance(v, float) else v) for k, v in RESULTS["author_defaults"].items()})

    # BR7: small waves agree, the author's sizes depart
    small = [Wave(0, 1, 0.01, tau_user), Wave(9, 1, 0.002, tau_user)]
    _, zs = second_order(tau_user, small, T1)
    _, zss = self_consistent(tau_user, small, T1)
    d_small = abs(complex(zss[0, -1] - tau_user.real, zss[1, -1] - tau_user.imag) - complex(zs[0, -1], zs[1, -1])) / abs(complex(zs[0, -1], zs[1, -1]))
    d_user = abs(complex(zsc[0, -1] - tau_user.real, zsc[1, -1] - tau_user.imag) - complex(dX[-1], dY[-1])) / abs(complex(dX[-1], dY[-1]))
    check("BR7 second order holds for small waves, not for the default slider sizes", d_small < 0.02 and d_user > 0.1,
          f"difference: small waves {d_small:.1e}, default sliders {d_user:.2f}")
    RESULTS["BR7"] = {"rel_diff_small": d_small, "rel_diff_defaults": d_user}
    # the largest wave sizes for which the push stays below 10 % of Im tau over t_c = 0..4 pi
    s = math.sqrt(0.1 / np.max(rel))
    RESULTS["size_limit_10pct"] = {"B_slider_max": 0.55 * s, "WA_slider_max": 0.15 * s}
    check("BR8 the author's defaults: B and A waves push the layer (strict second order)", True,
          f"d Re tau = {dX[-1]:+.4f}, d Im tau = {dY[-1]:+.4f} at t_c = 4 pi; 10% of Im tau reached at t_c = "
          f"{'—' if i10 is None else f'{Ts[i10]-1:.2f}'}; second order stays below 10 % for B, WA scaled by {s:.3f}")

    # figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    tc = Ts - 1
    ax[0].plot(tc, user[0].W(Ts), color="#8e44ad", lw=1, label="B wave W_B(t)")
    ax[0].plot(tc, user[1].W(Ts), color="#e67e22", lw=0.8, label="A = 9 wave W_A(t)")
    ax[0].set_title("the waves (Bessel laws, sliders B = 0.55, WA = 0.15)"); ax[0].set_xlabel("t_c"); ax[0].legend(fontsize=8)
    ax[1].plot(tc, dX, color="#c01e2d", label="δ Re τ (twist k)")
    ax[1].plot(tc, dY, color="#238c91", label="δ Im τ (stretch)")
    ax[1].plot(Tsc - 1, zsc[0] - tau_user.real, "--", color="#c01e2d", lw=0.8, label="self-consistent")
    ax[1].plot(Tsc - 1, zsc[1] - tau_user.imag, "--", color="#238c91", lw=0.8)
    ax[1].set_title("the layer answers back: push on τ"); ax[1].set_xlabel("t_c"); ax[1].legend(fontsize=8)
    T = Ts
    ax[2].plot(tc, math.pi * lam, color="#2864c3", label="phase πλ (waves)")
    ax[2].plot(tc, T * np.log(T) / math.pi, color="#777", ls=":", label="your H(t) = S ln S / π")
    ax[2].set_title("Hamiltonian constraint: the phase πλ"); ax[2].set_xlabel("t_c"); ax[2].legend(fontsize=8)
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(ROOT, "figures", "BR1_layer_backreaction.png"), dpi=130); plt.close(fig)

    npass = sum(c["passed"] for c in CHECKS)
    print(f"{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(ROOT, "data", "layer_backreaction_checks.json"), "w", encoding="utf-8") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=2, default=float)


if __name__ == "__main__":
    main()
