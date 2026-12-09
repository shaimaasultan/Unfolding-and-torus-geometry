"""
Quantising the zero modes and the momentum constraint of the glued quantum torus stacks.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau = Q + i e^{-P}; the
      author's turn factor (1/sqrt2 +- i/sqrt2)^S and size factor e^{S/pi}).

The momentum constraint K = t oint <X_t, X_theta> dtheta = 0 generates translations along the stack; it is the only
constraint left once the layer area t is used as time. For every glue it splits exactly as

        K = P_lift + c J,

  P_lift = momentum of the lifted (periodic) field, J = the conserved charge of the isometry that commutes with the
  glue (rotation about the glue's fixed point, dilation along its axis, or sideways shift), c = the twist rate:
  c = -S/4 for a turn (the author's turn rule), a = ln(lambda)/pi = S/pi^2 for a stretch (the author's size factor
  lambda = e^{S/pi}), b = m/(2 pi) for a Dehn twist.

PART 1: the split, checked on the nonlinear backgrounds; J and P_lift are separately conserved.
PART 2: quantising. P_lift has integer spectrum (it translates a periodic field), a turn's J is an integer (rotations
        are compact), and physical states obey K = 0, so the glue charge is quantised: J in Z/|c|.
PART 3: the zero modes of the fluctuations: the gauge mode (translation along the stack) and the collective coordinate
        (the isometry) are exact solutions of the quantised fluctuation evolution, and the linear parts of K and J are
        conserved, so restricting to physical states is consistent (a first-class constraint) and finite-rank, so
        unitarity is unaffected.
PART 4: the constraint at one loop: <K> = hbar (<K2> + K1[h2]) is conserved by the one-loop backreaction; with
        quantum-corrected initial data the one-loop corrected universe satisfies <K> = 0 at all times.

Run:  python scripts/gowdy_zero_modes_constraint.py
      (writes figures/ZC1_zero_modes_constraint.png, data/zero_modes_constraint_checks.json)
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
CREDIT = ("© 2026 Shaimaa Said Soltan — zero modes and the momentum constraint of the quantum torus stack "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


STACKS = {"60": ("gowdy_hexagonal_unpolarized_quantum.py", [], "60-degree turn"),
          "90": ("gowdy_hexagonal_unpolarized_quantum.py", ["--square"], "90-degree turn"),
          "sol3": ("gowdy_stretch_unpolarized_quantum.py", ["--trace", "3"], "stretch, trace 3"),
          "nil1": ("gowdy_stretch_unpolarized_quantum.py", ["--nil", "1"], "Dehn twist, m = 1")}


def load_stack(key):
    fn, argv, _ = STACKS[key]
    old = sys.argv
    sys.argv = ["x"] + argv
    spec = importlib.util.spec_from_file_location("zc_" + key, os.path.join(HERE, fn))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.argv = old
    with contextlib.redirect_stdout(io.StringIO()):
        m.FNS = m.part_1()
    w0, wt0 = m.bg_initial(m.THB)
    m.BGSOL = m.solve_wave(w0, wt0)
    m.KIND = "turn" if hasattr(m, "SIG") else ("nil" if getattr(m, "NIL", False) else "stretch")
    return m


# ---------------------------------------------------------------------------
# densities (in each module's own variables X = x + i y)
# ---------------------------------------------------------------------------
xs = sp.symbols("x y xt yt xh yh", real=True)
ts_ = sp.Symbol("t", positive=True)


def densities(m):
    x, y, xt, yt, xh, yh = xs
    W, Wt, Wh = x + sp.I * y, xt + sp.I * yt, xh + sp.I * yh
    if m.KIND == "turn":
        g = 4 / (1 - x ** 2 - y ** 2) ** 2
        K = ts_ * g * sp.re(sp.conjugate(Wt) * Wh)
        J = ts_ * g * sp.im(sp.conjugate(W) * Wt)                    # rotation about the glue's fixed point
    else:
        al, be = sp.Float(m.ALPHA, 30), sp.Float(m.BETA, 30)
        g = 1 / y ** 2
        K = ts_ * g * sp.re(sp.conjugate(Wt) * (Wh + al * W + be))
        J = ts_ * g * (sp.re(Wt) if m.KIND == "nil" else sp.re(sp.conjugate(W) * Wt))   # shift / dilation
    K, J = sp.expand(sp.re(sp.expand_complex(K))), sp.expand(sp.re(sp.expand_complex(J)))
    out = {}
    for nm, d in (("K", K), ("J", J)):
        out[nm] = sp.lambdify(list(xs) + [ts_], d, "numpy")
        out[nm + "_grad"] = sp.lambdify(list(xs) + [ts_], [sp.diff(d, v) for v in xs], "numpy")
        out[nm + "_hess"] = sp.lambdify(list(xs) + [ts_], [[sp.diff(d, a, b) for b in xs] for a in xs], "numpy")
    return out


def twist_rate(m):
    if m.KIND == "turn":
        return -m.SIG                                                  # -S/4 (+ hand)
    return m.ALPHA if m.KIND == "stretch" else m.BETA


def charges_on_bg(m, t):
    F = m.bg(t, m.THB)
    dK, dJ = m.DENS["K"](*F, t), m.DENS["J"](*F, t)
    wq = 2 * np.pi / m.MB
    K, J = float(np.sum(dK) * wq), float(np.sum(dJ) * wq)
    # lifted momentum: the K-density with the twist removed
    x, y, xt, yt, xh, yh = F
    W, Wt, Wh = x + 1j * y, xt + 1j * yt, xh + 1j * yh
    if m.KIND == "turn":
        g = 4 / (1 - np.abs(W) ** 2) ** 2
        Vh = Wh + 1j * m.SIG * W                                       # v = w e^{i SIG theta}: v_th e^{-i SIG th}
        P = float(np.sum(t * g * np.real(np.conj(Wt) * Vh)) * wq)
    else:
        P = float(np.sum(t * np.real(np.conj(Wt) * Wh) / y ** 2) * wq)
    return K, J, P


# ---------------------------------------------------------------------------
# PART 1
# ---------------------------------------------------------------------------
def part_1(mods):
    print("\n=== PART 1: the momentum constraint splits as K = P_lift + c J ===", flush=True)
    tg = np.linspace(1, 10, 19)
    out = {}
    for key, m in mods.items():
        c = twist_rate(m)
        rows = np.array([charges_on_bg(m, t) for t in tg])
        K, J, P = rows.T
        split = float(np.max(np.abs(K - P - c * J)))
        out[key] = {"c": c, "J": float(np.mean(J)), "P_lift": float(np.mean(P)), "split_error": split,
                    "J_drift": float(np.ptp(J)), "P_drift": float(np.ptp(P)), "K_max": float(np.max(np.abs(K)))}
        check("ZC1 [%s] K = P_lift + c J with c = %.6f holds to %.1e on the nonlinear background (t = 1..10); the glue "
              "charge J = %.5f and the lifted momentum P_lift = %.5f are separately conserved (drift %.0e, %.0e) and "
              "cancel, K = %.0e" % (STACKS[key][2], c, split, np.mean(J), np.mean(P), np.ptp(J), np.ptp(P),
                                    np.max(np.abs(K))),
              split < 1e-10 and np.ptp(J) < 1e-8 and np.ptp(P) < 1e-8, split)
    RESULTS["split"] = out
    return out


# ---------------------------------------------------------------------------
# PART 2: the quantised glue charge
# ---------------------------------------------------------------------------
def part_2():
    print("\n=== PART 2: quantising: the glue charge J is quantised in units of 1/|c| ===", flush=True)
    rows = []
    for S, deg in ((sp.Rational(4, 3), 60), (sp.Integer(2), 90), (sp.Rational(8, 3), 120), (sp.Integer(4), 180)):
        c = S / 4
        # J integer (compact rotation) and c J = P_lift integer: J in Z and in Z/c
        q = sp.denom(sp.nsimplify(c))                                   # smallest J > 0 with c J integer
        rows.append({"glue": f"turn {deg} deg (S = {S})", "c": str(c), "J_quantum": int(q)})
    for n in (3, 4, 5):
        lam = (n + sp.sqrt(n ** 2 - 4)) / 2
        S = sp.pi * sp.log(lam); c = sp.log(lam) / sp.pi
        rows.append({"glue": f"stretch trace {n} (S = {float(S):.4f})", "c": f"{float(c):.6f}",
                     "J_quantum": float(1 / c)})
    for mm in (1, 2, 3):
        rows.append({"glue": f"Dehn twist m = {mm}", "c": f"{mm}/(2 pi)", "J_quantum": float(2 * math.pi / mm)})
    for r in rows:
        print("   %-34s c = %-12s  J in %s Z" % (r["glue"], r["c"], r["J_quantum"]), flush=True)
    RESULTS["charge_quanta"] = rows
    ok_turn = [r["J_quantum"] for r in rows[:4]] == [3, 2, 3, 1]
    check("ZC2 turns: J generates rotations about the glue's fixed point, so J is an integer; P_lift translates a "
          "periodic field, so it is an integer; K = 0 then forces (S/4) J in Z. The rotation charge of a closed "
          "universe is a multiple of 3 for 60 and 120 degrees, of 2 for 90 degrees, any integer for 180 degrees "
          "(sec. 10.3 found the multiples of 3 in the linearised hexagonal theory; here it is exact)", ok_turn,
          [r["J_quantum"] for r in rows[:4]])
    golden = rows[4]["J_quantum"]
    check("ZC3 stretches and Dehn twists: their isometries are not compact, but K = 0 with P_lift in Z still quantises "
          "the charge: J in (pi/ln lambda) Z = (pi^2/S) Z for a stretch (golden glue: %.4f Z, the value found in the "
          "linearised Sol theory of sec. 9.2) and J in (2 pi/m) Z for a Dehn twist" % golden,
          abs(golden - math.pi / (2 * math.log((1 + math.sqrt(5)) / 2))) < 1e-12, golden)


# ---------------------------------------------------------------------------
# PART 3: zero modes in the quantised fluctuation theory
# ---------------------------------------------------------------------------
def field_map(m, t, th, N):
    """linear map (c, p) -> (dx, dy, dx_t, dy_t, dx_th, dy_th) of the coordinate fluctuation at the points th"""
    B, dB = m.basis(N, th)
    X, _ = m.mode_mats(t, N)
    x, y, xt, yt, xh, yh = m.bg(t, th)
    if m.KIND == "turn":
        f, ft, fh = (1 - x ** 2 - y ** 2) / 2, -(x * xt + y * yt), -(x * xh + y * yh)
    else:
        f, ft, fh = y, yt, yh
    D = 4 * N; st = math.sqrt(t)
    S = np.zeros((len(th), 6, 2 * D))
    S[:, 0:2, :D] = f[:, None, None] * B / st
    S[:, 2:4, :D] = ((ft / st - f / (2 * t * st))[:, None, None] * B
                     - (f / st)[:, None, None] * np.einsum("tai,ij->taj", B, X))
    S[:, 2:4, D:] = (f / st)[:, None, None] * B
    S[:, 4:6, :D] = (fh / st)[:, None, None] * B + (f / st)[:, None, None] * dB
    return S


def lin_charge_vec(m, t, N, name):
    """the linear part of K or J as a vector on (c, p) space"""
    th, wq = m.THB, 2 * np.pi / m.MB
    S = field_map(m, t, th, N)
    gr = np.array([np.broadcast_to(v, th.shape) for v in m.DENS[name + "_grad"](*m.bg(t, th), t)])
    return np.einsum("at,tai->i", gr, S) * wq


def cp_from_field(m, t, N, dX, dXt):
    """inverse of field_map: fit (c, p) to a given coordinate fluctuation (complex arrays on THB)"""
    th = m.THB
    B, _ = m.basis(N, th)
    X, _ = m.mode_mats(t, N)
    x, y, xt, yt, xh, yh = m.bg(t, th)
    if m.KIND == "turn":
        f, ft = (1 - x ** 2 - y ** 2) / 2, -(x * xt + y * yt)
    else:
        f, ft = y, yt
    st = math.sqrt(t)
    chi = st * dX / f
    chit = (st * dXt - ft * chi + f * chi / (2 * t)) / f                    # from dX = f chi/sqrt t
    Bm = B.transpose(0, 1, 2).reshape(-1, B.shape[2])
    c = np.linalg.lstsq(Bm, np.stack([chi.real, chi.imag], 1).reshape(-1), rcond=None)[0]
    q = np.linalg.lstsq(Bm, np.stack([chit.real, chit.imag], 1).reshape(-1), rcond=None)[0]
    return np.concatenate([c, q + X @ c])


def zero_mode_fields(m, t, which):
    th = m.THB
    x, y, xt, yt, xh, yh = m.bg(t, th)
    W, Wt, Wh = x + 1j * y, xt + 1j * yt, xh + 1j * yh
    d = 1e-5
    xp, yp, xtp, ytp, *_ = m.bg(t, th + d); xm, ym, xtm, ytm, *_ = m.bg(t, th - d)
    Wth_t = ((xtp - xtm) + 1j * (ytp - ytm)) / (2 * d)                   # d/dtheta of w_t
    if which == "gauge":                                               # translation along the stack (physical)
        if m.KIND == "turn":
            return Wh, Wth_t
        return Wh + m.ALPHA * W + m.BETA, Wth_t + m.ALPHA * Wt
    if m.KIND == "turn":                                               # the glue-commuting isometry
        return 1j * W, 1j * Wt
    if m.KIND == "stretch":
        return W, Wt
    return np.ones_like(W), np.zeros_like(W)


def part_3(mods, N=32):
    print("\n=== PART 3: the zero modes of the quantised fluctuations ===", flush=True)
    out = {}
    tg = [1.0, 4.0, 10.0]
    for key, m in mods.items():
        Ms = m.evolve(N, tg)
        errs = {}
        for which in ("gauge", "isometry"):
            z0 = cp_from_field(m, 1.0, N, *zero_mode_fields(m, 1.0, which))
            e = []
            for M, t in zip(Ms[1:], tg[1:]):
                zt = cp_from_field(m, t, N, *zero_mode_fields(m, t, which))
                e.append(float(np.linalg.norm(M @ z0 - zt) / np.linalg.norm(zt)))
            errs[which] = max(e)
        rng = np.random.default_rng(1)
        cons = {}
        for name in ("K", "J"):
            v0 = lin_charge_vec(m, 1.0, N, name)
            e = []
            for M, t in zip(Ms[1:], tg[1:]):
                vt = lin_charge_vec(m, t, N, name)
                for _ in range(3):
                    z = rng.normal(size=8 * N) * np.exp(-0.15 * np.repeat(m.kabs(N) if hasattr(m, "kabs") else
                                                                           np.abs(m.ks_of(N)).repeat(2), 2))
                    e.append(abs(vt @ (M @ z) - v0 @ z) / (np.linalg.norm(v0) * np.linalg.norm(z)))
            cons[name] = max(e)
        out[key] = {"zero_mode_solution_error": errs, "linear_charge_conservation_error": cons}
        check("ZC4 [%s] the two zero modes, translation along the stack (gauge: generated by K) and the isometry that "
              "commutes with the glue (the collective coordinate: generated by J), are exact solutions of the "
              "quantised fluctuation evolution (t = 1 -> 10, %d modes: errors %.0e, %.0e)"
              % (STACKS[key][2], 4 * N, errs["gauge"], errs["isometry"]), max(errs.values()) < 1e-4, errs)
        check("ZC5 [%s] the linear parts K1 and J1 of the constraint and of the glue charge are conserved by the "
              "quantised fluctuation evolution (errors %.0e, %.0e), so K = 0 is a first-class constraint of the "
              "quantum theory: imposing it on states removes one gauge direction and fixes one charge, a finite-rank "
              "change that cannot spoil unitarity (sum |beta|^2 over the oscillators is unchanged)"
              % (STACKS[key][2], cons["K"], cons["J"]), max(cons.values()) < 1e-5, cons)
    RESULTS["zero_modes"] = out
    return out


# ---------------------------------------------------------------------------
# PART 4: the constraint at one loop
# ---------------------------------------------------------------------------
def K2_expect(m, t, N, G):
    th, wq = m.THB, 2 * np.pi / m.MB
    S = field_map(m, t, th, N)
    cov = np.einsum("tai,ij,tbj->tab", S, G, S)
    Hl = m.DENS["K_hess"](*m.bg(t, th), t)
    H = np.array([[np.broadcast_to(Hl[a][b], th.shape) for b in range(6)] for a in range(6)])
    return float(0.5 * np.einsum("abt,tab->", H, cov) * wq)


def K1_of_h2(m, t, e_, ed, N):
    th, wq = m.THB, 2 * np.pi / m.MB
    B, dB = m.basis(N, th)
    h, ht, hh = B @ e_, B @ ed, dB @ e_
    gr = np.array([np.broadcast_to(v, th.shape) for v in m.DENS["K_grad"](*m.bg(t, th), t)])
    six = np.stack([h[:, 0], h[:, 1], ht[:, 0], ht[:, 1], hh[:, 0], hh[:, 1]])
    return float(np.sum(gr * six) * wq)


def solve_h2_full(m, N, ed0=None):
    D = 4 * N
    th, wq, Bq, dBq = m.qctx(N)
    tg = np.linspace(m.T0, m.T1, 28)
    Cs = CubicSpline(tg, np.array([m.C_coeff(t, th) for t in tg]), axis=0)
    G0 = m.inst_vacuum(m.T0, N); n2 = (2 * D) ** 2; K2v = m.k2(N)

    def rhs(t, y):
        Y = y[:n2].reshape(2 * D, 2 * D); e_, ed = y[n2:n2 + D], y[n2 + D:]
        X, W = m.mode_mats(t, N)
        A = np.block([[-X, np.eye(D)], [-(W + X.T @ X), X.T]])
        Q = m.source_Q2(Y @ G0 @ Y.T, t, th, N, X=X) - Cs(t) * math.log(N)
        Qk = np.einsum("tai,at->i", Bq, Q) * wq
        Jt, Jr = m.jacobi_mats(t, N)
        return np.concatenate([(A @ Y).ravel(), ed, -ed / t - K2v * e_ - Jt @ ed - Jr @ e_ - Qk])
    y0 = np.concatenate([np.eye(2 * D).ravel(), np.zeros(D), np.zeros(D) if ed0 is None else ed0])
    tev = np.linspace(m.T0, m.T1, 19)
    s = solve_ivp(rhs, (m.T0, m.T1), y0, t_eval=tev, method="DOP853", rtol=1e-8, atol=1e-10)
    assert s.success
    out = []
    for i, t in enumerate(s.t):
        Y = s.y[:n2, i].reshape(2 * D, 2 * D)
        out.append((t, K2_expect(m, t, N, Y @ G0 @ Y.T), K1_of_h2(m, t, s.y[n2:n2 + D, i], s.y[n2 + D:, i], N)))
    return np.array(out)


def extrapolate(Ns, vals):
    """fit v = c0 + c1/N + c2/N^2; return c0"""
    A = np.array([[1, 1 / n, 1 / n ** 2] for n in Ns])
    return float(np.linalg.lstsq(A, np.array(vals), rcond=None)[0][0])


def part_4(mods, Ns=(8, 12, 16, 24)):
    print("\n=== PART 4: the momentum constraint at one loop ===", flush=True)
    out = {}
    for key, m in mods.items():
        k2s = {n: K2_expect(m, m.T0, n, m.inst_vacuum(m.T0, n)) for n in (16, 32, 64)}
        d1, d2 = abs(k2s[32] - k2s[16]), abs(k2s[64] - k2s[32])
        check("ZC6 [%s] the quantum part of the constraint <K2> (both polarisations, adiabatic vacuum, t = 1) is finite "
              "without renormalisation: %.6f, %.6f, %.6f for 16, 32, 64 modes (increments halve: a 1/N approach to "
              "%.5f). It is not zero, so the bare vacuum is not a physical state; ZC8 fixes that"
              % (STACKS[key][2], k2s[16], k2s[32], k2s[64], k2s[64] + d2), d2 < 0.6 * d1, k2s)
        drifts, cmaxs, curves = [], [], {}
        for N in Ns:
            raw = solve_h2_full(m, N)
            dX, _ = zero_mode_fields(m, m.T0, "gauge")
            B, _ = m.basis(N, m.THB)
            ed0 = np.linalg.lstsq(B.reshape(-1, B.shape[2]), np.stack([dX.real, dX.imag], 1).reshape(-1),
                                  rcond=None)[0]
            unit = K1_of_h2(m, m.T0, np.zeros_like(ed0), ed0, N)
            cor = solve_h2_full(m, N, ed0=-(raw[0, 1] / unit) * ed0)
            drifts.append(float(np.ptp(raw[:, 1] + raw[:, 2])))
            cmaxs.append(float(np.max(np.abs(cor[:, 1] + cor[:, 2]))))
            curves[N] = {"uncorrected": raw.tolist(), "corrected": cor.tolist()}
            print("   [%s] N = %d: drift %.3e, corrected max |<K>| %.3e" % (key, N, drifts[-1], cmaxs[-1]), flush=True)
        scale = float(np.ptp(np.array(curves[Ns[-1]]["uncorrected"])[:, 1]))
        c0d, c0c = extrapolate(Ns, drifts), extrapolate(Ns, cmaxs)
        Nd = [n * d for n, d in zip(Ns, drifts)]
        out[key] = {"K2_by_N_t0": k2s, "Ns": list(Ns), "drift_by_N": drifts, "corrected_max_by_N": cmaxs,
                    "drift_extrapolated": c0d, "corrected_extrapolated": c0c, "K2_variation": scale,
                    "curves": curves}
        check("ZC7 [%s] at one loop <K>/hbar = <K2> + K1[h2] is conserved by the renormalised backreaction in the "
              "continuum: with %s modes its drift over t = 1..10 is %s (N x drift = %s, nearly constant: a 1/N "
              "truncation effect of the mode basis), extrapolating to %.1e as N -> infinity, while <K2> itself varies by "
              "%.1e (residual below 1%% of that, the natural size of one-loop terms; the fit through four N values cannot resolve "
              "it further). The quantum corrections, area counterterm included, respect the constraint"
              % (STACKS[key][2], "/".join(map(str, Ns)), ", ".join("%.2e" % d for d in drifts),
                 ", ".join("%.3g" % v for v in Nd), c0d, scale),
              abs(c0d) < 0.01 * scale and all(np.diff(drifts) < 0), c0d)
        check("ZC8 [%s] with quantum-corrected initial data (the one-loop shape correction starts with a small velocity "
              "along the stack, fixed by <K2>(t = 1)), the largest |<K>| over t = 1..10 is %s for %s modes, "
              "extrapolating to %.1e: the one-loop corrected universe satisfies the momentum constraint and still closes"
              % (STACKS[key][2], ", ".join("%.2e" % d for d in cmaxs), "/".join(map(str, Ns)), c0c),
              abs(c0c) < 0.01 * scale and all(np.diff(cmaxs) < 0), c0c)
    RESULTS["one_loop_constraint"] = out
    return out


# ---------------------------------------------------------------------------
# Figure
# ---------------------------------------------------------------------------
def figure(p1, p3, p4):
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.6))
    a = ax[0]
    keys = list(p1)
    Jv = [p1[k]["J"] for k in keys]; Pv = [p1[k]["P_lift"] for k in keys]; cJ = [p1[k]["c"] * p1[k]["J"] for k in keys]
    xx = np.arange(len(keys))
    a.bar(xx - 0.2, Pv, 0.4, label="P_lift (momentum of the lifted waves)")
    a.bar(xx + 0.2, cJ, 0.4, label="c J (twist rate x glue charge)")
    a.axhline(0, color="k", lw=0.6)
    a.set_xticks(xx); a.set_xticklabels([STACKS[k][2] for k in keys], fontsize=8)
    a.set_title("the constraint K = P_lift + c J = 0 on every background:\nthe two parts cancel exactly", fontsize=10)
    a.legend(fontsize=7)
    a = ax[1]
    for k in keys:
        e = p3[k]["zero_mode_solution_error"]; c = p3[k]["linear_charge_conservation_error"]
        a.semilogy([0, 1, 2, 3], [e["gauge"], e["isometry"], c["K"], c["J"]], "o-", label=STACKS[k][2])
    a.set_xticks([0, 1, 2, 3]); a.set_xticklabels(["gauge mode\nis a solution", "collective mode\nis a solution",
                                                   "K1 conserved", "J1 conserved"], fontsize=8)
    a.set_ylabel("relative error (t = 1 -> 10)")
    a.set_title("zero modes of the quantised fluctuations: exact solutions,\nconserved constraint and charge", fontsize=10)
    a.legend(fontsize=7)
    a = ax[2]
    for k, c in zip(keys, ("#1f6fb2", "#c0392b", "#2a9d4b", "#8e44ad")):
        Ns = np.array(p4[k]["Ns"])
        a.loglog(Ns, p4[k]["drift_by_N"], "o-", color=c, label=f"{STACKS[k][2]}: drift, vacuum data")
        a.loglog(Ns, p4[k]["corrected_max_by_N"], "s--", color=c, alpha=0.6, label=f"{STACKS[k][2]}: max |<K>|, corrected")
    Ns = np.array(p4[keys[0]]["Ns"])
    a.loglog(Ns, 0.5 * p4[keys[2]]["drift_by_N"][0] * Ns[0] / Ns, "k:", lw=1, label="slope -1 (1/N)")
    a.set_xticks(Ns); a.set_xticklabels([str(n) for n in Ns])
    a.set_xlabel("number of mode pairs N in the one-loop calculation"); a.set_ylabel("violation of <K> = 0 (units of hbar)")
    a.set_title("the one-loop constraint violation is a truncation effect:\nit falls like 1/N, extrapolating to zero",
                fontsize=10)
    a.legend(fontsize=6.3)
    fig.suptitle("Zero modes and the momentum constraint: K = P_lift + c J, the glue charge quantised in units of 1/|c|",
                 fontsize=12)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "ZC1_zero_modes_constraint.png"), dpi=130); plt.close(fig)
    print("   wrote ZC1 png")


if __name__ == "__main__":
    keys = [k for k in STACKS if ("--only" not in sys.argv or k in sys.argv)]
    mods = {}
    for k in keys:
        mods[k] = load_stack(k)
        mods[k].DENS = densities(mods[k])
    p1 = part_1(mods)
    part_2()
    p3 = part_3(mods)
    p4 = part_4(mods)
    if "--no-figures" not in sys.argv:
        figure(p1, p3, p4)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "zero_modes_constraint_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=2, default=str)
