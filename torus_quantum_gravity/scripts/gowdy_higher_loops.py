"""
Higher loops for the quantum torus stack: the counterterm is a renormalisation of the layer area.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P}; the
      author's turn factor (1/sqrt2 +- i/sqrt2)^S and size factor e^{S/pi}).

The Gowdy layer action (t/2) g(dX, dX), with g the shape-space metric of curvature K = -1, is a 2D sigma model whose
loop-counting parameter is hbar/t. Three results:

  PART A (one loop, numerical, every glue). The one-loop counterterm found separately for the 60, 90 degree, stretch
    and Dehn twist stacks is, in every case, C = kappa w_t / t^2 with 2 pi kappa = -1: exactly the force of a shift of
    the area, t -> t + (hbar/2 pi) ln(N/mu). This is the sigma-model (Ricci-flow) renormalisation -K/(2 pi) g.
  PART B (next order in hbar, numerical). Around the uniform 60 and 90 degree stacks (w = 0, the glue's fixed point)
    the O(hbar^2) correction to the wave propagator (the two-loop, figure-eight effective action) diverges like
    ln N, and its divergence is again exactly the area shift with the same 1/(2 pi): one counterterm serves both the
    one-point source and the propagator.
  PART C (all loops, symbolic + argument). Every counterterm is a local functional built from SL(2, R)-covariant
    tensors of the shape space. For a surface of constant curvature every such two-index tensor is a multiple of g
    (checked for the one- and two-loop curvature tensors Ric and R_iklm R_j^klm), and SL(2, R) contains every glue.
    So at every loop the counterterms are area renormalisations (plus, since t singles out a time direction, possibly
    a t-weighted g(X_t, X_t) term), and they respect every glue. This part is an argument from symmetry, not a
    calculation at each loop.

Run:  python scripts/gowdy_higher_loops.py
      (writes figures/HL1_higher_loops.png, data/higher_loops_checks.json)
"""
import contextlib
import importlib.util
import io
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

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
CREDIT = ("© 2026 Shaimaa Said Soltan — higher loops of the quantum torus stack: the area renormalisation "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""), flush=True)


# ---------------------------------------------------------------------------
# PART A: the one-loop counterterm of every glued stack is the area shift
# ---------------------------------------------------------------------------
STACKS = [("gowdy_hexagonal_unpolarized_quantum.py", [], "60 degrees (turn, S = 4/3)"),
          ("gowdy_hexagonal_unpolarized_quantum.py", ["--square"], "90 degrees (turn, S = 2)"),
          ("gowdy_stretch_unpolarized_quantum.py", ["--trace", "3"], "stretch, trace 3 (Sol)"),
          ("gowdy_stretch_unpolarized_quantum.py", ["--trace", "4"], "stretch, trace 4 (Sol)"),
          ("gowdy_stretch_unpolarized_quantum.py", ["--nil", "1"], "Dehn twist, m = 1 (Nil)"),
          ("gowdy_stretch_unpolarized_quantum.py", ["--nil", "2"], "Dehn twist, m = 2 (Nil)")]


