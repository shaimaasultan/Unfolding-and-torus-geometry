"""
Waves along each torus, part 2: your B, and what the shear and stretch glues do to waves along the torus.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the torus model.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry: the tube parameter B (tube radius r_0 e^{B sin U}),
      the windings A = p/d, the step tau -> tau + m (shear) and the size factor e^{S/pi} (stretch).

  PART 1  your B, read correctly. The round torus (B = 0) is up-down symmetric, so its layer's conformal factor has only
          cosine waves. B tilts the tube: it adds the SINE wave, linear in B and odd under B -> -B. B is the size of the
          up-down (odd) wave along the meridian, the (1, 0) winding.
  PART 2  how each glue moves the waves along the torus, n = (p, d):
          turns: finite orbits (4, 6);  shear tau -> tau + m: (p, d) -> (p, d - m p), p kept, an infinite orbit;
          golden stretch: |n| grows by phi^2 per trip, but the golden norm Q = d^2 + p d - p^2 is kept.
  PART 3  one orbit = one wave on the whole stack line. Gluing condition f(theta + 2 pi, x) = f(theta, M x) turns each
          orbit into one field on the infinite line with layer potential K^2(theta). Shear: K^2 is a parabola (Landau
          problem); golden stretch: K^2 = 8 pi^2 |Q|/sqrt5 cosh(2 alpha (theta - theta_0)). Both confine.
  PART 4  the waves along the torus are TRAPPED: discrete levels. Shear: Landau levels (2n + 1) m|p| t^{-3/4}, each
          m|p|-fold degenerate. Golden stretch: levels set by the golden norm |Q| alone.
  PART 5  quantum: graviton pair creation for the trapped levels (multi-level Bogoliubov), unitarity and convergence
          of the sum over all orbits.
  PART 6  the field model: on the uniform stack the layer-potential wave operator reproduces the exact master
          equations of sec. 13.13 to a few percent (it is the frozen-layer approximation, stated as such).

Run:  python scripts/gowdy_waves_glues.py
      (writes figures/WG1_waves_glues.png, data/waves_glues_checks.json)
"""
import importlib.util
import io
import contextlib
import json
import math
import os

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, eigh_tridiagonal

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
CREDIT = ("© 2026 Shaimaa Said Soltan — waves along each torus: your B, shear Landau levels, golden-norm levels "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T1 = 1.0, 10.0
PHI = (1 + math.sqrt(5)) / 2
LAM = PHI ** 2                       # golden stretch factor e^{S/pi}, S = 3.0235
ALPHA = math.log(LAM) / (2 * math.pi)


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


# ---------------------------------------------------------------------------
# PART 1: B
# ---------------------------------------------------------------------------
R0 = math.exp(math.pi)
GG = 0.8667469821326048
RS_USER = R0 * (math.exp(0.55) + GG)


def layer_waves(B, Rs=RS_USER, n=4096, H=4):
    """cosine and sine amplitudes of the layer's conformal factor ln rho(phi), phi the conformal meridian coordinate
    measured from the outer equator U = 0"""
    U = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rt = R0 * np.exp(B * np.sin(U))
    rho = Rs + rt * np.cos(U); z = rt * np.sin(U)
    d = lambda f: np.fft.irfft(1j * np.fft.rfftfreq(n, 1 / n) * np.fft.rfft(f), n=n)
    g = np.hypot(d(rho), d(z)) / rho
    G = np.fft.rfft(g); kk = np.fft.rfftfreq(n, 1 / n)
    per = G[0].real / n * 2 * np.pi
    # phi(U) = per*U/2pi + periodic part (spectral integration)
    Gp = G.copy(); Gp[0] = 0; Gp[1:] = Gp[1:] / (1j * kk[1:])
    phi = per * U / (2 * np.pi) + np.fft.irfft(Gp, n=n) - np.fft.irfft(Gp, n=n)[0]
    # Fourier coefficients in phi: integral over phi = integral over U of (dphi/dU) dU
    lr = np.log(rho); w = g * (U[1] - U[0])
    c = np.array([np.sum(lr * np.cos(2 * np.pi * h * phi / per) * w) for h in range(1, H + 1)]) * 2 / per
    s = np.array([np.sum(lr * np.sin(2 * np.pi * h * phi / per) * w) for h in range(1, H + 1)]) * 2 / per
    return c, s, per


def part_1():
    print("=== PART 1: your B, read correctly ===", flush=True)
    c0, s0, _ = layer_waves(0.0)
    check("WG1 the round torus (B = 0) carries only cosine waves along its meridian: its layer is up-down symmetric, "
          "so the sine (odd) waves vanish (largest %.1e, while the cosine wave is %.3f). This is why the old test WT10 "
          "failed: the cosine wave is the round torus itself, not B" % (np.max(np.abs(s0)), abs(c0[0])),
          np.max(np.abs(s0)) < 1e-10 and abs(c0[0]) > 0.05, (c0.tolist(), s0.tolist()))
    sm = {B: layer_waves(B)[1][0] for B in (-0.02, -0.01, 0.01, 0.02)}
    lin = abs(sm[0.02] / 0.02 - sm[0.01] / 0.01) / abs(sm[0.01] / 0.01)
    odd = max(abs(sm[0.01] + sm[-0.01]), abs(sm[0.02] + sm[-0.02])) / abs(sm[0.01])
    check("WG2 B makes the sine wave: its size grows linearly with B (slope %.4f per unit B, the same at B = 0.01 and "
          "0.02 to %.1e) and flips sign with B (B -> -B is the up-down mirror, odd part to %.1e), with the tube's "
          "centre held fixed" % (sm[0.01] / 0.01, lin, odd), lin < 0.03 and odd < 0.02, sm)
    Bs = np.linspace(-1, 1, 21)
    sc = np.array([layer_waves(B)[1][0] for B in Bs])
    cs = np.array([layer_waves(B)[0][0] for B in Bs])
    cU, sU, perU = layer_waves(0.55)
    RESULTS["B"] = {"B_user": 0.55, "sine_waves_user": sU.tolist(), "cosine_waves_user": cU.tolist(),
                    "scan_B": Bs.tolist(), "scan_sine1": sc.tolist(), "scan_cosine1": cs.tolist(),
                    "slope_small_B": sm[0.01] / 0.01}
    check("WG3 at your B = 0.55 the up-down wave along the meridian (winding (1, 0), A = 0) has size %.4f (the first "
          "harmonic; harmonics 2-4: %s). So B is the amplitude of an even-polarisation graviton wave along the torus: "
          "the up-down tilt your tube carries, which the two symmetries had forbidden"
          % (sU[0], ", ".join("%.4f" % v for v in sU[1:])), abs(sU[0]) > 0.01, sU.tolist())
    return Bs, sc, cs


# ---------------------------------------------------------------------------
# PART 2: glues on waves along the torus
# ---------------------------------------------------------------------------
def act(M, n):
    Mi = np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
    return tuple(int(v) for v in Mi.T @ np.array(n))


GOLD = np.array([[2, 1], [1, 1]])


def Qnorm(p, d):
    return d * d + p * d - p * p


def part_2():
    print("\n=== PART 2: how the shear and the stretch move the waves along the torus ===", flush=True)
    ok, degs = True, {}
    for m in (1, 2, 3):
        M = np.array([[1, m], [0, 1]])
        for p in range(-4, 5):
            for d in range(-6, 7):
                q2 = act(M, (p, d))
                ok &= q2 == (p, d - m * p)
        for p in (1, 2, 3, 4):
            classes = {d % (m * p) for d in range(-50, 50)}
            degs[f"m={m},p={p}"] = len(classes)
    okdeg = all(v == int(k.split(",")[0][2:]) * int(k.split(",")[1][2:]) for k, v in degs.items())
    RESULTS["shear_orbits_per_p"] = degs
    check("WG4 the shear tau -> tau + m moves a wave along the torus as (p, d) -> (p, d - m p): the winding p is kept and "
          "d keeps shifting, so (for p != 0) the wave never comes back. For each p there are exactly m|p| distinct "
          "orbits; the p = 0 waves are left alone and stay ordinary standing waves", ok and okdeg, degs)
    okQ, grow, allnz = True, [], True
    for p in range(-6, 7):
        for d in range(-6, 7):
            if (p, d) == (0, 0):
                continue
            allnz &= Qnorm(p, d) != 0
            n = (p, d)
            for _ in range(4):
                n2 = act(GOLD, n)
                okQ &= Qnorm(*n2) == Qnorm(*n)
                n = n2
            n = (p, d)
            for _ in range(12):
                n = act(GOLD, n)
            m1 = act(GOLD, n)
            grow.append(math.hypot(*m1) / math.hypot(*n))
    RESULTS["golden_growth_per_trip"] = [min(grow), max(grow)]
    check("WG5 the golden stretch moves a wave along the torus to ever shorter wavelengths: after a few trips |n| grows "
          "by phi^2 = %.4f per trip (%.4f-%.4f), but the golden norm Q = d^2 + p d - p^2 is kept exactly; and Q is "
          "never 0 for a wave (phi is irrational), so no wave escapes the cascade" % (LAM, min(grow), max(grow)),
          okQ and allnz and abs(min(grow) - LAM) < 1e-6 and abs(max(grow) - LAM) < 1e-6, (min(grow), max(grow)))


# ---------------------------------------------------------------------------
# PART 3: one orbit = one wave on the stack line
# ---------------------------------------------------------------------------
def K2_shear(theta, p, d, m, Y=1.0):
    b = m / (2 * math.pi)
    return 4 * math.pi ** 2 * (Y * Y * p * p + (b * p * theta - d) ** 2) / Y


V_P = np.array([PHI, 1.0]) / math.sqrt(PHI ** 2 + 1)       # stretched direction (eigenvalue phi^2)
V_M = np.array([-1 / PHI, 1.0]) / math.sqrt(1 / PHI ** 2 + 1)


def K2_gold(theta, p, d):
    cp, cm = p * V_P[0] + d * V_P[1], p * V_M[0] + d * V_M[1]
    return 4 * math.pi ** 2 * (cp * cp * np.exp(-2 * ALPHA * theta) + cm * cm * np.exp(2 * ALPHA * theta))


def theta0_gold(p, d):
    cp, cm = p * V_P[0] + d * V_P[1], p * V_M[0] + d * V_M[1]
    return math.log(abs(cp / cm)) / (2 * ALPHA)


def part_3():
    print("\n=== PART 3: each orbit is one wave on the whole stack line ===", flush=True)
    th = np.linspace(-7, 7, 29)
    e1 = 0.0
    for m in (1, 2):
        M = np.array([[1, m], [0, 1]])
        for p in range(-3, 4):
            for d in range(-4, 5):
                n2 = act(M, (p, d))
                e1 = max(e1, np.max(np.abs(K2_shear(th + 2 * np.pi, p, d, m) - K2_shear(th, *n2, m))))
    e2, e3 = 0.0, 0.0
    for p in range(-4, 5):
        for d in range(-4, 5):
            if (p, d) == (0, 0):
                continue
            n2 = act(GOLD, (p, d))
            a, b = K2_gold(th + 2 * np.pi, p, d), K2_gold(th, *n2)
            e2 = max(e2, np.max(np.abs(a - b) / b))
            c = 8 * math.pi ** 2 * abs(Qnorm(p, d)) / math.sqrt(5) * np.cosh(2 * ALPHA * (th - theta0_gold(p, d)))
            e3 = max(e3, np.max(np.abs(K2_gold(th, p, d) - c) / c))
    check("WG6 the gluing f(theta + 2 pi, x) = f(theta, M x) makes each orbit ONE wave on the infinite stack line: the "
          "layer potential obeys K^2_n(theta + 2 pi) = K^2_{Mn}(theta) for the shear (%.0e) and the golden stretch "
          "(%.0e). Shear: K^2 = 4 pi^2 (p^2 Y^2 + (b p theta - d)^2)/Y, a parabola centred at theta_0 = d/(b p); "
          "golden: K^2 = 8 pi^2 |Q|/sqrt5 cosh(2 alpha (theta - theta_0)) (%.0e), alpha = ln(phi^2)/2pi. "
          "Both rise without bound on both sides" % (e1, e2, e3), e1 < 1e-8 and e2 < 1e-12 and e3 < 1e-12, (e1, e2, e3))


# ---------------------------------------------------------------------------
# PART 4: trapped levels
# ---------------------------------------------------------------------------
def grid_levels(Vfun, L, N=2400, k=40):
    x = np.linspace(-L, L, N); h = x[1] - x[0]
    dg = 2 / h ** 2 + Vfun(x); off = -np.ones(N - 1) / h ** 2
    w, v = eigh_tridiagonal(dg, off, select="i", select_range=(0, k - 1))
    return x, w, v / math.sqrt(h)


def part_4():
    print("\n=== PART 4: the waves along the torus are trapped: discrete levels ===", flush=True)
    worst = 0.0
    for m in (1, 2):
        for p in (1, 2, 3):
            for tv in (1.0, 4.0, 10.0):
                s = tv ** -1.5
                _, w, _ = grid_levels(lambda x: s * K2_shear(x, p, 0, m), 30 / math.sqrt(p), N=4000, k=8)
                ex = 4 * math.pi ** 2 * p * p * s + (2 * np.arange(8) + 1) * m * p * tv ** -0.75
                worst = max(worst, np.max(np.abs(w - ex) / ex))
    check("WG7 shear: the waves along the torus sit in Landau levels. With winding p and layer area t the levels are "
          "4 pi^2 p^2 Y t^{-3/2} + (2n + 1) m|p| t^{-3/4}/sqrt(Y), n = 0, 1, 2, ... (grid vs formula %.1e), each level "
          "m|p|-fold degenerate (one copy per orbit, WG4): the shear acts on these waves like a magnetic field of flux m, "
          "and the Landau index n replaces the wave number along the stack" % worst, worst < 2e-4, worst)
    orbits = {}
    for p in range(-12, 13):
        for d in range(-12, 13):
            if (p, d) == (0, 0):
                continue
            t0 = theta0_gold(p, d)
            if 0 <= t0 < 2 * math.pi - 1e-9:
                orbits.setdefault(abs(Qnorm(p, d)), []).append((p, d))
    orbits = {Q: v for Q, v in sorted(orbits.items()) if Q <= 20}
    RESULTS["golden_orbits_by_Q"] = {str(Q): v for Q, v in orbits.items()}
    print("   golden stretch: orbits of waves along the torus with golden norm |Q|:",
          {Q: len(v) for Q, v in orbits.items()})
    s = T1 ** -1.5
    spread = 0.0
    for Q, reps in orbits.items():
        sp_ = []
        for (p, d) in reps:
            t0 = theta0_gold(p, d)
            _, w, _ = grid_levels(lambda x: s * K2_gold(x + t0, p, d), 40, N=3000, k=6)
            sp_.append(w)
        sp_ = np.array(sp_)
        spread = max(spread, np.max(np.ptp(sp_, axis=0) / sp_[0]))
    missing = [Q for Q in range(1, 21) if Q not in orbits]
    RESULTS["golden_missing_norms"] = missing
    check("WG8 golden stretch: every wave along the torus is trapped, and its levels depend on the golden norm |Q| alone "
          "(all orbits with the same |Q| have the same levels to %.0e). The allowed norms are those of Z[phi]: |Q| = "
          "%s appear, %s never do (no wave has them)" % (spread, ", ".join(map(str, orbits)),
                                                        ", ".join(map(str, missing))),
          spread < 1e-8 and 1 in orbits and 2 not in orbits, {Q: len(v) for Q, v in orbits.items()})
    return orbits


# ---------------------------------------------------------------------------
# PART 5: quantum, multi-level Bogoliubov
# ---------------------------------------------------------------------------
def bogoliubov(Vfun, L, Nb, Ngrid=1600):
    """trapped field chi'' + (-d^2 + s(t) V(theta) + 1/(4t^2)) chi = 0, s = t^{-3/2}; Galerkin basis of the Nb lowest
    levels at t_ref = sqrt(t0 t1); order-2 adiabatic vacuum for each instantaneous level at t0 and t1"""
    x = np.linspace(-L, L, Ngrid); h = x[1] - x[0]
    V = Vfun(x)
    sref = math.sqrt(T0 * T1) ** -1.5
    w, B = eigh_tridiagonal(2 / h ** 2 + sref * V, -np.ones(Ngrid - 1) / h ** 2, select="i",
                               select_range=(0, Nb - 1))
    D = np.diag(w) - sref * (B.T * V) @ B
    Vb = (B.T * V) @ B
    Om2 = lambda tv: D + tv ** -1.5 * Vb + np.eye(Nb) / (4 * tv * tv)

    def vac(tv):
        e = 1e-3
        ws = [eigh(Om2(tv + j * e), eigvals_only=True) for j in (-2, -1, 0, 1, 2)]
        lam, U = eigh(Om2(tv))
        w0 = np.sqrt(lam)
        w2 = np.array(ws)
        wd = (w2[3] - w2[1]) / (2 * e); wdd = (w2[3] - 2 * w2[2] + w2[1]) / e ** 2
        om = np.sqrt(w2[2]); omd = wd / (2 * om); omdd = (wdd - 2 * omd ** 2) / (2 * om)
        W2 = w2[2] - 0.5 * (omdd / om - 1.5 * (omd / om) ** 2)
        W = np.where(W2 > 0.5 * w2[2], np.sqrt(np.abs(W2)), w0)
        Wp = np.sqrt(np.abs(w2[3])); Wm = np.sqrt(np.abs(w2[1]))      # slope of the level frequency
        Wd = np.where(W2 > 0.5 * w2[2], (Wp - Wm) / (2 * e), 0.0)
        X = U / np.sqrt(2 * W); Xd = U * ((-1j * W - Wd / (2 * W)) / np.sqrt(2 * W))
        return X, Xd

    X0, Xd0 = vac(T0)

    def rhs(tv, y):
        Xm = y[:Nb * Nb].reshape(Nb, Nb)
        return np.concatenate([y[Nb * Nb:], (-Om2(tv) @ Xm).ravel()])
    y0 = np.concatenate([X0.astype(complex).ravel(), Xd0.ravel()])
    s = solve_ivp(rhs, (T0, T1), y0, method="DOP853", rtol=1e-12, atol=1e-14)
    X = s.y[:Nb * Nb, -1].reshape(Nb, Nb); Xd = s.y[Nb * Nb:, -1].reshape(Nb, Nb)
    v, vd = vac(T1)
    alpha = 1j * (v.conj().T @ Xd - vd.conj().T @ X)
    beta = -1j * (v.T @ Xd - vd.T @ X)
    uni = np.max(np.abs(alpha @ alpha.conj().T - beta @ beta.conj().T - np.eye(Nb)))
    return float(np.sum(np.abs(beta) ** 2)), float(uni), np.sum(np.abs(beta) ** 2, axis=1)


def part_5(orbits):
    print(chr(10) + "=== PART 5: quantum: pair creation of the trapped waves ===", flush=True)
    m, NB = 1, 30
    shear = {}
    for p in (1, 2, 3, 4, 5, 6):
        b2, uni, _ = bogoliubov(lambda x: K2_shear(x, p, 0, m), 32 / math.sqrt(p), NB)
        shear[p] = (b2, uni)
        print("   shear m = 1, winding p = %d: sum |beta|^2 over %d Landau levels = %.3e; unitarity %.0e"
              % (p, NB, b2, uni), flush=True)
    nb_scan = {Nb: bogoliubov(lambda x: K2_shear(x, 1, 0, m), 32, Nb)[0] for Nb in (20, 30, 40)}
    print("   p = 1 with 20 / 30 / 40 levels kept:", ["%.2e" % v for v in nb_scan.values()])
    run, tot = [], 0.0
    for p in shear:
        tot += 2 * m * p * shear[p][0]
        run.append(tot)
    gold = {}
    for Q in [q for q in orbits if q <= 11]:
        p, d = orbits[Q][0]
        t0 = theta0_gold(p, d)
        b2, uni, _ = bogoliubov(lambda x: K2_gold(x + t0, p, d), 40, NB)
        gold[Q] = (b2, uni, len(orbits[Q]))
        print("   golden stretch, |Q| = %d (%d orbits): sum |beta|^2 = %.3e; unitarity %.0e"
              % (Q, len(orbits[Q]), b2, uni), flush=True)
    grun, gt = [], 0.0
    for Q in gold:
        gt += gold[Q][0] * gold[Q][2]
        grun.append(gt)
    unis = max([v[1] for v in shear.values()] + [g[1] for g in gold.values()])
    RESULTS["quantum"] = {"levels_kept": NB, "shear_m1": {str(p): shear[p] for p in shear},
                          "shear_running_total": run, "shear_p1_levels_scan": nb_scan,
                          "golden": {str(Q): gold[Q] for Q in gold}, "golden_running_total": grun}
    check("WG9 quantum: the trapped waves of every orbit evolve unitarily (alpha alpha^dag - beta beta^dag = 1 to %.0e, "
          "shear and golden stretch alike), and pair creation is tiny: %.1e per orbit at p = 1" % (unis, shear[1][0]),
          unis < 1e-4 and shear[1][0] < 1e-2, unis)
    fall = shear[1][0] / shear[6][0]
    check("WG10 shorter waves along the torus are created far less: per orbit the creation falls %.0fx from p = 1 to "
          "p = 6, faster than the Landau degeneracy m|p| grows, so the total over the shear lattice levels off: %s "
          "(|p| <= 1..6)" % (fall, ", ".join("%.2e" % v for v in run)), fall > 30 and (run[-1] - run[-2]) < 0.05 * run[-1],
          run)
    v = list(nb_scan.values())
    check("WG11 OPEN: the sum over Landau levels inside one orbit is not yet settled (%s with 20, 30, 40 levels kept). "
          "The order-2 vacuum is set level by level and ignores how the levels change shape as the layer grows; that "
          "adds a little to every high level. Fixing it needs an adiabatic vacuum for the whole trap (next step)"
          % ", ".join("%.2e" % x for x in v), abs(v[2] - v[1]) < 0.05 * v[2], v)
    return shear, gold, run, grun


# ---------------------------------------------------------------------------
# PART 6: the field model against the exact master equations
# ---------------------------------------------------------------------------
def part_6():
    print("\n=== PART 6: the layer-potential model against the exact gravitons of sec. 13.13 ===", flush=True)
    spec = importlib.util.spec_from_file_location("wt", os.path.join(HERE, "gowdy_waves_along_torus.py"))
    wt = importlib.util.module_from_spec(spec); spec.loader.exec_module(wt)
    with contextlib.redirect_stdout(io.StringIO()):
        R1, hg, cs_ = wt.part_1(); wt.part_2(R1, hg, cs_)
    worst, rows = 0.0, []
    for kv in (2 * math.pi, 4 * math.pi):
        for qv in (0.5, 1.5):
            for tv in (1.0, 3.0, 10.0):
                model = qv * qv + kv * kv * tv ** -1.5 + 1 / (4 * tv * tv)
                for sec in ("even", "odd"):
                    a, b, *_ = wt.master_coeffs(tv, qv, kv, sec)
                    e = 1e-5
                    ad = (wt.master_coeffs(tv + e, qv, kv, sec)[0] - wt.master_coeffs(tv - e, qv, kv, sec)[0]) / (2 * e)
                    om2 = (b - a * a / 4 - ad / 2).real
                    rel = abs(om2 - model) / om2
                    worst = max(worst, rel); rows.append((kv, qv, tv, sec, om2, model))
    RESULTS["model_vs_exact"] = rows
    check("WG12 the field model used in parts 4-5 (each graviton obeys the k = 0 Gowdy operator plus the layer potential "
          "K^2 t^{-3/2}) matches the exact gravitons of sec. 13.13 on the uniform stack: frequencies agree to %.1f%% "
          "for waves 2 pi and 4 pi along the torus. On the twisted (shear, stretch) layers it is the frozen-layer "
          "approximation: the layer shape follows the glue and its back-reaction is left out" % (100 * worst),
          worst < 0.05, worst)


def figure(Bs, sc, cs, orbits, shear, gold, run, grun):
    fig, ax = plt.subplots(2, 2, figsize=(15, 11))
    a = ax[0, 0]
    a.plot(Bs, sc, "o-", color="#c0392b", label="sine (up-down) wave: made by B")
    a.plot(Bs, cs, "s-", color="#1f6fb2", label="cosine wave: the round torus itself")
    a.axvline(0.55, color="#888888", ls=":", label="your B = 0.55")
    a.axhline(0, color="k", lw=0.5)
    a.set_xlabel("B"); a.set_ylabel("first meridian wave of the layer (ln of conformal factor)")
    a.set_title("your B is the size of the up-down wave along the torus", fontsize=11)
    a.legend(fontsize=8)
    a = ax[0, 1]
    tv = 4.0; s = tv ** -1.5
    xx = np.linspace(-14, 14, 800)
    for d, c in ((0, "#8e44ad"), (1, "#2a9d4b"), (2, "#e67e22")):
        V = s * K2_shear(xx, 1, d, 1)
        a.plot(xx, V, color=c, lw=1, label="wave (1, %d): centre theta_0 = 2 pi·%d" % (d, d))
    x, w, v = grid_levels(lambda x: s * K2_shear(x, 1, 0, 1), 30, N=3000, k=5)
    for j in range(5):
        a.plot(x, w[j] + 0.6 * v[:, j], color="#8e44ad", lw=0.8)
        a.axhline(w[j], color="#8e44ad", lw=0.3, ls="--")
    a.set_xlim(-14, 14); a.set_ylim(0, w[4] + 2)
    a.set_xlabel("theta (along the stack, one trip = 2 pi)"); a.set_ylabel("level")
    a.set_title("shear: waves along the torus fall into Landau levels\n(spacing 2m|p| t^(-3/4), m|p| copies)", fontsize=11)
    a.legend(fontsize=7, loc="upper right")
    a = ax[1, 0]
    s = T1 ** -1.5
    for Q, c in ((1, "#1f6fb2"), (4, "#2a9d4b"), (5, "#c0392b")):
        if Q not in orbits:
            continue
        p, d = orbits[Q][0]; t0 = theta0_gold(p, d)
        xx = np.linspace(-30, 30, 800)
        a.plot(xx, s * K2_gold(xx + t0, p, d), color=c, lw=1, label="golden norm |Q| = %d" % Q)
        x, w, v = grid_levels(lambda x: s * K2_gold(x + t0, p, d), 40, N=3000, k=4)
        for j in range(4):
            a.axhline(w[j], color=c, lw=0.5, ls="--")
    a.set_ylim(0, 25); a.set_xlim(-30, 30)
    a.set_xlabel("theta (relative to the orbit's centre)"); a.set_ylabel("layer potential / levels (t = 10)")
    a.set_title("golden stretch: cosh-shaped trap, levels set by the golden norm alone", fontsize=11)
    a.legend(fontsize=8)
    a = ax[1, 1]
    a.semilogy(list(shear), [shear[p][0] for p in shear], "o-", color="#8e44ad", label="shear m = 1, one orbit of winding p")
    a.semilogy(list(gold), [gold[Q][0] for Q in gold], "s-", color="#1f6fb2", label="golden stretch, one orbit of norm |Q|")
    a.set_xlabel("|p| or |Q|"); a.set_ylabel("sum |beta|^2 per orbit (30 levels)")
    a.set_title("unitary; shorter waves along the torus are created far less", fontsize=11)
    a.legend(fontsize=8)
    fig.suptitle("Waves along each torus, part 2: your B, and trapped waves in the shear and stretch stacks", fontsize=13)
    fig.tight_layout(rect=(0, 0.03, 1, 0.95))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "WG1_waves_glues.png"), dpi=120); plt.close(fig)
    print("   wrote WG1 png")


if __name__ == "__main__":
    Bs, sc, cs = part_1()
    part_2()
    part_3()
    orbits = part_4()
    shear, gold, run, grun = part_5(orbits)
    part_6()
    figure(Bs, sc, cs, orbits, shear, gold, run, grun)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "waves_glues_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=1, default=str)
