"""
The author's wp' quadrant colouring on every layer of the Gowdy torus stack.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry, Section 21 and
      create_quadrant_torus.py (colours, conformal meridian coordinate, wp' series).

Each layer theta of the stack is a flat torus with modulus tau(theta,t) = i e^{-P(theta,t)}.
On it, Y = wp'(zeta; tau) with zeta = a + b tau (a = parallel fraction, b = conformal
meridian fraction), coloured by the quadrant of Y exactly as in the author's file:
  I  Re>0 Im>0 orange,  II Re<0 Im>0 blue,  III Re<0 Im<0 purple,  IV Re>0 Im<0 green.

Run:  python scripts/gowdy_quadrant_colouring.py   (writes figures/H*, data/quadrant_checks.json)
"""
import json
import math
import os
import sys

import mpmath as mp
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_torus_stack import P_field, proper_layer_positions  # noqa: E402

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
CREDIT = ("© 2026 Shaimaa Said Soltan — wp' quadrant colouring on the Gowdy torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
COLORS = np.array([(225, 100, 35), (45, 115, 205), (150, 65, 170), (25, 155, 110)]) / 255.0  # author's
CHECKS, RESULTS = [], {}


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


# ---------------------------------------------------------------------------
# wp' for any tau (the author's Fourier series, with complex q = e^{2 pi i tau})
# ---------------------------------------------------------------------------
def wp_prime(z, tau, nterms=60):
    """wp'(z; Z + tau Z). Valid for |Im z| < Im tau; reduce z to the centred cell first."""
    z = np.asarray(z, dtype=complex)
    q = np.exp(2j * np.pi * tau)
    Y = -2 * np.pi ** 3 * np.cos(np.pi * z) / np.sin(np.pi * z) ** 3
    for n in range(1, nterms + 1):
        # q^n sin(2 pi n z) written as (e^{2 pi i n (tau+z)} - e^{2 pi i n (tau-z)}) / 2i: identical, never overflows
        Y = Y + 16 * np.pi ** 3 * n * n / (1 - q ** n) * (
            np.exp(2j * np.pi * n * (tau + z)) - np.exp(2j * np.pi * n * (tau - z))) / 2j
    return Y


def reduce_cell(z, tau):
    """Map z to the centred cell  z = x + y tau,  x, y in [-1/2, 1/2)."""
    y = np.imag(z) / tau.imag
    x = np.real(z) - y * tau.real
    x = x - np.floor(x + 0.5)
    y = y - np.floor(y + 0.5)
    return x + y * tau


def wp_prime_lattice(z, tau, N=150):
    """Independent check: -2 sum (z - m - n tau)^-3, symmetric truncation."""
    m, n = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1))
    return -2 * np.sum((z - m - n * tau) ** -3.0)


def quadrant(Y):
    return np.where(Y.real > 0, np.where(Y.imag > 0, 0, 3), np.where(Y.imag > 0, 1, 2))


# ---------------------------------------------------------------------------
# PART 1. Validate wp'
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: wp' for every layer modulus ===")
    worst = 0
    for tau in (1j * 0.45, 1j, 1j * 2.4, 0.3 + 1.1j):
        for z in (0.21 + 0.13j, -0.37 + 0.05j, 0.11 - 0.2j):
            zr = reduce_cell(z, tau)
            a = complex(wp_prime(zr, tau))
            b = complex(wp_prime_lattice(zr, tau))
            worst = max(worst, abs(a - b) / abs(b))
    check("H1 Fourier series for wp' agrees with the direct lattice sum (4 moduli incl. tau1 != 0)",
          worst, 0, 1e-4)
    # zeros at the three half-periods (author's Section 17.3: zeta = 1/2 on the outer equator)
    zmax = 0
    for tau in (1j * 0.45, 1j, 1j * 2.4):
        for hp in (0.5, tau / 2, (1 + tau) / 2):
            zmax = max(zmax, abs(complex(wp_prime(reduce_cell(hp + 1e-12, tau), tau))))
    check("H2 wp' vanishes at the three half-periods 1/2, tau/2, (1+tau)/2 on every layer", zmax, 0, 1e-6)
    # mpmath cross-check via Jacobi elliptic functions (rectangular lattice, as in the author's file)
    mp.mp.dps = 30
    t2 = mp.mpf("0.731")
    qn = mp.exp(-mp.pi * t2)
    T2, T3, T4 = [mp.jtheta(k, 0, qn) ** 4 for k in (2, 3, 4)]
    e1 = mp.pi ** 2 * (T3 + T4) / 3; e2 = mp.pi ** 2 * (T2 - T4) / 3; e3 = -mp.pi ** 2 * (T2 + T3) / 3
    dd = mp.sqrt(e1 - e3); mm = (e2 - e3) / (e1 - e3)
    def yy(z):
        sn = mp.ellipfun("sn", dd * z, mm)
        return -2 * dd ** 3 * mp.ellipfun("cn", dd * z, mm) * mp.ellipfun("dn", dd * z, mm) / sn ** 3
    worst = 0
    for z in (0.17 + 0.2j, -0.33 + 0.11j, 0.41 - 0.3j):
        zz = complex(z.real, z.imag * float(t2))
        worst = max(worst, abs(complex(yy(mp.mpc(zz))) - complex(wp_prime(zz, 1j * float(t2)))) / abs(complex(yy(mp.mpc(zz)))))
    check("H3 wp' agrees with the Jacobi-elliptic formula used in the author's verification", worst, 0, 1e-10)


