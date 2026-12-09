"""
The gravity time law for the author's B: how the up-down wave along each torus evolves.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry, worked case "fixed A and time-dependent B(t)":
      clock S(t), H(t) = S ln S / pi, tube rho(u, t) = e^{pi + B(t) sin u}, centre R(t) = e^pi (e^{|B(t)|} + g).

In the author's worked case B(t) is chosen by hand. In gravity it is not free: B is the size of the up-down (1, 0)
wave along the torus (sec. 13.14), and in the frozen-layer model (sec. 13.14, WG12) that wave obeys
    B'' + B'/T + K^2 T^{-3/2} B = 0,   K = 2 pi sqrt(Im tau),  T = S = 1 + t_c (layer area = the author's clock S),
whose solution is B(T) = c_J J0(4 K T^{1/4}) + c_Y Y0(4 K T^{1/4}). Starting from the author's slider value at T = 1
with zero speed: c_J = -(pi x0 / 2) B0 Y1(x0), c_Y = (pi x0 / 2) B0 J1(x0), x0 = 4K. The tilt oscillates and slowly
dies away (envelope ~ T^{-1/8}).

  BL1  the Bessel solution solves the equation (against a direct numerical solution, 4 shapes from the author's sliders)
  BL2  the closed-form Bessel functions used in the GeoGebra file are accurate for x >= 8
  BL3  the author's GeoGebra file (gravityB ticked) reproduces the law (values read from GeoGebra)
  BL4  the envelope decays like T^{-1/8}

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
CREDIT = "© 2026 Shaimaa Said Soltan — the gravity time law for B (extends Unfolding and torus geometry) — CC BY 4.0"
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


def law(T, B0, Y, exact=True):
    K = 2 * np.pi * np.sqrt(Y); x0 = 4 * K
    J0, Y0, J1, Y1 = (j0, y0, j1, y1) if exact else (BJ0, BY0, BJ1, BY1)
    cJ = -np.pi * x0 / 2 * B0 * Y1(x0); cY = np.pi * x0 / 2 * B0 * J1(x0)
    x = 4 * K * np.asarray(T) ** 0.25
    return cJ * J0(x) + cY * Y0(x)


def ode(T, B0, Y):
    K = 2 * np.pi * np.sqrt(Y)
    s = solve_ivp(lambda t, y: [y[1], -y[1] / t - K * K * t ** -1.5 * y[0]], (T[0], T[-1]), [B0, 0.0], t_eval=T,
                  rtol=1e-12, atol=1e-14)
    return s.y[0]


SHAPES = {"cone end (m = 1)": 0.3474, "your default torus (B = 0.55)": 0.49354158790847524,
          "squat to tall (slider)": 0.9166, "tall (slider)": 1.3246}
# read from the author's GeoGebra file in GeoGebra 3D (gravityB ticked, B = 0.55, m = eta = k = 0), 2026-12-09
GGB = {0: 0.5500000002853588, 1: -0.49714086343143576, 2: 0.3577350854652767, 4: -0.3428274702194234,
       8: 0.3950661636725852, 12: -0.39560099107271995}


def main():
    B0 = 0.55
    T = np.linspace(1, 1 + 4 * np.pi, 600)
    worst = 0.0
    for name, Y in SHAPES.items():
        worst = max(worst, np.max(np.abs(law(T, B0, Y) - ode(T, B0, Y))))
    check("BL1 B(T) = cJ J0(4K T^(1/4)) + cY Y0(4K T^(1/4)) solves B'' + B'/T + K^2 T^(-3/2) B = 0 with B(1) = 0.55, "
          "B'(1) = 0, for your four slider shapes (Im tau 0.35-1.32): largest difference from a direct numerical "
          "solution %.1e" % worst, worst < 1e-6, worst)
    xs = np.linspace(8, 300, 20000)
    err = max(np.max(np.abs(f(xs) - g(xs))) for f, g in ((BJ0, j0), (BY0, y0), (BJ1, j1), (BY1, y1)))
    check("BL2 the closed-form Bessel functions written into your GeoGebra file are accurate to %.1e for x >= 8 (your "
          "shapes give x = 4K >= 14.8)" % err, err < 5e-6, err)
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
    RESULTS.update({"B0": B0, "shapes": SHAPES, "geogebra_values": GGB, "envelope_slope": slope})

    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    a = ax[0]
    for (name, Yv), c in zip(SHAPES.items(), ("#c0392b", "#8e44ad", "#1f6fb2", "#2a9d4b")):
        a.plot(T - 1, law(T, B0, Yv), color=c, lw=1.2, label="%s, Im tau = %.3f" % (name, Yv))
    a.plot(tc, g, "ko", ms=5, label="read from your GeoGebra file")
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
    fig.suptitle("The gravity time law for your B (worked case: fixed A, time-dependent B(t))", fontsize=12)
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
