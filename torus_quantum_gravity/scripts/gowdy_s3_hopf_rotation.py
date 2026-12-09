"""
The author's rotation factor W(S) = (1+i)^S / e^(S/pi) acting on the nested-tori S^3 universe.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry, and the author's GeoGebra file
      geogebra-export_rotation_axes.ggb (b(x) = i x (1+i)^S / e^(S/pi), a(x) = i/x (1+i)^S / e^(S/pi)).

S^3 sits in C^2 as (z1, z2) = (cos(alpha) e^{i sigma}, sin(alpha) e^{i delta}); each nested torus is
|z1| = cos(alpha). Multiplying BOTH coordinates by W(S) = e^{i pi S/4} e^{S (ln sqrt2 - 1/pi)}:
  * the phase e^{i pi S/4} is the Hopf rotation sigma -> sigma + pi S/4, delta -> delta + pi S/4:
    a symmetry of every layer, moving each point along its (1,1) Hopf circle;
  * the modulus e^{S (ln sqrt2 - 1/pi)} (only +2.8 % per unit S) rescales the radius of S^3.

Run:  python scripts/gowdy_s3_hopf_rotation.py   (writes figures/Z4*, Z5*, data/s3_hopf_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_quadrant_colouring import wp_prime, quadrant, area_fractions, COLORS  # noqa: E402
from gowdy_s3_stack import P_num, LAYERS  # noqa: E402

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
    "uses": "the author's rotation factor W(S) = (1+i)^S / e^(S/pi) from geogebra-export_rotation_axes.ggb",
}
CREDIT = ("© 2026 Shaimaa Said Soltan — rotation factor (1+i)^S / e^(S/π) on the nested-tori S³ "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
GROWTH = math.log(math.sqrt(2)) - 1 / math.pi          # ln|W| per unit S


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def W(S):
    return (1 + 1j) ** S / math.exp(S / math.pi)


def c2_point(alpha, sig, dl):
    return np.cos(alpha) * np.exp(1j * sig), np.sin(alpha) * np.exp(1j * dl)


def stereo(z1, z2, rho=1.0):
    """Stereographic projection of the 3-sphere of radius rho (points rho*(z1, z2)) from (0,0,0,rho)."""
    x1, x2, x3, x4 = z1.real, z1.imag, z2.real, z2.imag
    d = 1 - x4
    return rho * x1 / d, rho * x2 / d, rho * x3 / d


def part_1():
    print("\n=== the author's rotation factor on S^3 ===")
    S = sp.symbols("S", real=True)
    Wexpr = (1 + sp.I) ** S / sp.exp(S / sp.pi)
    target = sp.exp(sp.I * sp.pi * S / 4) * sp.exp(S * (sp.log(2) / 2 - 1 / sp.pi))
    diff_ = max(abs(complex(Wexpr.subs(S, v).evalf(30)) - complex(target.subs(S, v).evalf(30)))
                for v in (-3.3, 0.7, 2, 4.17, 8))
    check("R1 W(S) = (1+i)^S / e^(S/pi) = e^{i pi S/4} e^{S (ln sqrt2 - 1/pi)}: a 45 deg turn per unit S with "
          "growth ln sqrt2 - 1/pi = 0.0283 per unit S", diff_, 0, 1e-14)
    RESULTS["growth_per_unit_S"] = GROWTH
    check("R2 after S = 8 the turn is complete (2 pi) and the picture is only rescaled by "
          "16/e^(8/pi) = e^{8 (ln sqrt2 - 1/pi)} = 1.254", abs(W(8) - 16 / math.exp(8 / math.pi)) + abs(
              16 / math.exp(8 / math.pi) - math.exp(8 * GROWTH)), 0, 1e-12)
    # the phase part preserves every nested torus: |z1|, |z2| unchanged -> tau, P, the metric unchanged
    rng = np.random.default_rng(1)
    al, sg, dl = rng.uniform(0.1, 1.4, 50), rng.uniform(0, 6.3, 50), rng.uniform(0, 6.3, 50)
    z1, z2 = c2_point(al, sg, dl)
    ph = W(2.7) / abs(W(2.7))
    w1, w2 = ph * z1, ph * z2
    check("R3 the phase of W maps every nested torus |z1| = cos(alpha) to itself (a Killing symmetry: the layer "
          "modulus tau and the Einstein solution are unchanged)",
          float(np.max(np.abs(np.abs(w1) - np.abs(z1))) + np.max(np.abs(np.abs(w2) - np.abs(z2)))), 0, 1e-15)
    check("R4 ...and acts on the torus coordinates as the diagonal shift sigma -> sigma + pi S/4, "
          "delta -> delta + pi S/4 (the Hopf direction, the 'rotation axis')",
          float(np.max(np.abs(np.angle(w1 / z1) - math.pi * 2.7 / 4)) + np.max(np.abs(np.angle(w2 / z2) - math.pi * 2.7 / 4))),
          0, 1e-12)
    # Hopf circles on the middle (Clifford) torus project to round circles (Villarceau circles)
    worst = 0
    for s0 in (0.0, 1.1, 2.5):
        s = np.linspace(0, 2 * np.pi, 400)
        z1, z2 = c2_point(math.pi / 4, s0 + s, s)
        P3 = np.array(stereo(z1, z2))
        sv = np.linalg.svd(P3 - P3.mean(axis=1, keepdims=True), compute_uv=False)
        A, B, C = P3[:, 0], P3[:, 133], P3[:, 266]          # circumcentre of three points
        ab, ac = B - A, C - A
        nrm = np.cross(ab, ac)
        cen = A + (np.dot(ac, ac) * np.cross(nrm, ab) + np.dot(ab, ab) * np.cross(ac, nrm)) / (2 * np.dot(nrm, nrm))
        r = np.linalg.norm(P3 - cen[:, None], axis=0)
        worst = max(worst, sv[2] / sv[0], (r.max() - r.min()) / r.mean())
    check("R5 the rotation axes (Hopf circles) on the square torus tau = i appear in the nested-tori picture as "
          "exact round circles (Villarceau circles of the author's torus R/r = sqrt 2)", worst, 0, 1e-10)
    # colour fractions are unchanged by the rotation
    tau = 1j * 1.7
    n = 300
    x, y = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    f0 = np.array([np.mean(quadrant(wp_prime(x + y * tau, tau)) == k) for k in range(4)])
    sh = 2.7 / 8
    xs, ys = (x - sh) - np.floor(x - sh + 0.5), (y - sh) - np.floor(y - sh + 0.5)
    f1 = np.array([np.mean(quadrant(wp_prime(xs + ys * tau, tau)) == k) for k in range(4)])
    check("R6 the author's colours move rigidly along the Hopf circles: colour fractions unchanged",
          float(np.max(np.abs(f0 - f1))), 0, 2e-3)


def surface(alpha, tau, Sval, rho, nu=48, nv=96, cut=True):
    sg = (np.arange(nv) + 0.5) * 2 * np.pi / nv
    if cut:
        sg = sg[sg < 1.5 * np.pi]
    dl = (np.arange(nu + 1)) * 2 * np.pi / nu
    SG, DL = np.meshgrid(sg, dl)
    X, Y, Z = stereo(*c2_point(alpha, SG, DL), rho=rho)
    # colour carried by the points: new colour at (a, b) = old colour at (a - S/8, b - S/8)
    a = (SG[:-1, :] + np.pi / nv) / (2 * np.pi) - Sval / 8
    b = (DL[:-1, :] + np.pi / nu) / (2 * np.pi) - Sval / 8
    z = (a - np.floor(a + 0.5)) + tau * (b - np.floor(b + 0.5))
    C = quadrant(wp_prime(z, tau))
    return X, Y, Z, C


def draw(ax, Sval, tv=math.pi / 2, lim=4.6, fibres=True):
    rho = abs(W(Sval))
    ax.computed_zorder = False  # keep the Hopf-circle axes visible on top of the tori
    for thv in LAYERS:
        tau = 1j * math.exp(-float(P_num(tv, thv)))
        alpha = math.atan(tau.imag)
        X, Y, Z, C = surface(alpha, tau, Sval, rho)
        fc = np.zeros(X.shape + (3,)); fc[:-1, :] = COLORS[C]; fc[-1, :] = fc[-2, :]
        ax.plot_surface(X, Y, Z, facecolors=fc, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=True, zorder=1)
    if fibres:
        s = np.linspace(0, 2 * np.pi, 300)
        for s0 in np.linspace(0, 2 * np.pi, 4, endpoint=False):
            z1, z2 = c2_point(math.pi / 4, s0 + s, s)
            X, Y, Z = stereo(z1, z2, rho=rho)
            ax.plot(X, Y, Z, color="k", lw=1.8, zorder=10)
        z1, z2 = c2_point(math.pi / 4, np.array([math.pi * Sval / 4]), np.array([math.pi * Sval / 4]))
        X, Y, Z = stereo(z1, z2, rho=rho)
        ax.scatter(X, Y, Z, color="yellow", edgecolors="k", s=60, depthshade=False, zorder=11)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim * 0.75, lim * 0.75)
    ax.set_box_aspect((1, 1, 0.75)); ax.view_init(elev=24, azim=-50); ax.set_axis_off()


def part_2():
    print("\n=== figures ===")
    fig = plt.figure(figsize=(16, 5.2))
    for k, Sv in enumerate((0, 1, 2, 3)):
        ax = fig.add_subplot(1, 4, k + 1, projection="3d"); draw(ax, Sv)
        w = W(Sv)
        ax.set_title(f"S = {Sv}:  W = {w.real:+.3f}{w.imag:+.3f}i\nturn {45 * Sv} deg, scale {abs(w):.3f}", fontsize=9)
    fig.suptitle("The author's rotation factor W(S) = (1+i)^S / e^(S/pi) on the nested-tori S³ (t = pi/2): every torus "
                 "turns along its Hopf circles (black: the rotation axes,\nround Villarceau circles on the square torus "
                 "tau = i; yellow dot = the point that started at sigma = delta = 0) and the whole S³ grows by e^{0.0283 S}",
                 fontsize=9)
    fig.subplots_adjust(left=0, right=1, bottom=0.03, top=0.82, wspace=0); _credit(fig)
    fig.savefig(os.path.join(FIG, "Z4_hopf_rotation_W.png"), dpi=140); plt.close(fig)

    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_axes([0, 0.04, 1, 0.88], projection="3d")
    ttl = fig.text(0.5, 0.95, "", ha="center", fontsize=10)
    Ss = np.linspace(0, 8, 65)

    def frame(k):
        ax.cla(); draw(ax, Ss[k])
        ttl.set_text(f"W(S) = (1+i)^S / e^(S/pi) on S³    S = {Ss[k]:.2f}   (turn {45 * Ss[k]:.0f} deg)")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(Ss), blit=False).save(
        os.path.join(FIG, "Z5_hopf_rotation_W.gif"), writer=animation.PillowWriter(fps=10))
    plt.close(fig)
    print("   wrote Z4 png and Z5 gif")


if __name__ == "__main__":
    part_1()
    if "--no-figures" not in sys.argv:
        part_2()
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "s3_hopf_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