# ---------------------------------------------------------------------------
# PART 2. Colouring a layer: conformal coordinates of the author's torus
# ---------------------------------------------------------------------------
def layer_zeta(u, v, Rh):
    """Author's B=0 torus with R/r = Rh: zeta = a + b tau, a = v/2pi, b = conformal meridian fraction."""
    K = math.sqrt((Rh + 1) / (Rh - 1))
    a = v / (2 * np.pi)
    b = np.arctan2(np.sin(u / 2) / K, np.cos(u / 2)) / np.pi
    return a, b


def layer_colours(P, nu=56, nv=84):
    tau = 1j * math.exp(-P)
    Rh = math.sqrt(1 + math.exp(2 * P))
    u, v = np.meshgrid((np.arange(nu) + 0.5) * 2 * np.pi / nu, (np.arange(nv) + 0.5) * 2 * np.pi / nv,
                       indexing="ij")
    a, b = layer_zeta(u, v, Rh)
    z = (a - np.floor(a + 0.5)) + tau * (b - np.floor(b + 0.5))
    Q = quadrant(wp_prime(z, tau))
    return u, v, Rh, Q


def area_fractions(tau, n=400):
    """Fractions of the flat (physical) layer area in each quadrant."""
    x, y = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    Q = quadrant(wp_prime(x + y * tau, tau))
    return np.array([np.mean(Q == k) for k in range(4)])


def part_2():
    print("\n=== PART 2: symmetries of the colouring along the stack ===")
    # B=0 conformal coordinate: total meridian period is tau_2
    for P in (-0.8, 0.0, 0.6):
        Rh = math.sqrt(1 + math.exp(2 * P))
        u = np.linspace(0, 2 * np.pi, 200001)
        integrand = 1 / (Rh + np.cos(u))           # sqrt(E)/d with r = 1, R = Rh
        L = np.trapezoid(integrand, u)
        check(f"H4 layer conformal meridian period L/2pi = Im tau = e^-P (P={P})", L / (2 * np.pi), math.exp(-P), 1e-9)
    # Theorem: rectangular lattice -> all four quadrants have exactly 1/4 of the layer area
    worst = 0
    for t2 in (0.4, 0.8, 1.0, 1.7, 2.6):
        worst = max(worst, float(np.max(np.abs(area_fractions(1j * t2) - 0.25))))
    check("H5 every polarized layer (Re tau = 0) has exactly 1/4 of its area in each colour "
          "(wp'(-z)=-wp'(z) and wp'(conj z)=conj wp'(z))", worst, 0, 2e-3)
    # Cross-polarization fingerprint: Re tau != 0 breaks I = IV but keeps I = III
    fr = area_fractions(0.3 + 1.1j)
    RESULTS["fractions_tau_0.3+1.1i"] = fr.tolist()
    check("H6a tilted layer (Re tau != 0) keeps I = III (oddness)", fr[0] - fr[2], 0, 2e-3)
    check("H6b tilted layer (Re tau != 0) breaks I = IV: colour imbalance measures the second "
          "gravitational-wave polarization", float(abs(fr[0] - fr[3]) > 0.01), 1.0, 0)
    # Meridian <-> parallel swap (tau -> -1/tau): Y' = tau^3 Y at the same physical point
    worst, perm_ok = 0, True
    for t2 in (0.55, 1.3, 2.2):
        tau = 1j * t2
        taup = -1 / tau
        for z in (0.13 + 0.07j * t2, -0.29 + 0.31j * t2, 0.4 - 0.2j * t2):
            Y = complex(wp_prime(reduce_cell(z, tau), tau))
            Yp = complex(wp_prime(reduce_cell(z / tau, taup), taup))
            worst = max(worst, abs(Yp - tau ** 3 * Y) / abs(Yp))
            qa, qb = int(quadrant(np.array([Y]))[0]), int(quadrant(np.array([Yp]))[0])
            perm_ok &= qb == {0: 3, 1: 0, 2: 1, 3: 2}[qa]
    check("H7 meridian<->parallel swap multiplies Y by tau^3 = -i Im(tau)^3 at the same point", worst, 0, 1e-8)
    check("H8 ...so the swap rotates the colours a quarter turn: I->IV, II->I, III->II, IV->III",
          float(perm_ok), 1.0, 0)


