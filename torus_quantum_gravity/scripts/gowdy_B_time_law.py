"""
The gravity time laws for the author's B and A: how the waves along each torus evolve.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry, worked case "fixed A and time-dependent B(t)":
      clock S(t), H(t) = S ln S / pi, tube rho(u, t) = e^{pi + B(t) sin u}, centre R(t) = e^pi (e^{|B(t)|} + g).

In the author's worked case B(t) is chosen by hand. In gravity it is not free: B is the size of the up-down (1, 0)
wave along the torus (sec. 13.14), and in the frozen-layer model (sec. 13.14, WG12) that wave obeys
    B'' + B'/T + K^2 T^{-3/2} B = 0,   K = 2 pi / sqrt(Im tau),  T = S = 1 + t_c (layer area = the author's clock S),
whose solution is B(T) = c_J J0(4 K T^{1/4}) + c_Y Y0(4 K T^{1/4}). Starting from the author's slider value at T = 1
with zero speed: c_J = -(pi x0 / 2) B0 Y1(x0), c_Y = (pi x0 / 2) B0 J1(x0), x0 = 4K. The tilt oscillates and slowly
dies away (envelope ~ T^{-1/8}).

The author's A = p/d picks the wave along the torus sin(d u - p v), whose crests run along her path u = A v. Its
size W obeys the same law with K_A^2 = 4 pi^2 (d^2 / Im tau + p^2 Im tau) (Im tau = meridian / parallel); B is the
case A = 0 (d = 1, p = 0). Correction (2026-12-09): the first version used K = 2 pi sqrt(Im tau) for B, swapping
the meridian and parallel directions; fixed here and in the GeoGebra file.

  BL1  the Bessel solution solves the equation (against a direct numerical solution, 4 shapes from the author's sliders)
  BL2  the closed-form Bessel functions used in the GeoGebra file are accurate for x >= 8
  BL3  the author's GeoGebra file (gravityB ticked) reproduces the law (values read from GeoGebra)
  BL4  the envelope decays like T^{-1/8}
  AL1  the wave number K_A^2 = 4 pi^2 (d^2/Im tau + p^2 Im tau) of the ripple sin(d u - p v), against a direct
       computation on the author's torus
  AL2  the author's GeoGebra file reproduces the A law (A = 9 and A = 1/2, values read from GeoGebra)

Run:  python scripts/gowdy_B_time_law.py   (writes figures/BL1_B_time_law.png, data/B_time_law_checks.json)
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
CREDIT = "© 2026 Shaimaa Said Soltan — the gravity time laws for B and A (extends Unfolding and torus geometry) — CC BY 4.0"
CHECKS, RESULTS = [], {}


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


# closed forms used in the GeoGebra file (Hankel asymptotic series, two terms)
def _A(x): return np.sqrt(2 / (np.pi * x))
def _P0(x): return 1 - 9 / (128 * x * x) + 3675 / (32768 * x ** 4)
def _Q0(x): return -1 / (8 * x) + 75 / (1024 * x ** 3)
def _P1(x): return 1 + 15 / (128 * x * x) - 4725 / (32768 * x ** 4)
def _Q1(x): return 3 / (8 * x) - 105 / (1024 * x ** 3)
def BJ0(x): return _A(x) * (_P0(x) * np.cos(x - np.pi / 4) - _Q0(x) * np.sin(x - np.pi / 4))
def BY0(x): return _A(x) * (_P0(x) * np.sin(x - np.pi / 4) + _Q0(x) * np.cos(x - np.pi / 4))
def BJ1(x): return _A(x) * (_P1(x) * np.cos(x - 3 * np.pi / 4) - _Q1(x) * np.sin(x - 3 * np.pi / 4))
def BY1(x): return _A(x) * (_P1(x) * np.sin(x - 3 * np.pi / 4) + _Q1(x) * np.cos(x - 3 * np.pi / 4))


def law(T, B0, Y, exact=True, Kv=None):
    K = 2 * np.pi / np.sqrt(Y) if Kv is None else Kv
    x0 = 4 * K
    J0, Y0, J1, Y1 = (j0, y0, j1, y1) if exact else (BJ0, BY0, BJ1, BY1)
    cJ = -np.pi * x0 / 2 * B0 * Y1(x0); cY = np.pi * x0 / 2 * B0 * J1(x0)
    x = 4 * K * np.asarray(T) ** 0.25
    return cJ * J0(x) + cY * Y0(x)


def ode(T, B0, Y, Kv=None):
    K = 2 * np.pi / np.sqrt(Y) if Kv is None else Kv
    s = solve_ivp(lambda t, y: [y[1], -y[1] / t - K * K * t ** -1.5 * y[0]], (T[0], T[-1]), [B0, 0.0], t_eval=T,
                  rtol=1e-12, atol=1e-14)
    return s.y[0]


SHAPES = {"cone end (m = 1)": 0.3474, "your default torus (B = 0.55)": 0.49354158790847524,
          "squat to tall (slider)": 0.9166, "tall (slider)": 1.3246}
# read from the author's GeoGebra file in GeoGebra 3D (gravityB ticked, B = 0.55, m = eta = k = 0), 2026-12-09
GGB = {0: 0.5500000000041346, 1: 0.4491979280526357, 2: 0.14114614198355585, 4: 0.18729912552436212,
       8: 0.21021758250106073, 12: 0.29819913436612444}
# A = 9 (p = 9, d = 1), starting size WA = 0.15, same times
GGB_A9 = {0: 0.15000000000000013, 1: 0.11353109264114598, 2: 0.04551629088664813, 4: 0.06632812406368783,
          8: 0.11280605397833725, 12: -0.034107103364047674}
GGB_AHALF = {3: 0.07877366262642808}       # A = 1/2 (p = 1, d = 2), WA = 0.15


def main():
    B0 = 0.55
    T = np.linspace(1, 1 + 4 * np.pi, 600)
    worst = 0.0
    for name, Y in SHAPES.items():
        worst = max(worst, np.max(np.abs(law(T, B0, Y) - ode(T, B0, Y))))
    check("BL1 B(T) = cJ J0(4K T^(1/4)) + cY Y0(4K T^(1/4)) solves B'' + B'/T + K^2 T^(-3/2) B = 0 with B(1) = 0.55, "
          "B'(1) = 0, K = 2 pi/sqrt(Im tau), for your four slider shapes (Im tau 0.35-1.32): largest difference from a direct numerical "
          "solution %.1e" % worst, worst < 1e-6, worst)
    xs = np.linspace(8, 300, 20000)
    err = max(np.max(np.abs(f(xs) - g(xs))) for f, g in ((BJ0, j0), (BY0, y0), (BJ1, j1), (BY1, y1)))
    check("BL2 the closed-form Bessel functions written into your GeoGebra file are accurate to %.1e for x >= 8 (your "
          "shapes give x = 4K >= 21.8)" % err, err < 5e-6, err)
    Y = SHAPES["your default torus (B = 0.55)"]
    tc = np.array(sorted(GGB)); g = np.array([GGB[t] for t in tc])
    ref = ode(1 + tc, B0, Y) if tc[0] == 0 else None
    d = np.max(np.abs(ref - g))
    check("BL3 your GeoGebra file, with gravityB ticked, reproduces the law: B at t_c = %s is %s, matching the direct "
          "solution to %.0e" % (", ".join(map(str, tc)), ", ".join("%.4f" % v for v in g), d), d < 1e-6, d)
    Tl = np.linspace(1, 1e4, 200000)
    b = law(Tl, B0, Y)
    env = []
    edges = np.geomspace(10, 1e4, 7)
    for lo, hi in zip(edges[:-1], edges[1:]):
        sel = (Tl >= lo) & (Tl < hi)
        env.append((math.sqrt(lo * hi), np.max(np.abs(b[sel]))))
    e = np.array(env)
    slope = np.polyfit(np.log(e[:, 0]), np.log(e[:, 1]), 1)[0]
    check("BL4 the tilt oscillates and slowly dies away: the envelope falls like T^%.3f (expected T^(-1/8) = "
          "T^-0.125) as the universe grows" % slope, abs(slope + 0.125) < 0.01, slope)
    # the A law
    import math as _m
    Bv, r0, gg = 0.55, _m.exp(_m.pi), 0.8667469821326048
    Rs = r0 * (_m.exp(Bv) + gg); n = 4096; U = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rt = r0 * np.exp(Bv * np.sin(U)); rho = Rs + rt * np.cos(U); z = rt * np.sin(U)
    dd = lambda f: np.fft.irfft(1j * np.fft.rfftfreq(n, 1 / n) * np.fft.rfft(f), n=n)
    Phi = np.sum(np.hypot(dd(rho), dd(z)) / rho) * (U[1] - U[0]); Yv = Phi / (2 * np.pi)
    sc = 1 / _m.sqrt(Phi * 2 * np.pi)
    werr = 0.0
    for (d_, p_) in ((1, 0), (0, 1), (1, 9), (2, 1), (2, 3), (5, 7)):
        direct = (2 * np.pi * d_ / (Phi * sc)) ** 2 + (p_ / sc) ** 2
        werr = max(werr, abs(direct - 4 * np.pi ** 2 * (d_ * d_ / Yv + p_ * p_ * Yv)) / direct)
    check("AL1 your A = p/d picks the wave sin(d u - p v), crests along your path u = A v. On your torus (layer of area "
          "1 in its own flat coordinates) its wave number is K_A^2 = 4 pi^2 (d^2/Im tau + p^2 Im tau) (direct vs formula "
          "%.0e for six waves); B is A = 0 (d = 1, p = 0): K_B = 2 pi/sqrt(Im tau) = %.4f" % (werr, 2 * np.pi / np.sqrt(Yv)),
          werr < 1e-10, werr)
    KA9 = 2 * np.pi * np.sqrt(1 / Y + 81 * Y); KAh = 2 * np.pi * np.sqrt(4 / Y + Y)
    tA = np.array(sorted(GGB_A9)); gA = np.array([GGB_A9[t_] for t_ in tA])
    dA9 = np.max(np.abs(ode(1 + tA, 0.15, Y, Kv=KA9) - gA))
    dAh = abs(ode(np.array([1.0, 4.0]), 0.15, Y, Kv=KAh)[-1] - GGB_AHALF[3])
    check("AL2 your GeoGebra file (gravityB ticked) reproduces the A law: A = 9 (K_A = %.3f) to %.0e at t_c = %s, and "
          "A = 1/2 (K_A = %.3f) to %.0e at t_c = 3. Shorter waves oscillate faster, with the same slow T^(-1/8) decay"
          % (KA9, dA9, ", ".join(map(str, tA)), KAh, dAh), dA9 < 1e-6 and dAh < 1e-6, (dA9, dAh))
    RESULTS.update({"B0": B0, "shapes": SHAPES, "geogebra_values": GGB, "geogebra_A9": GGB_A9,
                    "geogebra_A_half": GGB_AHALF, "envelope_slope": slope, "K_B": 2 * np.pi / np.sqrt(Y),
                    "K_A9": KA9, "K_A_half": KAh})

    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    a = ax[0]
    for (name, Yv), c in zip(SHAPES.items(), ("#c0392b", "#8e44ad", "#1f6fb2", "#2a9d4b")):
        a.plot(T - 1, law(T, B0, Yv), color=c, lw=1.2, label="%s, Im tau = %.3f" % (name, Yv))
    a.plot(tc, g, "ko", ms=5, label="read from your GeoGebra file (B)")
    KA9 = 2 * np.pi * np.sqrt(1 / Y + 81 * Y)
    a.plot(T - 1, law(T, 0.15, Y, Kv=KA9), color="#e67e22", lw=0.8, label="wave of your A = 9 (start 0.15)")
    a.plot(sorted(GGB_A9), [GGB_A9[t_] for t_ in sorted(GGB_A9)], "s", color="#e67e22", ms=4)
    a.axhline(0, color="k", lw=0.5)
    a.set_xlabel("t_c (your time slider; clock T = S = 1 + t_c)"); a.set_ylabel("B(t)")
    a.set_title("your B is not free: gravity makes the tube's tilt oscillate", fontsize=11)
    a.legend(fontsize=8)
    a = ax[1]
    a.loglog(Tl[::50], np.abs(b[::50]), color="#8e44ad", lw=0.4)
    a.loglog(e[:, 0], e[:, 1], "o", color="#c0392b", label="envelope")
    a.loglog(e[:, 0], e[0, 1] * (e[:, 0] / e[0, 0]) ** -0.125, "--", color="#555555", label="T^(-1/8)")
    a.set_xlabel("T"); a.set_ylabel("|B|")
    a.set_title("and it dies away slowly, like T^(-1/8)", fontsize=11)
    a.legend(fontsize=8)
    fig.suptitle("The gravity time laws for your B and A (worked case: fixed A, time-dependent B(t))", fontsize=12)
    fig.tight_layout(rect=(0, 0.04, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(ROOT, "figures", "BL1_B_time_law.png"), dpi=130); plt.close(fig)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(ROOT, "data", "B_time_law_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=1, default=str)


if __name__ == "__main__":
    main()