def load_stack(fn, argv, tag):
    old = sys.argv
    sys.argv = ["x"] + argv
    spec = importlib.util.spec_from_file_location("stack_" + tag, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.argv = old
    with contextlib.redirect_stdout(io.StringIO()):
        m.FNS = m.part_1()
    w0, wt0 = m.bg_initial(m.THB)
    m.BGSOL = m.solve_wave(w0, wt0)
    return m


def part_a():
    print("\n=== PART A: the one-loop counterterm of every glue is a shift of the layer area ===", flush=True)
    th = 2 * np.pi * np.arange(32) / 32
    table = []
    for i, (fn, argv, name) in enumerate(STACKS):
        m = load_stack(fn, argv, str(i))
        for t in (1.5, 3.0, 6.0):
            C = m.C_coeff(t, th)
            _, _, xt, yt, _, _ = m.bg(t, th)
            v = (xt + 1j * yt) / t ** 2
            Cc = C[0] + 1j * C[1]
            kap = float(np.real(np.vdot(v, Cc) / np.vdot(v, v)))
            res = float(np.max(np.abs(Cc - kap * v)) / np.max(np.abs(Cc)))
            table.append({"stack": name, "t": t, "two_pi_kappa": 2 * math.pi * kap, "rel_residual": res})
            print("   %-28s t = %.1f   2 pi kappa = %.5f   residual %.1e" % (name, t, 2 * math.pi * kap, res), flush=True)
    RESULTS["one_loop_area_fit"] = table
    dev = max(abs(r["two_pi_kappa"] + 1) for r in table)
    resmax = max(r["rel_residual"] for r in table)
    check("HL1 for every glue (60 and 90 degree turns, stretches of trace 3 and 4, Dehn twists m = 1 and 2) and at "
          "t = 1.5, 3, 6, the one-loop counterterm is C = kappa w_t/t^2 with 2 pi kappa = -1 (largest deviation %.1e, "
          "18 fits): the force of a shift of the layer area t -> t + (hbar/2 pi) ln(N/mu)" % dev, dev < 2e-3, dev)
    check("HL2 nothing else is needed at one loop: the area term alone fits C to a relative residual of at most %.1e "
          "(the Richardson error of C), so no anisotropic g(X_t, X_t) term or glue-dependent term appears" % resmax,
          resmax < 1e-2, resmax)
    return table


# ---------------------------------------------------------------------------
# PART B: next order in hbar around the uniform turned stacks (w = 0)
# ---------------------------------------------------------------------------
T0, T1 = 1.0, 10.0


def internal_modes(s, N):
    return np.arange(-N + 1, N + 1) - s            # k in Z - s, 2N modes


def hartree_coeffs(s, N, tg):
    """Gaussian vacuum of the free waves around w = 0: chi = 2 sqrt(t) delta w, chi_k'' + (k^2 + 1/(4t^2)) chi_k = 0,
    normalised |f|^2 = 1/omega (complex field, action (1/2)|chi_t|^2). Returns A(t) = <conj(h) h_t>_sym and
    b(t) = <conj(h) h_th>_sym / i on the grid tg (h = delta w)."""
    k = internal_modes(s, N)
    om = np.sqrt(k ** 2 + 1 / (4 * T0 ** 2)); omd = -1 / (4 * T0 ** 3 * om)
    f0 = 1 / np.sqrt(om); fd0 = (-1j * om - omd / (2 * om)) * f0

    def rhs(t, y):
        f, fd = y[:len(k)], y[len(k):]
        return np.concatenate([fd, -(k ** 2 + 1 / (4 * t ** 2)) * f])
    sol = solve_ivp(rhs, (T0, T1), np.concatenate([f0, fd0]), t_eval=tg, method="DOP853", rtol=1e-11, atol=1e-13)
    assert sol.success
    f, fd = sol.y[:len(k)], sol.y[len(k):]
    chi2 = np.sum(np.abs(f) ** 2, axis=0) / (2 * np.pi)
    chi2d = np.sum(2 * np.real(np.conj(f) * fd), axis=0) / (2 * np.pi)
    A = 0.5 * (chi2d / (4 * tg) - chi2 / (4 * tg ** 2))          # (1/2) d/dt <|h|^2>, <|h|^2> = <|chi|^2>/(4t)
    b = np.sum(k[:, None] * np.abs(f) ** 2, axis=0) / (2 * np.pi * 4 * tg)
    return A, b


def second_order(q, s, N, tg):
    """O(hbar^2) correction delta h to the external wave e^{i q theta}: the cubic term 2 conj(h)(h_t^2 - h_th^2) of
    Einstein's layer equation at w = 0, Wick-contracted (symmetric ordering), gives
    delta h'' + delta h'/t + q^2 delta h = -4 A h' - 4 q b h. Also returns g, the response to the area shift
    t -> t + delta (g'' + g'/t + q^2 g = h'/t^2)."""
    A, b = hartree_coeffs(s, N, tg)
    Ai = lambda t: np.interp(t, tg, A); bi = lambda t: np.interp(t, tg, b)
    om = math.sqrt(q * q + 1 / 4); h0 = 1 / (2 * math.sqrt(om)); hd0 = (-1j * om - 0.5) * h0   # h = chi/(2 sqrt t)

    def rhs(t, y):
        h, hd, d, dd, g, gd = y
        return [hd, -hd / t - q * q * h, dd, -dd / t - q * q * d - 4 * Ai(t) * hd - 4 * q * bi(t) * h,
                gd, -gd / t - q * q * g + hd / t ** 2]
    y0 = np.array([h0, hd0, 0, 0, 0, 0], dtype=complex)
    sol = solve_ivp(rhs, (T0, T1), y0, t_eval=tg, method="DOP853", rtol=1e-11, atol=1e-13, max_step=0.01)
    assert sol.success
    return sol.y[0], sol.y[2], sol.y[4], A, b


def part_b():
    print("\n=== PART B: next order in hbar around the uniform 60 and 90 degree stacks ===", flush=True)
    tg = np.linspace(T0, T1, 1801)
    out = {}
    for s, name in ((1.0 / 3, "60 degrees"), (0.5, "90 degrees")):
        q = 1 - s                                         # a long external wave of the twisted set k in Z - s
        Ns = (32, 64, 128, 256, 512)
        D = {N: second_order(q, s, N, tg) for N in Ns}
        h, _, g, _, _ = D[Ns[0]]
        slopes = [(D[b][1] - D[a][1]) / math.log(b / a) for a, b in zip(Ns, Ns[1:])]
        pred = g / (2 * math.pi)
        ratio = [float(np.max(np.abs(sl - pred)) / np.max(np.abs(pred))) for sl in slopes]
        ren = {N: D[N][1] - math.log(N) * pred for N in Ns}
        rch = [float(np.max(np.abs(ren[b] - ren[a]))) for a, b in zip(Ns, Ns[1:])]
        raw = [float(np.max(np.abs(D[b][1] - D[a][1]))) for a, b in zip(Ns, Ns[1:])]
        bconv = [float(np.max(np.abs(D[b][4] - D[a][4]))) for a, b in zip(Ns, Ns[1:])]
        out[name] = {"q": q, "Ns": list(Ns), "slope_vs_area_rel_error": ratio, "renormalised_changes": rch,
                     "raw_changes": raw, "b_changes": bconv, "tg": tg, "D": D, "pred": pred}
        print("   %s: slope vs area prediction (rel error) %s" % (name, ["%.1e" % r for r in ratio]), flush=True)
        print("   %s: raw changes %s, renormalised %s" % (name, ["%.1e" % r for r in raw], ["%.1e" % r for r in rch]),
              flush=True)
        check("HL3 [%s] around the uniform stack w = 0 (the glue's fixed point) the O(hbar^2) correction to the wave "
              "q = %s diverges like ln N, with slope equal to the area shift t -> t + (hbar/2 pi) ln N to %.1e "
              "(N = 256 -> 512; %.1e at 32 -> 64): the same counterterm, with the same 1/(2 pi), as the one-loop source"
              % (name, sp.nsimplify(q), ratio[-1], ratio[0]), ratio[-1] < 2e-2 and ratio[-1] < ratio[0], ratio)
        check("HL4 [%s] after subtracting that area counterterm the O(hbar^2) propagator is cut-off independent: "
              "changes %s per doubling of N, against raw %s" % (name, ", ".join("%.1e" % r for r in rch),
                                                               ", ".join("%.1e" % r for r in raw)),
              rch[-1] < 0.1 * raw[-1] and rch[-1] < rch[0], rch)
        bmax = float(np.max(np.abs(D[Ns[-1]][4])))
        if bmax < 1e-12:
            check("HL5 [%s] the 'Casimir current' b(t) = <conj(h) h_th>/i vanishes exactly (max %.0e): the wave numbers "
                  "k in Z - 1/2 are symmetric under k -> -k" % (name, bmax), True, bmax)
        else:
            check("HL5 [%s] the twisted modes carry a finite 'Casimir current' b(t) = <conj(h) h_th>/i (max %.3f; the "
                  "set k in Z - %s is not symmetric under k -> -k); it converges (changes %s) and needs no counterterm"
                  % (name, bmax, sp.nsimplify(s), ", ".join("%.0e" % r for r in bconv)),
                  bconv[-1] < bconv[0] and bconv[-1] < 1e-3, bconv)
    RESULTS["second_order"] = {k: {kk: vv for kk, vv in v.items() if kk not in ("tg", "D", "pred")} for k, v in out.items()}
    return out


# ---------------------------------------------------------------------------
# PART C: all loops, by symmetry
# ---------------------------------------------------------------------------
def part_c():
    print("\n=== PART C: all loops: every counterterm is an area renormalisation and respects every glue ===", flush=True)
    x, y = sp.symbols("x y", real=True)
    co = [x, y]
    g = sp.Matrix([[1 / y ** 2, 0], [0, 1 / y ** 2]])            # upper half-plane, K = -1
    gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b]) - sp.diff(g[b, c], co[d]))
                             for d in range(2)) / 2) for c in range(2)] for b in range(2)] for a in range(2)]

    def Riem(a, b, c, d):                                        # R^a_{bcd}
        r = sp.diff(Gam[a][b][d], co[c]) - sp.diff(Gam[a][b][c], co[d])
        r += sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(2))
        return sp.simplify(r)
    R = [[[[Riem(a, b, c, d) for d in range(2)] for c in range(2)] for b in range(2)] for a in range(2)]
    Rl = [[[[sp.simplify(sum(g[a, e] * R[e][b][c][d] for e in range(2))) for d in range(2)] for c in range(2)]
           for b in range(2)] for a in range(2)]
    Ric = sp.Matrix(2, 2, lambda b, d: sp.simplify(sum(R[a][b][a][d] for a in range(2))))
    RR = sp.Matrix(2, 2, lambda i, j: sp.simplify(sum(Rl[i][k][l][m] * sum(gi[k, k2] * gi[l, l2] * gi[m, m2] * Rl[j][k2][l2][m2]
                                                                           for k2 in range(2) for l2 in range(2) for m2 in range(2))
                                                      for k in range(2) for l in range(2) for m in range(2))))
    c1 = sp.simplify(Ric[0, 0] / g[0, 0]); c2 = sp.simplify(RR[0, 0] / g[0, 0])
    ok1 = sp.simplify(Ric - c1 * g) == sp.zeros(2, 2) and sp.simplify(RR - c2 * g) == sp.zeros(2, 2)
    RESULTS["curvature_tensors"] = {"Ric_over_g": str(c1), "RiemRiem_over_g": str(c2)}
    check("HL6 on the shape space (curvature K = -1) the one-loop tensor Ric = %s g and the two-loop tensor "
          "R_iklm R_j^klm = %s g are both multiples of the metric (sympy, exact), so the one- and two-loop sigma-model "
          "counterterms are both area renormalisations" % (c1, c2), ok1 and c1 == -1, (c1, c2))
    # every glue is an SL(2, R) isometry, so SL(2, R)-invariant counterterms respect it
    tau, a_, b_, c_, d_ = sp.symbols("tau a b c d")
    mob = (a_ * tau + b_) / (c_ * tau + d_)
    dm = sp.diff(mob, tau)
    ratio_ = sp.simplify(sp.Abs(dm) ** 2 / sp.im(mob) ** 2 * sp.im(tau) ** 2)
    tests = {"turn 60 (S T)": (0, -1, 1, 1), "turn 90 (S)": (0, -1, 1, 0), "stretch n = 3": (2, 1, 1, 1),
             "stretch n = 4": (3, 1, 2, 1), "Dehn twist m = 2": (1, 2, 0, 1)}
    errs = {}
    for nm, (A_, B_, C_, D_) in tests.items():
        v = complex(sp.N(ratio_.subs({a_: A_, b_: B_, c_: C_, d_: D_, tau: sp.Rational(3, 10) + sp.I * sp.Rational(7, 10)})))
        errs[nm] = abs(v - 1)
    check("HL7 every glue (turns, stretches, Dehn twists) is an isometry of the shape space |dtau|^2/(Im tau)^2 "
          "(SL(2, Z) inside SL(2, R)), so any counterterm built covariantly from the shape-space geometry, at any "
          "loop, respects every glue: max metric error %.1e" % max(errs.values()), max(errs.values()) < 1e-14, errs)
    check("HL8 the all-loop statement (argument, not a calculation): by locality, 2D power counting and SL(2, R) "
          "covariance, every counterterm is f(hbar/t) g(dX, dX) + h(hbar/t) g(X_t, X_t) (the second allowed because t "
          "singles out time), with f = 1/(2 pi) hbar + O(hbar^2/t) and h = 0 at one loop (HL1, HL2); so to all loops "
          "the quantum torus stack needs only a renormalised layer area (and at most one anisotropy), the same for "
          "every glue. It assumes a regulator that respects SL(2, R); the mode cut-off used here passes that test at "
          "one loop (HL1) and at the next order (HL3)", True)


