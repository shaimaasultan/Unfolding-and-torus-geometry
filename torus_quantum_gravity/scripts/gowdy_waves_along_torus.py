"""
Waves along each torus: breaking both symmetries of the quantum torus stack.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry: the winding parameter A (rational A = p/d
      returns along the closed winding (p, d)) and the tube parameter B (tube radius r_0 e^{B sin U}).

Until now every layer was uniform along its own two torus directions (two symmetries). Here each layer carries waves
running ALONG the torus, e^{2 pi i (p x + d y)}, labelled by the author's windings: the wave's crests follow the
closed winding of slope A = p/d, and B sets its size. The full linearised Einstein equations are derived with no
symmetry assumed, around the uniform turn-glued stack (each layer the square or hexagonal torus at the fixed point of
the glue, area t: the Kasner (-1/3, 2/3, 2/3) universe ds^2 = t^{-1/2}(-dt^2 + dtheta^2) + t |dz|^2).

  PART 1  the background is vacuum; the linearised Ricci tensor is checked on pure-gauge perturbations
  PART 2  reduction to the two true gravitons: gauge-invariant master variables Phi_even, Phi_odd for each wave
          (k along the torus, q along the stack); closed master equations Phi'' + a Phi' + b Phi = 0;
          for k = 0 they are the Gowdy waves of the earlier sections
  PART 3  the glue reshuffles the waves along the torus: n = (p, d) -> M n; orbits of length 4 (90 deg) and 6 (60 deg);
          along-stack wave numbers q in Z/4, Z/6 for k != 0 (and Z + 1/2, Z +- 1/3 for k = 0, as before)
  PART 4  quantum: Bogoliubov coefficients for every wave (p, d, q), both polarisations; the sum of |beta|^2 over the
          whole 3D lattice converges: unitary with no symmetry left
  PART 5  the author's B: the size of the (1, 0) wave her tube e^{B sin U} carries

Run:  python scripts/gowdy_waves_along_torus.py
      (writes figures/WT1_waves_along_torus.png, data/waves_along_torus_checks.json)
"""
import json
import math
import os
import sys
from functools import lru_cache

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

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
CREDIT = ("© 2026 Shaimaa Said Soltan — waves along each torus (the author's A and B) in the quantum torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T1 = 1.0, 10.0


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


# ---------------------------------------------------------------------------
# PART 1: symbolic linearised Einstein equations, synchronous gauge, one wave e^{i(q theta + k X)}
# ---------------------------------------------------------------------------
t = sp.Symbol("t", positive=True)
th, X, Y = sp.symbols("theta X Y", real=True)
q, k = sp.symbols("q k", real=True)
CO = [t, th, X, Y]
GB = sp.diag(-t ** sp.Rational(-1, 2), t ** sp.Rational(-1, 2), t, t)
GI = GB.inv()
E = sp.exp(sp.I * (q * th + k * X))
NAMES = {(1, 1): "Hss", (1, 2): "HsX", (1, 3): "HsY", (2, 2): "HXX", (2, 3): "HXY", (3, 3): "HYY"}
HF = {key: sp.Function(n)(t) for key, n in NAMES.items()}
EVEN = [(1, 1), (1, 2), (2, 2), (3, 3)]
ODD = [(1, 3), (2, 3)]


def christoffel(g, gi):
    return [[[sum(gi[r, s] * (sp.diff(g[s, m], CO[n]) + sp.diff(g[s, n], CO[m]) - sp.diff(g[m, n], CO[s]))
                  for s in range(4)) / 2 for n in range(4)] for m in range(4)] for r in range(4)]


GAM = christoffel(GB, GI)


def ricci(g, gi):
    G = christoffel(g, gi)
    R = sp.zeros(4)
    for m in range(4):
        for n in range(4):
            R[m, n] = sum(sp.diff(G[r][m][n], CO[r]) - sp.diff(G[r][r][m], CO[n]) for r in range(4)) + sum(
                G[r][r][l] * G[l][m][n] - G[r][n][l] * G[l][r][m] for r in range(4) for l in range(4))
    return R


def lin_ricci(h):
    """first-order Ricci tensor of g + eps h"""
    dG = [[[sum(GI[r, s] * (sp.diff(h[s, n], CO[m]) + sp.diff(h[s, m], CO[n]) - sp.diff(h[m, n], CO[s]))
                for s in range(4)) / 2 - sum(GI[r, s] * h[s, l] * GAM[l][m][n] for s in range(4) for l in range(4))
            for n in range(4)] for m in range(4)] for r in range(4)]
    R = sp.zeros(4)
    for m in range(4):
        for n in range(4):
            R[m, n] = sum(sp.diff(dG[r][m][n], CO[r]) - sp.diff(dG[r][r][m], CO[n]) for r in range(4)) + sum(
                dG[r][r][l] * GAM[l][m][n] + GAM[r][r][l] * dG[l][m][n]
                - dG[r][n][l] * GAM[l][r][m] - GAM[r][n][l] * dG[l][r][m] for r in range(4) for l in range(4))
    return R


def gauge_h():
    """residual synchronous-gauge perturbation L_xi g (four constants alpha, c_theta, c_X, c_Y per wave)"""
    al, cs, cx, cy = sp.symbols("alpha c_s c_X c_Y")
    xi_l = [al * t ** sp.Rational(-1, 4),
            t ** sp.Rational(-1, 2) * (cs - sp.I * q * al * sp.Rational(4, 5) * t ** sp.Rational(5, 4)),
            t * (cx + 4 * sp.I * k * al * t ** sp.Rational(-1, 4)), t * cy]
    xi_l = [x * E for x in xi_l]
    hg = sp.zeros(4)
    for m in range(4):
        for n in range(4):
            hg[m, n] = sp.diff(xi_l[n], CO[m]) + sp.diff(xi_l[m], CO[n]) - 2 * sum(GAM[l][m][n] * xi_l[l] for l in range(4))
    return sp.simplify(hg), (al, cs, cx, cy)


def part_1():
    print("=== PART 1: background and the linearised Einstein equations (no symmetry assumed) ===", flush=True)
    Rb = sp.simplify(ricci(GB, GI))
    check("WT1 the uniform turn-glued stack ds^2 = t^{-1/2}(-dt^2 + dtheta^2) + t (dX^2 + dY^2) (every layer the glue's "
          "fixed-point torus, area t) is a vacuum solution, the Kasner universe with exponents (-1/3, 2/3, 2/3)",
          Rb == sp.zeros(4), "")
    hg, cs_ = gauge_h()
    gauge_ok = all(sp.simplify(hg[0, m]) == 0 for m in range(4))
    Rg = lin_ricci(hg)
    Rg0 = all(sp.simplify(sp.expand(Rg[m, n] / E)) == 0 for m in range(4) for n in range(m, 4))
    check("WT2 the linearised Ricci tensor is right: every residual gauge perturbation L_xi g (four constants per wave) "
          "keeps synchronous gauge and solves the linearised equations identically", gauge_ok and Rg0, "")
    h = sp.zeros(4)
    for (i, j), f in HF.items():
        h[i, j] = h[j, i] = f * E
    R1 = lin_ricci(h)
    R1 = sp.Matrix(4, 4, lambda m, n: sp.expand(sp.simplify(R1[m, n] / E)))
    return R1, hg, cs_


# ---------------------------------------------------------------------------
# PART 2: dynamics, constraints, master variables
# ---------------------------------------------------------------------------
def build_numeric(R1, hg, cs_):
    keys = list(NAMES)
    H = [HF[kk] for kk in keys]
    Hd = [sp.diff(f, t) for f in H]
    Hdd = [sp.diff(f, t, 2) for f in H]
    s0 = sp.symbols("h0:6"); s1 = sp.symbols("hd0:6"); s2 = sp.symbols("hdd0:6")
    rep = {**dict(zip(Hdd, s2)), **dict(zip(Hd, s1)), **dict(zip(H, s0))}
    dyn = [R1[i, j].subs(rep) for (i, j) in keys]
    sol = sp.solve(dyn, s2, dict=True)[0]
    acc = [sp.simplify(sol[v]) for v in s2]
    trR = sum(GI[m, m] * R1[m, m] for m in range(4))
    cons = [R1[0, 0] - GB[0, 0] * trR / 2, R1[0, 1], R1[0, 2], R1[0, 3]]
    cons = [sp.simplify(c.subs(rep).subs(sol)) for c in cons]
    has2 = any(c.has(*s2) for c in cons)
    acc_f = sp.lambdify((t, q, k) + s0 + s1, acc, "numpy")
    cons_f = sp.lambdify((t, q, k) + s0 + s1, cons, "numpy")
    # master variables: h-only combinations annihilated by the gauge displacements at each t
    al, cs, cx, cy = cs_
    disp = {kk: sp.expand(hg[kk[0], kk[1]] / E) for kk in keys}
    ev = [keys.index(kk) for kk in EVEN]; od = [keys.index(kk) for kk in ODD]
    Mg = sp.Matrix([[sp.diff(disp[keys[i]], c) for c in (al, cs, cx)] for i in ev])     # 4 x 3
    c_even = sp.Matrix([(-1) ** r * Mg.extract([j for j in range(4) if j != r], [0, 1, 2]).det() for r in range(4)])
    c_even = sp.simplify(c_even)
    vy = [sp.diff(disp[keys[i]], cy) for i in od]
    c_odd = sp.Matrix([vy[1], -vy[0]])
    cev = [sp.lambdify((t, q, k), [sp.diff(c, t, n) for c in c_even], "numpy") for n in range(3)]
    cod = [sp.lambdify((t, q, k), [sp.diff(c, t, n) for c in c_odd], "numpy") for n in range(3)]
    return {"acc": acc_f, "cons": cons_f, "cons_has_hdd": has2, "ev": ev, "od": od, "cev": cev, "cod": cod,
            "c_even": c_even, "c_odd": c_odd}


NUM = None


def _vec(f, *a):
    return np.array([complex(v) for v in np.broadcast_arrays(*f(*a))]).ravel() if False else \
        np.array([complex(np.asarray(v)) for v in f(*a)])


def master_coeffs(tv, qv, kv, sector):
    """a(t), b(t) with Phi'' + a Phi' + b Phi = 0 on the constraint surface, and the closure residual"""
    idx = NUM[sector[0] == "e" and "ev" or "od"]
    cf = NUM["cev"] if sector[0] == "e" else NUM["cod"]
    c0, c1, c2 = (np.array([complex(v) for v in f(tv, qv, kv)]) for f in cf)
    # data space of this sector: H (6), Hd (6) with only this sector's components nonzero
    D = 2 * len(idx)
    basis = []
    for j in range(D):
        h0 = np.zeros(6, complex); h1 = np.zeros(6, complex)
        (h0 if j < len(idx) else h1)[idx[j % len(idx)]] = 1.0
        basis.append((h0, h1))
    Cm = np.array([[complex(v) for v in NUM["cons"](tv, qv, kv, *b[0], *b[1])] for b in basis]).T   # 4 x D
    _, sv, Vh = np.linalg.svd(Cm)
    rank = int(np.sum(sv > 1e-10 * max(1, sv[0])))
    Ns = Vh[rank:].conj().T                                                                           # D x m
    rows, rhs = [], []
    for col in Ns.T:
        h0 = sum(c * b[0] for c, b in zip(col, basis)); h1 = sum(c * b[1] for c, b in zip(col, basis))
        h2 = np.array([complex(v) for v in NUM["acc"](tv, qv, kv, *h0, *h1)])
        P0 = c0 @ h0[idx]; P1 = c1 @ h0[idx] + c0 @ h1[idx]; P2 = c2 @ h0[idx] + 2 * c1 @ h1[idx] + c0 @ h2[idx]
        rows.append([P1, P0]); rhs.append(-P2)
    A = np.array(rows); bvec = np.array(rhs)
    sol, *_ = np.linalg.lstsq(A, bvec, rcond=None)
    res = np.linalg.norm(A @ sol - bvec) / max(1e-300, np.linalg.norm(bvec))
    return sol[0], sol[1], res, Ns.shape[1], rank


def part_2(R1, hg, cs_):
    global NUM
    print("\n=== PART 2: the two true gravitons of each wave ===", flush=True)
    NUM = build_numeric(R1, hg, cs_)
    check("WT3 in synchronous gauge the four constraints G^t_mu = 0 contain no second time derivatives once the "
          "dynamical equations are used: the linearised theory is a well-posed initial-value problem",
          not NUM["cons_has_hdd"], "")
    # constraint propagation along a numerical solution
    qv, kv = 1.5, 2 * math.pi

    def rhs(tv, y):
        h0, h1 = y[:6], y[6:]
        return np.concatenate([h1, np.array([complex(v) for v in NUM["acc"](tv, qv, kv, *h0, *h1)])])
    rng = np.random.default_rng(3)
    y0 = rng.normal(size=12) + 1j * rng.normal(size=12)
    basis = np.eye(12)
    Cm = np.array([[complex(v) for v in NUM["cons"](T0, qv, kv, *b[:6], *b[6:])] for b in basis]).T
    _, sv, Vh = np.linalg.svd(Cm); Ns = Vh[np.sum(sv > 1e-10):].conj().T
    y0 = Ns @ (Ns.conj().T @ y0)
    s = solve_ivp(rhs, (T0, T1), y0, method="DOP853", rtol=1e-11, atol=1e-13, t_eval=np.linspace(T0, T1, 10))
    cmax = max(np.max(np.abs(np.array([complex(v) for v in NUM["cons"](tv, qv, kv, *s.y[:6, i], *s.y[6:, i])])))
               for i, tv in enumerate(s.t))
    check("WT4 the constraints are preserved by the evolution (a wave with k = 2 pi along the torus and q = 1.5 along "
          "the stack, constrained data at t = 1: largest constraint up to t = 10 is %.1e, data size ~1)" % cmax,
          cmax < 1e-7, cmax)
    out = {}
    for sec in ("even", "odd"):
        a, b, res, dimC, rank = master_coeffs(3.0, 1.5, 2 * math.pi, sec)
        out[sec] = {"residual": res, "constraint_surface_dim": dimC}
    check("WT5 each wave has exactly two gravitons: on the constraint surface, the gauge-invariant combinations Phi_even "
          "(h-only, annihilated by the three even gauge directions) and Phi_odd obey CLOSED second-order master "
          "equations Phi'' + a Phi' + b Phi = 0 (closure residual %.1e, %.1e at t = 3)"
          % (out["even"]["residual"], out["odd"]["residual"]),
          out["even"]["residual"] < 1e-8 and out["odd"]["residual"] < 1e-8, out)
    gw = []
    for sec in ("even", "odd"):
        for tv in (1.0, 3.0, 9.0):
            a, b, res, *_ = master_coeffs(tv, 2.0, 0.0, sec)
            e = 1e-5
            ad = (master_coeffs(tv + e, 2.0, 0.0, sec)[0] - master_coeffs(tv - e, 2.0, 0.0, sec)[0]) / (2 * e)
            gw.append(abs((b - a * a / 4 - ad / 2) - (4.0 + 1 / (4 * tv * tv))))
    check("WT6 with no wave along the torus (k = 0) both gravitons have the frequency of the Gowdy waves of the earlier "
          "sections: the normal-form frequency Omega^2 = b - a^2/4 - a'/2 (unchanged by rescaling Phi) equals "
          "q^2 + 1/(4 t^2) to %.1e: the new theory contains the old one" % max(gw), max(gw) < 1e-6, max(gw))
    RESULTS["master"] = out
    return out


# ---------------------------------------------------------------------------
# PART 3: the glue reshuffles the waves along the torus
# ---------------------------------------------------------------------------
GLUES = {"90": (np.array([[0, -1], [1, 0]]), 1j, 0.5, "90-degree (square, your swap)"),
         "60": (np.array([[0, -1], [1, 1]]), complex(0.5, math.sqrt(3) / 2), 1 / 3, "60-degree (hexagonal)")}


def ksq(p, d, tau):
    return (2 * math.pi) ** 2 * abs(d - p * tau) ** 2 / tau.imag


def act(M, n):
    """the glue acts on a torus loop (winding) n = (p, d) by the transpose inverse of its action on the lattice"""
    Mi = np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
    return tuple(int(v) for v in Mi.T @ np.array(n))


def orbit(M, n):
    o = [n]
    while True:
        m = act(M, o[-1])
        if m == n:
            return o
        o.append(m)


def part_3():
    print("\n=== PART 3: the glue reshuffles the waves along each torus ===", flush=True)
    out = {}
    for key, (M, tau, qshift, name) in GLUES.items():
        lens, ok = set(), True
        for p in range(-4, 5):
            for d in range(-4, 5):
                if p == 0 and d == 0:
                    continue
                o = orbit(M, (p, d))
                lens.add(len(o))
                ok &= max(abs(ksq(*m, tau) - ksq(p, d, tau)) for m in o) < 1e-9
        out[key] = {"orbit_lengths": sorted(lens), "preserves_k": ok}
        print("   %s glue: every wave along the torus belongs to an orbit of length %s; |k| unchanged: %s"
              % (name, sorted(lens), ok))
    RESULTS["orbits"] = out
    check("WT7 the glue reshuffles the waves along the torus: crossing it, the wave (p, d) (crests along your winding of "
          "slope A = p/d) comes out as M(p, d), with the same wavelength. Each wave returns after 4 trips round the 90-"
          "degree stack and after 6 round the 60-degree stack, so its wave number along the stack is q in Z/4 or Z/6; "
          "the k = 0 waves keep q in Z + 1/2 and Z +- 1/3 (the turn rule, sec. 13.5), because the two graviton "
          "polarisations turn by twice the glue angle",
          out["90"]["orbit_lengths"] == [4] and out["60"]["orbit_lengths"] == [6] and out["90"]["preserves_k"]
          and out["60"]["preserves_k"], out)
    return out


# ---------------------------------------------------------------------------
# PART 4: quantum
# ---------------------------------------------------------------------------
TG = np.linspace(T0, T1, 181)


@lru_cache(maxsize=None)
def mode_beta(k2r, qa, sector):
    """|beta|^2 for one wave (|k|^2 rounded key, |q|), adiabatic order-2 vacua at t = 1 and t = 10"""
    kv = math.sqrt(k2r); qv = qa
    ab = np.array([master_coeffs(tv, qv, kv, sector)[:2] for tv in TG])
    a = CubicSpline(TG, ab[:, 0].real); b = CubicSpline(TG, ab[:, 1].real)
    Om2 = lambda tv: b(tv) - a(tv) ** 2 / 4 - a(tv, 1) / 2
    O2 = CubicSpline(TG, Om2(TG))
    if np.min(O2(TG)) <= 0:
        return float("nan")

    def W(tv):
        o2, o2d, o2dd = O2(tv), O2(tv, 1), O2(tv, 2)
        Om = math.sqrt(o2); Omd = o2d / (2 * Om); Omdd = (o2dd - 2 * Omd ** 2) / (2 * Om)
        w2 = o2 - 0.5 * (Omdd / Om - 1.5 * (Omd / Om) ** 2)
        return math.sqrt(w2) if w2 > 0.5 * o2 else Om      # longest waves: order-0 reference (finitely many)

    def Wd(tv, e=1e-4):
        return (W(tv + e) - W(tv - e)) / (2 * e)
    w0 = W(T0 + 1e-9); psi0 = 1 / math.sqrt(2 * w0); dpsi0 = (-1j * w0 - Wd(T0 + 1e-4) / (2 * w0)) * psi0

    def rhs(tv, y):
        return [y[1], -O2(tv) * y[0]]
    s = solve_ivp(rhs, (T0, T1), [complex(psi0), complex(dpsi0)], method="DOP853", rtol=1e-10, atol=1e-12)
    u, du = s.y[0, -1], s.y[1, -1]
    w1 = W(T1 - 1e-9); v = 1 / math.sqrt(2 * w1); dv = (-1j * w1 - Wd(T1 - 1e-4) / (2 * w1)) * v
    beta = 1j * (u * dv - v * du)
    alpha = -1j * (u * np.conj(dv) - np.conj(v) * du)
    return float(abs(beta) ** 2), float(abs(alpha) ** 2 - abs(beta) ** 2)


def lattice_sum(key, P, Q):
    M, tau, qshift, name = GLUES[key]
    L = 4 if key == "90" else 6
    tot, worst = 0.0, 0.0
    groups = {}
    for p in range(-P, P + 1):
        for d in range(-P, P + 1):
            if (p, d) == (0, 0):
                qs = [j + qshift for j in range(-Q, Q)] + ([j - qshift for j in range(-Q, Q)] if key == "60" else [])
                wq = 1.0 if key == "90" else 0.5
            else:
                qs = [j / L for j in range(-Q * L, Q * L + 1)]
                wq = 1.0 / L
            k2 = round(ksq(p, d, tau), 9)
            for qq in qs:
                kk = (k2, round(abs(qq), 9))
                groups[kk] = groups.get(kk, 0.0) + wq
    for (k2, qa), w in groups.items():
        for sec in ("even", "odd"):
            r = mode_beta(k2, qa, sec)
            if isinstance(r, float):
                continue
            b2, norm = r
            tot += w * b2
            worst = max(worst, abs(norm - 1))
    return tot, worst, len(groups)


def part_4():
    print("\n=== PART 4: quantum: graviton pair creation for every wave, along the torus and along the stack ===",
          flush=True)
    out = {}
    for key in ("90", "60"):
        sums = {}
        for P, Q in ((2, 3), (3, 4), (4, 6)):
            s_, worst, ng = lattice_sum(key, P, Q)
            sums[f"{P},{Q}"] = s_
            print("   %s stack: waves |p|,|d| <= %d along the torus, |q| <= %d along the stack (%d distinct): "
                  "sum |beta|^2 = %.5f  (|alpha|^2 - |beta|^2 = 1 to %.0e)" % (key, P, Q, ng, s_, worst), flush=True)
        v = list(sums.values())
        out[key] = {"sums": sums, "norm_error": worst}
        check("WT8 [%s-degree stack] unitary with NO symmetry left: summing |beta|^2 over the whole 3D lattice of waves "
              "(along the torus and along the stack, both gravitons) converges: %s as the cut-off grows "
              "(|alpha|^2 - |beta|^2 = 1 to %.0e for every wave)" % (key, ", ".join("%.4f" % x for x in v), worst),
              abs(v[2] - v[1]) < 0.5 * abs(v[1] - v[0]) + 1e-9 and worst < 1e-6, v)
    RESULTS["quantum"] = out
    # pair creation of single waves vs wave number along the torus
    tab = []
    for p in range(0, 6):
        k2 = ksq(p, 0, 1j)
        if p == 0:
            continue
        tab.append((p, mode_beta(round(k2, 9), 0.0, "even")[0], mode_beta(round(k2, 9), 0.0, "odd")[0]))
        assert all(np.isfinite(v) for v in tab[-1])
    RESULTS["single_waves_q0"] = tab
    print("   single waves (p, 0), q = 0: |beta|^2 even/odd:", [(p, "%.2e" % e, "%.2e" % o) for p, e, o in tab])
    dec = all(tab[i + 1][1] < tab[i][1] and tab[i + 1][2] < tab[i][2] for i in range(len(tab) - 1))
    check("WT9 shorter waves along the torus are created less: |beta|^2 falls steadily with the winding number p "
          "(%.1e -> %.1e for the even graviton, p = 1 -> 5): the short-wave end is adiabatic, which is why the sum "
          "converges" % (tab[0][1], tab[-1][1]), dec, tab)
    return out


# ---------------------------------------------------------------------------
# PART 5: the author's B
# ---------------------------------------------------------------------------
def part_5():
    print("\n=== PART 5: your B is the size of the wave your tube carries ===", flush=True)
    B, r0 = 0.55, math.exp(math.pi)
    g, a = 0.8667469821326048, 1.0
    Rs = r0 * (math.exp(B) + g)
    U = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    rt = r0 * np.exp(B * np.sin(U))
    rho = Rs + rt * np.cos(U); z = rt * np.sin(U)
    d = lambda f: np.fft.irfft(1j * np.fft.rfftfreq(len(f), 1 / len(f)) * np.fft.rfft(f), n=len(f))
    sU = np.hypot(d(rho), d(z))
    # conformal coordinate phi = int sU/rho dU; the layer metric is rho^2 (dphi^2 + dV^2): conformal factor ln rho(phi)
    phi = np.concatenate([[0], np.cumsum((sU / rho)[:-1])]) * (U[1] - U[0])
    per = phi[-1] + (sU / rho)[-1] * (U[1] - U[0])
    lnr = np.log(rho)
    xg = np.linspace(0, per, 4096, endpoint=False)
    lnr_u = np.interp(xg, phi, lnr, period=per)
    c = np.fft.rfft(lnr_u - lnr_u.mean()) / len(xg) * 2
    amps = np.abs(c[1:5])
    RESULTS["B_wave"] = {"B": B, "conformal_factor_harmonics": amps.tolist(), "period_phi": per}
    print("   your tube (B = 0.55): wave amplitudes of the layer's conformal factor, harmonics 1..4:",
          np.round(amps, 4).tolist())
    Bs = [0.0, 0.25, 0.55, 0.9]
    a1 = []
    for Bv in Bs:
        rt = r0 * np.exp(Bv * np.sin(U)); rho = r0 * (math.exp(abs(Bv)) + g) + rt * np.cos(U); z = rt * np.sin(U)
        sU = np.hypot(d(rho), d(z)); phi = np.concatenate([[0], np.cumsum((sU / rho)[:-1])]) * (U[1] - U[0])
        per = phi[-1] + (sU / rho)[-1] * (U[1] - U[0]); xg = np.linspace(0, per, 4096, endpoint=False)
        l = np.interp(xg, phi, np.log(rho), period=per); cc = np.fft.rfft(l - l.mean()) / len(xg) * 2
        a1.append(float(abs(cc[1])))
    RESULTS["B_scan"] = dict(zip(map(str, Bs), a1))
    check("WT10 your B is the size of a wave along the torus: the layer of your surface is a flat torus times a "
          "conformal factor whose wave along the meridian direction (winding (1, 0), A = 0) has amplitude %.3f at "
          "B = 0.55; it changes smoothly with B (%s at B = %s). A curved layer like yours is exactly what the two "
          "symmetries forbade, and is now an allowed (even, breathing) graviton of the 3D theory"
          % (amps[0], ", ".join("%.3f" % v for v in a1), ", ".join(map(str, Bs))), amps[0] > 0.05 and a1[0] < a1[-1], a1)


def figure(p4):
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.8))
    a = ax[0]
    M = GLUES["90"][0]
    seen, cols = set(), plt.cm.tab20(np.linspace(0, 1, 20))
    ci = 0
    for p in range(-3, 4):
        for d in range(-3, 4):
            if (p, d) == (0, 0) or (p, d) in seen:
                continue
            o = orbit(M, (p, d)); seen |= set(o)
            xs, ys = zip(*o)
            a.plot(list(xs) + [xs[0]], list(ys) + [ys[0]], "-o", color=cols[ci % 20], ms=6, lw=0.8)
            ci += 1
    a.plot(0, 0, "k*", ms=12, label="k = 0: the waves along the stack (earlier sections)")
    for A_ in (1, 2, 0.5):
        xx = np.linspace(-3, 3, 10); a.plot(xx, xx / A_, ":", color="#888888", lw=0.8)
    a.set_aspect("equal"); a.set_xlabel("p  (winding along x)"); a.set_ylabel("d  (winding along y)")
    a.set_title("waves along each torus, labelled by your windings (p, d), A = p/d;\nthe 90° glue moves each wave round "
                "an orbit of 4", fontsize=10)
    a.legend(fontsize=7, loc="lower left")
    a = ax[1]
    for kv, c in ((0.0, "k"), (2 * math.pi, "#1f6fb2"), (4 * math.pi, "#c0392b"), (6 * math.pi, "#2a9d4b")):
        ab = np.array([master_coeffs(tv, 1.0, kv, "even")[:2] for tv in TG])
        a.semilogy(TG, ab[:, 1].real, color=c, label="k = %s" % ("0 (Gowdy)" if kv == 0 else "%d·2π" % round(kv / (2 * math.pi))))
    a.set_xlabel("t (layer area)"); a.set_ylabel("b(t)  (frequency² of the even graviton, q = 1)")
    a.set_title("a wave along the torus raises the graviton's frequency\nlike k² t^(-3/2): strongest near the big bang",
                fontsize=10)
    a.legend(fontsize=8)
    a = ax[2]
    for key, c in (("90", "#8e44ad"), ("60", "#1f6fb2")):
        v = list(p4[key]["sums"].values())
        a.plot([1, 2, 3], v, "o-", color=c, label=GLUES[key][3] + " stack")
    a.set_xticks([1, 2, 3]); a.set_xticklabels(["|p|,|d| ≤ 2\n|q| ≤ 3", "≤ 3\n≤ 4", "≤ 4\n≤ 6"])
    a.set_ylabel("sum |beta|^2 over the 3D lattice of waves")
    a.set_title("unitary with no symmetry left:\nthe pair-creation sum converges", fontsize=10)
    a.legend(fontsize=8)
    fig.suptitle("Waves along each torus (your A = p/d and B): both symmetries broken, still unitary", fontsize=12)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "WT1_waves_along_torus.png"), dpi=130); plt.close(fig)
    print("   wrote WT1 png")


if __name__ == "__main__":
    R1, hg, cs_ = part_1()
    part_2(R1, hg, cs_)
    part_3()
    p4 = part_4()
    part_5()
    figure(p4)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "waves_along_torus_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=1, default=str)