# ---------------------------------------------------------------------------
# PART 3. Figures and animation
# ---------------------------------------------------------------------------
def draw_coloured_stack(ax, t, nlayers=8, height=15.0):
    thetas = np.arange(nlayers) * 2 * np.pi / nlayers
    zs = proper_layer_positions(t, thetas) * height
    for th, z0 in zip(thetas, zs):
        P = P_field(t, th)
        u, v, Rh, Q = layer_colours(P)
        r = 0.8 / math.sqrt(Rh); R = Rh * r
        X = (R + r * np.cos(u)) * np.cos(v); Yc = (R + r * np.cos(u)) * np.sin(v); Z = z0 + r * np.sin(u)
        ax.plot_surface(X, Yc, Z, facecolors=COLORS[Q], rstride=1, cstride=1, linewidth=0,
                        antialiased=False, shade=True)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_zlim(-0.8, height + 0.8)
    ax.set_box_aspect((1, 1, 3.2), zoom=1.35); ax.view_init(elev=32, azim=-60); ax.set_axis_off()


def part_3():
    print("\n=== PART 3: figures ===")
    # H1: the eight flat layers (zeta-plane cells) at two times
    fig, axes = plt.subplots(2, 8, figsize=(16, 5.6))
    n = 220
    for row, t in enumerate((0.05, 3.5)):
        for k in range(8):
            th = 2 * np.pi * k / 8
            P = P_field(t, th); t2 = math.exp(-P)
            x, y = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
            Q = quadrant(wp_prime(x + 1j * t2 * y, 1j * t2))
            ax = axes[row, k]
            ax.imshow(COLORS[Q], origin="lower", extent=(-0.5, 0.5, -t2 / 2, t2 / 2))
            ax.set_xlim(-0.5, 0.5); ax.set_ylim(-1.5, 1.5); ax.set_xticks([]); ax.set_yticks([])
            ax.set_title(f"layer {k}\nIm tau={t2:.2f}", fontsize=8)
        axes[row, 0].set_ylabel(f"t = {t}", fontsize=10)
    fig.suptitle("The author's wp' quadrant colouring on each flat layer (true shape: width 1, height Im tau).\n"
                 "Horizontal = parallel, vertical = meridian; the gravitational wave changes each layer's height.",
                 fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 0.92)); _credit(fig)
    fig.savefig(os.path.join(FIG, "H1_layer_colourings.png"), dpi=140); plt.close(fig)

    # H2: coloured 3D stack snapshots
    fig = plt.figure(figsize=(15, 8.5))
    fig.subplots_adjust(left=0, right=1, bottom=0.02, top=0.86, wspace=0)
    for i, t in enumerate((0.05, 1.5, 3.5, 6.0, 11.0)):
        ax = fig.add_subplot(1, 5, i + 1, projection="3d")
        draw_coloured_stack(ax, t)
        ax.set_title(f"t = {t}", fontsize=10)
    fig.suptitle("Gowdy torus stack with the author's quadrant colouring Y = wp'(a + b tau) on every layer\n"
                 "orange I, blue II, purple III, green IV; each layer uses its own physical tau(theta, t)",
                 fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "H2_coloured_stack.png"), dpi=140); plt.close(fig)

    # H3: the meridian<->parallel swap rotates the colours
    fig, ax = plt.subplots(1, 2, figsize=(9, 4.4))
    t2 = 1.6; tau = 1j * t2; n = 260
    x, y = np.meshgrid((np.arange(n) + 0.5) / n - 0.5, (np.arange(n) + 0.5) / n - 0.5)
    z = x + tau * y
    ax[0].imshow(COLORS[quadrant(wp_prime(z, tau))], origin="lower", extent=(-.5, .5, -t2 / 2, t2 / 2))
    ax[0].set_title(f"basis (parallel, meridian), tau = {t2}i")
    taup = -1 / tau
    Yp = wp_prime(reduce_cell(z / tau, taup), taup)
    ax[1].imshow(COLORS[quadrant(Yp)], origin="lower", extent=(-.5, .5, -t2 / 2, t2 / 2))
    ax[1].set_title("same layer, swapped basis tau -> -1/tau\ncolours rotate a quarter turn")
    for a_ in ax:
        a_.set_xlabel("parallel"); a_.set_ylabel("meridian")
    fig.tight_layout(); _credit(fig)
    fig.savefig(os.path.join(FIG, "H3_swap_rotates_colours.png"), dpi=150); plt.close(fig)

    # H4: animation
    fig = plt.figure(figsize=(5, 9))
    fig.subplots_adjust(left=0, right=1, bottom=0.02, top=0.95)
    ax = fig.add_subplot(111, projection="3d")
    times = np.concatenate([np.linspace(0.05, 2, 20), np.linspace(2, 12, 36)])

    def frame(k):
        ax.cla(); draw_coloured_stack(ax, times[k])
        ax.set_title(f"Coloured Gowdy torus stack   t = {times[k]:.2f}", fontsize=10)
        return []
    _credit(fig)
    animation.FuncAnimation(fig, frame, frames=len(times), blit=False).save(
        os.path.join(FIG, "H4_coloured_breathing_stack.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote H1-H3 png and H4 gif")


if __name__ == "__main__":
    part_1(); part_2(); part_3()
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "quadrant_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