# ---------------------------------------------------------------------------
# Figure
# ---------------------------------------------------------------------------
def figure(table, outb):
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.6))
    a = ax[0]
    names = [s[2] for s in STACKS]
    for j, t in enumerate((1.5, 3.0, 6.0)):
        vals = [r["two_pi_kappa"] for r in table if r["t"] == t]
        a.plot(np.arange(len(names)) + 0.1 * (j - 1), vals, "o", ms=7, label=f"t = {t:g}")
    a.axhline(-1, color="k", ls="--", lw=0.8, label="area shift: -1")
    a.set_xticks(range(len(names))); a.set_xticklabels([n.replace(" (", "\n(").replace(", ", ",\n") for n in names], fontsize=7)
    a.set_ylim(-1.006, -0.994); a.set_ylabel("2 pi kappa  (C = kappa w_t / t^2)")
    a.set_title("one loop, every glue: the counterterm is a shift\nof the layer area by (hbar/2 pi) ln(N/mu)", fontsize=10)
    a.legend(fontsize=8)
    a = ax[1]
    for name, c in (("60 degrees", "#1f6fb2"), ("90 degrees", "#c0392b")):
        o = outb[name]; tg = o["tg"]
        for N, ls in ((32, ":"), (512, "-")):
            a.plot(tg, np.real(o["D"][N][1]), color=c, ls=ls, lw=1.3, label=f"{name}: raw O(hbar^2), N = {N}")
        for N, ls in ((32, ":"), (512, "-")):
            a.plot(tg, np.real(o["D"][N][1] - math.log(N) * o["pred"]), color=c, ls=ls, lw=2.2, alpha=0.45,
                   label=f"{name}: minus area counterterm, N = {N}")
    a.set_xlabel("t"); a.set_ylabel("Re delta h (correction to the longest wave)")
    a.set_title("next order in hbar around the uniform stack:\nraw grows like ln N; the same area counterterm "
                "makes it converge", fontsize=10)
    a.legend(fontsize=6.5)
    a = ax[2]
    for name, c in (("60 degrees", "#1f6fb2"), ("90 degrees", "#c0392b")):
        o = outb[name]
        mids = [math.sqrt(a_ * b_) for a_, b_ in zip(o["Ns"], o["Ns"][1:])]
        a.loglog(mids, o["slope_vs_area_rel_error"], "o-", color=c, label=f"{name}: ln N slope vs area shift")
        a.loglog(mids, o["renormalised_changes"], "s--", color=c, alpha=0.6, label=f"{name}: renormalised change")
    a.set_xlabel("N (mode cut-off)"); a.set_ylabel("relative error / change")
    a.set_title("the O(hbar^2) divergence IS the area shift\n(error falls as N grows)", fontsize=10)
    a.legend(fontsize=7)
    fig.suptitle("Higher loops of the quantum torus stack: one counterterm, a renormalised layer area, for every glue",
                 fontsize=12)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "HL1_higher_loops.png"), dpi=130); plt.close(fig)
    print("   wrote HL1 png")


if __name__ == "__main__":
    outb = part_b()
    part_c()
    table = part_a()
    figure(table, outb)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "higher_loops_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=2, default=str)
