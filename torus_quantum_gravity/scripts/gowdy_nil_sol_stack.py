"""
Nil and Sol torus stacks: the top layer glued to the bottom by a Dehn twist (tau -> tau + 1, Nil) or by
the hyperbolic map tau -> (2 tau + 1)/(tau + 1) (Sol).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, modular moves of
      tau, wp' quadrant colouring).

Gluing by A = [[a, b], [c, d]] in SL(2, Z):  tau(theta + 2 pi) = (a tau + b)/(c tau + d).
   T = [[1, 1], [0, 1]]  (Dehn twist)         -> Nil 3-space  (Bianchi II type)
   H = [[2, 1], [1, 1]]  (hyperbolic, golden) -> Sol 3-space  (Bianchi VI_0 type)
Exact spectral method: each gluing is undone by a "lift" that makes the unknowns periodic.
   Nil:  Q = Qp + theta/2pi,          Qp periodic.
   Sol:  tau' = M tau with M sending the fixed points phi, -1/phi of H to infinity, 0; then H is the
         dilation tau' -> k tau' (k = phi^4) and  P' = Pp - ln(k) theta/2pi,  Q' = R e^{-P'},
         with Pp, R periodic.

Run:  python scripts/gowdy_nil_sol_stack.py   (writes figures/X*, data/nil_sol_checks.json)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, cumulative_trapezoid

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gowdy_quadrant_colouring import wp_prime, quadrant, area_fractions, reduce_cell, COLORS  # noqa: E402
from gowdy_unpolarized_stack import layer_colours_tau, tall_axes  # noqa: E402
from gowdy_twisted_stack import flat_cell  # noqa: E402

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
CREDIT = ("© 2026 Shaimaa Said Soltan — Nil and Sol torus stacks "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
T0, T_MIN, T_MAX = 1.0, 0.25, 12.0
TWOPI = 2 * np.pi
PHI = (1 + math.sqrt(5)) / 2
A_NIL = (1, 1, 0, 1)
A_SOL = (2, 1, 1, 1)
E_NIL, TB_NIL = 0.5, 3.0          # uniform Nil bounce: energy and bounce time


def _credit(fig, wrap=False):
    txt = CREDIT.replace(" (extends", chr(10) + "(extends") if wrap else CREDIT
    fig.text(0.995, 0.003, txt, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def mobius(A, tau):
    a, b, c, d = A
    return (a * tau + b) / (c * tau + d)


# Sol conjugation: M(tau) = (tau + 1/phi)/(phi - tau)  sends phi -> infinity, -1/phi -> 0  (det > 0)
def M_sol(tau):
    return (tau + 1 / PHI) / (PHI - tau)


def M_sol_inv(tp):
    return (PHI * tp - 1 / PHI) / (tp + 1)


K_SOL = PHI ** 4


# ---------------------------------------------------------------------------
# PART 1. Exact statements
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the Nil and Sol gluings, exactly ===")
    t, th = sp.symbols("t theta", positive=True)
    P, Q = sp.symbols("P Q", real=True)
    a, b, c, d = sp.symbols("a b c d", real=True)
    s1, s2 = sp.symbols("dsigma1 ddelta1", real=True)
    layer = lambda P_, Q_, x, y: t * sp.exp(P_) * ((x + Q_ * y) ** 2 + sp.exp(-2 * P_) * y ** 2)
    tau = Q + sp.I * sp.exp(-P)
    taup = (a * tau + b) / (c * tau + d)
    Qp = sp.re(sp.expand_complex(taup)); yp = sp.im(sp.expand_complex(taup))
    expr = layer(-sp.log(yp), Qp, s1, s2) - layer(P, Q, d * s1 + b * s2, c * s1 + a * s2)
    expr = sp.simplify(expr.subs(d, (1 + b * c) / a))
    check("X1 for every A = [[a,b],[c,d]] in SL(2): the coordinate change dsigma = d dsigma' + b ddelta', "
          "ddelta = c dsigma' + a ddelta' carries the layer with tau to the layer with A tau "
          "(T: Dehn twist -> Nil; H: hyperbolic -> Sol)", expr, 0, 0)

    # Nil: uniform layers are impossible (fixed point of T is at infinity) but tau = Q0 + theta/2pi + i y(t)
    # is allowed: an exact "bounce" solution
    E, tb = sp.symbols("E t_b", positive=True)
    Pn = sp.log(2 * sp.pi * E) - sp.log(t) - sp.log(sp.cosh(E * sp.log(t / tb)))
    Qn = th / (2 * sp.pi)
    eqP = sp.diff(Pn, t, 2) + sp.diff(Pn, t) / t - sp.diff(Pn, th, 2) - sp.exp(2 * Pn) * (sp.diff(Qn, t) ** 2 - sp.diff(Qn, th) ** 2)
    eqQ = sp.diff(Qn, t, 2) + sp.diff(Qn, t) / t - sp.diff(Qn, th, 2) + 2 * (sp.diff(Pn, t) * sp.diff(Qn, t) - sp.diff(Pn, th) * sp.diff(Qn, th))
    check("X2 Nil stack, every layer twisted by 1/2pi per radian: Im tau = t cosh(E ln(t/t_b)) / (2 pi E) is an "
          "exact solution (gluing constraint holds: lambda_theta = 0)",
          int(sp.simplify(eqP.rewrite(sp.exp)) == 0 and sp.simplify(eqQ) == 0), 1, 0)
    s = sp.symbols("s", real=True)
    Ps = Pn.subs(t, sp.exp(s))
    be = sp.limit(sp.diff(Ps, s), s, -sp.oo); bl = sp.limit(sp.diff(Ps, s), s, sp.oo)
    be, bl = sp.simplify(be), sp.simplify(bl)
    RESULTS["nil_kasner_before_after"] = [str(be), str(bl)]
    check("X3 ...it is a bounce between two Kasner epochs: beta = E - 1 before, -E - 1 after, i.e. "
          "beta -> -2 - beta (the curvature bounce v -> 2 - v of Gowdy/BKL dynamics)",
          sp.simplify(bl - (-2 - be)), 0, 0)
    # Sol: conjugation and the uniform solution
    x = sp.symbols("x")
    phi = (1 + sp.sqrt(5)) / 2
    M = lambda z: (z + 1 / phi) / (phi - z)
    H = lambda z: (2 * z + 1) / (z + 1)
    ratio = sp.simplify(M(H(x)) / M(x))
    check("X4 Sol: M conjugates H to the dilation tau' -> k tau' with k = phi^4 = (7 + 3 sqrt 5)/2",
          sp.simplify(ratio - phi ** 4), 0, 0)
    al, beta = sp.symbols("alpha beta", real=True)
    P1 = beta * sp.log(t) - al * th / (2 * sp.pi)
    lam_th = 2 * t * sp.diff(P1, t) * sp.diff(P1, th)
    gl = sp.solve(sp.integrate(lam_th, (th, 0, 2 * sp.pi)), beta)
    check("X5 Sol: uniform-gradient stack P' = beta ln t - ln(k) theta/2pi solves the equations; the gluing "
          "constraint oint lambda_theta = 0 forces beta = 0: static layers, the Sol universe",
          int(gl == [0] and sp.simplify(sp.diff(P1, t, 2) + sp.diff(P1, t) / t - sp.diff(P1, th, 2)) == 0), 1, 0)


# ---------------------------------------------------------------------------
# PART 2. Spectral lifts
# ---------------------------------------------------------------------------
def _k(N):
    k = np.fft.rfftfreq(N, d=1.0 / N)
    k1 = 1j * k.copy(); k1[-1] = 0.0
    return k1, -k ** 2


def dd(f, kk):
    return np.fft.irfft(kk * np.fft.rfft(f), n=len(f))


def accel(t, P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth):
    E = np.exp(2 * P)
    return (-Pt / t + Pthth + E * (Qt ** 2 - Qth ** 2),
            -Qt / t + Qthth - 2 * (Pt * Qt - Pth * Qth))


class NilLift:
    """State (P, Qp, P_t, Q_t), Q = Qp + theta/2pi."""
    name = "Nil"
    A = A_NIL

    def physical(self, th, P, U, Pt, Ut):
        return P, U + th / TWOPI, Pt, Ut

    def derivs(self, th, P, U, Pt, Ut, k1, k2):
        Q = U + th / TWOPI
        return P, Q, Pt, Ut, dd(P, k1), dd(U, k1) + 1 / TWOPI, dd(P, k2), dd(U, k2)

    def to_state(self, th, P, Q, Pt, Qt):
        return P, Q - th / TWOPI, Pt, Qt

    def accel_state(self, t, f):
        P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth = f
        Ptt, Qtt = accel(t, P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth)
        return Ptt, Qtt


class SolLift:
    """State (Pp, R, P'_t, R_t) in the conjugated frame: P' = Pp - a theta, Q' = R e^{-P'}, a = ln k / 2pi."""
    name = "Sol"
    A = A_SOL
    a = math.log(K_SOL) / TWOPI

    def derivs(self, th, Pp, R, Pt, Rt, k1, k2):
        a = self.a
        P = Pp - a * th
        e = np.exp(-P)
        Pth = dd(Pp, k1) - a; Pthth = dd(Pp, k2)
        Rth, Rthth = dd(R, k1), dd(R, k2)
        Q = R * e
        Qt = (Rt - R * Pt) * e
        Qth = (Rth - R * Pth) * e
        Qthth = e * (Rthth - 2 * Rth * Pth - R * Pthth + R * Pth ** 2)
        return P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth

    def accel_state(self, t, f):
        P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth = f
        Ptt, Qtt = accel(t, P, Q, Pt, Qt, Pth, Qth, Pthth, Qthth)
        Rtt = np.exp(P) * (Qtt + 2 * Qt * Pt + Q * (Ptt + Pt ** 2))
        return Ptt, Rtt

    def to_state(self, th, P, Q, Pt, Qt):          # primed-frame (P', Q') -> state
        return P + self.a * th, Q * np.exp(P), Pt, (Qt + Q * Pt) * np.exp(P)


def rhs_factory(lift, N):
    k1, k2 = _k(N)
    th = TWOPI * np.arange(N) / N

    def rhs(t, y):
        X, U, Xt, Ut = y[:N], y[N:2 * N], y[2 * N:3 * N], y[3 * N:4 * N]
        f = lift.derivs(th, X, U, Xt, Ut, k1, k2)
        a1, a2 = lift.accel_state(t, f)
        P, Q, Pt, Qt, Pth, Qth = f[:6]
        lt = t * (Pt ** 2 + Pth ** 2 + np.exp(2 * P) * (Qt ** 2 + Qth ** 2))
        return np.concatenate([Xt, Ut, a1, a2, [lt[0], lt[N // 2]]])
    return rhs


def frame_fields(lift, S, i):
    N = len(S["th"]); k1, k2 = _k(N)
    return lift.derivs(S["th"], S["X"][i], S["U"][i], S["Xt"][i], S["Ut"][i], k1, k2)


def physical_tau(lift, S, i, j=None):
    """Physical layer modulus. Nil: frame = physical. Sol: tau = M^{-1}(tau')."""
    P, Q = frame_fields(lift, S, i)[:2]
    tau = Q + 1j * np.exp(-P)
    if lift.name == "Sol":
        tau = M_sol_inv(tau)
    return tau if j is None else tau[j]


def nil_uniform(t, th):
    P = math.log(TWOPI * E_NIL) - np.log(t) - np.log(np.cosh(E_NIL * np.log(t / TB_NIL)))
    Pt = -1 / t - E_NIL * np.tanh(E_NIL * np.log(t / TB_NIL)) / t
    return P + 0 * th, 0.15 + th / TWOPI, Pt + 0 * th, 0 * th


def initial_state(lift, th, eps):
    N = len(th); k1, k2 = _k(N)
    if lift.name == "Nil":
        P, Q, Pt, Qt = nil_uniform(T0, th)
        P = P + eps * (0.35 * np.cos(th) + 0.2 * np.sin(2 * th + 0.4))
        Q = Q + eps * (0.25 * np.sin(th) + 0.1 * np.cos(3 * th))
        Pt = Pt + eps * (0.3 * np.cos(2 * th) - 0.15 * np.sin(th))
        Qt0 = eps * (0.2 * np.cos(th + 0.6) + 0.1 * np.sin(2 * th))
        shape = np.sin(th + 0.9)
    else:
        a = SolLift.a
        P = -a * th + eps * (0.30 * np.cos(th) + 0.15 * np.sin(2 * th))       # P' (frame)
        Q = eps * np.exp(a * th - a * np.pi) * (0.25 * np.sin(th) + 0.1 * np.cos(2 * th + 0.3))
        Pt = eps * (0.25 * np.cos(th + 0.5) - 0.1 * np.cos(3 * th))
        Qt0 = eps * np.exp(a * th - a * np.pi) * (0.2 * np.sin(2 * th) + 0.1 * np.cos(th))
        shape = np.exp(a * th - a * np.pi) * np.sin(th + 0.9)
        # Q' must be q(theta) e^{a theta}-periodic, i.e. R = Q' e^{P'} periodic: both factors above are chosen so

    def K(Qt):
        st = lift.to_state(th, P, Q, Pt, Qt)
        f = lift.derivs(th, *st, k1, k2)
        Pp, Qp_, Ptp, Qtp, Pth, Qth = f[:6]
        return np.mean(Ptp * Pth + np.exp(2 * Pp) * Qtp * Qth)
    if eps == 0:
        Qt = Qt0
    else:
        c = -K(Qt0) / (K(Qt0 + shape) - K(Qt0))
        Qt = Qt0 + c * shape
    return lift.to_state(th, P, Q, Pt, Qt)


def evolve(lift, N, t_eval, eps=1.0, rtol=1e-11, atol=1e-12):
    th = TWOPI * np.arange(N) / N
    y0 = np.concatenate([*initial_state(lift, th, eps), [0.0, 0.0]])
    rhs = rhs_factory(lift, N)
    parts = []
    for span, te in (((T0, T_MAX), t_eval[t_eval >= T0]), ((T0, T_MIN), t_eval[t_eval < T0][::-1])):
        s = solve_ivp(rhs, span, y0, t_eval=te, method="DOP853", rtol=rtol, atol=atol)
        assert s.success, s.message
        parts.append((s.t, s.y))
    ts = np.concatenate([p[0] for p in parts]); ys = np.concatenate([p[1] for p in parts], axis=1)
    o = np.argsort(ts); ts, ys = ts[o], ys[:, o]
    return dict(t=ts, th=th, X=ys[:N].T, U=ys[N:2 * N].T, Xt=ys[2 * N:3 * N].T, Ut=ys[3 * N:4 * N].T,
                lam0=ys[4 * N], lampi=ys[4 * N + 1])


def charges(lift, S, i):
    P, Q, Pt, Qt, Pth, Qth = frame_fields(lift, S, i)[:6]
    t = S["t"][i]; E = np.exp(2 * P)
    m = lambda f: TWOPI * np.mean(f)
    return np.array([t * m(Pt * Pth + E * Qt * Qth), t * m(E * Qt), t * m(E * Q * Qt - Pt),
                     t * m((E * Q ** 2 - 1) * Qt - 2 * Q * Pt)])


def symbolic_rhs_test(lift):
    """Independent check of the lift algebra: sympy derives the state accelerations from the field equations."""
    t, th = sp.symbols("t theta", positive=True)
    X, U = sp.Function("X")(t, th), sp.Function("U")(t, th)
    if lift.name == "Nil":
        P, Q = X, U + th / (2 * sp.pi)
    else:
        P = X - sp.Float(lift.a, 30) * th
        Q = U * sp.exp(-P)
    eP = sp.diff(P, t, 2) + sp.diff(P, t) / t - sp.diff(P, th, 2) - sp.exp(2 * P) * (sp.diff(Q, t) ** 2 - sp.diff(Q, th) ** 2)
    eQ = sp.diff(Q, t, 2) + sp.diff(Q, t) / t - sp.diff(Q, th, 2) + 2 * (sp.diff(P, t) * sp.diff(Q, t) - sp.diff(P, th) * sp.diff(Q, th))
    Xtt, Utt = sp.diff(X, t, 2), sp.diff(U, t, 2)
    sol = sp.solve([eP, eQ], [Xtt, Utt], dict=True)[0]
    # evaluate on analytic periodic test data at t = 1.3
    xs, us, xts, uts = sp.symbols("x u xt ut")
    reps = {}
    tv = sp.Rational(13, 10)
    Xf = 0.3 * sp.cos(th) + 0.1 * sp.sin(2 * th) + 0.05 * t
    Uf = 0.2 * sp.sin(th) + 0.15 * sp.cos(2 * th) + 0.02 * t ** 2
    out = []
    for key in (Xtt, Utt):
        e = sol[key].subs({X: Xf, U: Uf}).doit()
        e = e.subs(t, tv)
        out.append(sp.lambdify(th, e, "numpy"))
    N = 64; thv = TWOPI * np.arange(N) / N; k1, k2 = _k(N)
    fX = sp.lambdify((t, th), Xf, "numpy"); fU = sp.lambdify((t, th), Uf, "numpy")
    fXt = sp.lambdify((t, th), sp.diff(Xf, t), "numpy"); fUt = sp.lambdify((t, th), sp.diff(Uf, t), "numpy")
    T = 1.3
    f = lift.derivs(thv, fX(T, thv) + 0 * thv, fU(T, thv) + 0 * thv, fXt(T, thv) + 0 * thv, fUt(T, thv) + 0 * thv, k1, k2)
    a1, a2 = lift.accel_state(T, f)
    return max(np.max(np.abs(a1 - out[0](thv))), np.max(np.abs(a2 - out[1](thv))))


def part_2():
    print("\n=== PART 2: evolving the Nil and Sol stacks ===")
    for lift in (NilLift(), SolLift()):
        err = symbolic_rhs_test(lift)
        check(f"X6 {lift.name} lift: the code's accelerations equal sympy's, derived independently from the "
              "field equations", err, 0, 1e-10)
    t_eval = np.unique(np.concatenate([np.geomspace(T_MIN, T0, 50), np.linspace(T0, T_MAX, 221)]))
    out = {}
    # exact uniform solutions
    nil, sol = NilLift(), SolLift()
    U0 = evolve(nil, 32, t_eval, eps=0.0)
    ex = nil_uniform(U0["t"][:, None], U0["th"][None, :])[0]
    check("X7 Nil: the evolution reproduces the exact bounce solution Im tau = t cosh(E ln(t/t_b))/(2 pi E)",
          np.max(np.abs(U0["X"] - ex)), 0, 1e-9)
    V0 = evolve(sol, 32, t_eval, eps=0.0)
    check("X8 Sol: the uniform-gradient stack stays exactly static (layer moduli frozen, the universe "
          "expands)", max(np.max(np.abs(V0["X"] - V0["X"][0])), np.max(np.abs(V0["U"]))), 0, 1e-10)
    for lift, inv_idx, inv_name, nm in ((nil, 1, "A (shift of Re tau)", "Nil"), (sol, 2, "B' (dilation in the M frame)", "Sol")):
        S = evolve(lift, 256, t_eval); S2 = evolve(lift, 512, t_eval)
        err = max(np.max(np.abs(S2["X"][:, ::2] - S["X"])), np.max(np.abs(S2["U"][:, ::2] - S["U"])))
        RESULTS[f"{nm}_convergence"] = float(err)
        check(f"X9 {nm}: spectral convergence N = 256 vs 512 over t in [{T_MIN}, {T_MAX}]", err, 0, 1e-8)
        ch = np.array([charges(lift, S, i) for i in range(len(S["t"]))])
        check(f"X10 {nm}: gluing constraint K = 0 for all t", np.max(np.abs(ch[:, 0])), 0, 1e-9)
        check(f"X11 {nm}: the charge {inv_name} commuting with the gluing is conserved",
              np.max(np.abs(ch[:, inv_idx] - ch[0, inv_idx])), 0, 1e-8)
        others = [j for j in (1, 2, 3) if j != inv_idx]
        dr = [float(np.max(np.abs(ch[:, j] - ch[0, j]))) for j in others]
        RESULTS[f"{nm}_broken_charge_drifts"] = dr
        check(f"X12 {nm}: the other two charges are not conserved (the gluing breaks them; drift > 0.05)",
              float(min(dr) > 0.05), 1.0, 0)
        tau = np.array([physical_tau(lift, S, i) for i in range(len(S["t"]))])
        RESULTS[f"{nm}_tau_range"] = {"ReTau": [float(tau.real.min()), float(tau.real.max())],
                                      "ImTau": [float(tau.imag.min()), float(tau.imag.max())]}
        # the gluing in the physical frame: continue the lift one period and compare with A tau(0)
        N = len(S["th"]); k1, k2 = _k(N)
        i = 100
        f2 = lift.derivs(S["th"] + TWOPI, S["X"][i], S["U"][i], S["Xt"][i], S["Ut"][i], k1, k2)
        tau2 = f2[1] + 1j * np.exp(-f2[0])
        if nm == "Sol":
            tau2 = M_sol_inv(tau2)
        check(f"X13 {nm}: physical gluing tau(theta + 2pi) = A tau(theta) holds on the evolved stack",
              np.max(np.abs(tau2 - mobius(lift.A, tau[i]))), 0, 1e-10)
        out[nm] = (lift, S, tau)
    return out, U0, V0


# ---------------------------------------------------------------------------
# PART 3. Colours across the glue: Y_top = (c tau + d)^3 Y_bottom
# ---------------------------------------------------------------------------
def part_3(out):
    print("\n=== PART 3: the author's colouring across the glue ===")
    for nm, A in (("Nil", A_NIL), ("Sol", A_SOL)):
        lift, S, tau = out[nm]
        a, b, c, d = A
        worst = 0
        for i in (20, 120, 250):
            tb = tau[i, 0]; tt = mobius(A, tb)
            for z0 in (0.11 + 0.21j, -0.31 + 0.05j, 0.27 - 0.17j):
                z = reduce_cell(z0.real + z0.imag * tb, tb)
                Yb = complex(wp_prime(z, tb)); Yt = complex(wp_prime(reduce_cell(z / (c * tb + d), tt), tt))
                worst = max(worst, abs(Yt - (c * tb + d) ** 3 * Yb) / abs(Yt))
        check(f"X14 {nm} glue: Y_top = (c tau + d)^3 Y_bottom at the same physical point "
              f"({'= Y_bottom: the colours pass the Dehn twist unchanged' if nm == 'Nil' else 'colour wheel turns by 3 arg(tau + 1)'})",
              worst, 0, 1e-8)
        fb, ft = area_fractions(tau[120, 0]), area_fractions(mobius(A, tau[120, 0]))
        RESULTS[f"{nm}_glue_fractions_bottom_top"] = [fb.tolist(), ft.tolist()]
        if nm == "Nil":
            check("X15 Nil: colour fractions are equal on both sides of the glue", np.max(np.abs(fb - ft)), 0, 2e-3)
        else:
            rot = np.degrees(3 * np.angle(tau[:, 0] + 1))
            RESULTS["Sol_glue_rotation_deg"] = [float(rot.min()), float(rot.max())]


# ---------------------------------------------------------------------------
# PART 4. Figures
# ---------------------------------------------------------------------------
def positions(lift, S, i, nl=8):
    P, Q, Pt, Qt, Pth, Qth = frame_fields(lift, S, i)[:6]
    t = S["t"][i]
    lth = 2 * t * (Pt * Pth + np.exp(2 * P) * Qt * Qth)
    th = np.append(S["th"], TWOPI)
    lam = S["lam0"][i] + cumulative_trapezoid(np.append(lth, lth[0]), th, initial=0)
    z = cumulative_trapezoid(np.exp(lam / 4) * t ** -0.25, th, initial=0)
    N = len(S["th"])
    idx = (np.arange(nl + 1) * N) // nl
    return idx, z[idx] / z[-1]


def draw_stack(ax, lift, S, tau, i, height=15.0):
    idx, zs = positions(lift, S, i)
    N = len(S["th"])
    for k, (j, z0) in enumerate(zip(idx, zs * height)):
        tv = tau[i, j] if j < N else mobius(lift.A, tau[i, 0])
        u, v, Rh, C = layer_colours_tau(tv)
        r = 0.8 / math.sqrt(Rh); R = Rh * r
        X = (R + r * np.cos(u)) * np.cos(v); Y = (R + r * np.cos(u)) * np.sin(v); Z = z0 + r * np.sin(u)
        ax.plot_surface(X, Y, Z, facecolors=COLORS[C], rstride=1, cstride=1, linewidth=0, antialiased=False,
                        shade=True, alpha=0.5 if k == len(idx) - 1 else 1.0)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_zlim(-0.8, height + 0.8)
    ax.set_box_aspect((1, 1, 3.2), zoom=1.0); ax.view_init(elev=22, azim=-60); ax.set_axis_off()


def part_4(out, U0):
    print("\n=== PART 4: figures ===")
    # X1: the Nil bounce and the Sol static stack, homogeneous solutions
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    t = np.geomspace(0.05, 200, 600)
    y = t * np.cosh(E_NIL * np.log(t / TB_NIL)) / (TWOPI * E_NIL)
    ax[0].loglog(t, y, lw=2); ax[0].loglog(t, y[0] * (t / t[0]) ** (1 - E_NIL), "--", lw=1, label=f"Kasner beta = {E_NIL - 1}")
    ax[0].loglog(t, y[-1] * (t / t[-1]) ** (1 + E_NIL), ":", lw=1.5, label=f"Kasner beta = {-E_NIL - 1}")
    ax[0].axvline(TB_NIL, color="grey", lw=0.6); ax[0].legend(fontsize=8)
    ax[0].set_xlabel("t"); ax[0].set_ylabel("Im tau of every layer")
    ax[0].set_title("Nil: the Dehn twist makes every layer bounce\nbeta -> -2 - beta (Gowdy/BKL curvature bounce)", fontsize=10)
    beta = np.gradient(-np.log(y), np.log(t))
    ax[1].semilogx(t, beta, lw=2); ax[1].axhline(-1, color="grey", lw=0.6)
    ax[1].set_xlabel("t"); ax[1].set_ylabel("beta = dP / d ln t"); ax[1].set_title("Kasner exponent through the bounce", fontsize=10)
    th = np.linspace(0, TWOPI, 200)
    tp = 1j * np.exp(SolLift.a * th)
    tau = M_sol_inv(tp)
    xs = np.linspace(-1 / PHI, PHI, 400); r0 = (PHI + 1 / PHI) / 2; c0 = (PHI - 1 / PHI) / 2
    ax[2].plot(xs, np.sqrt(np.maximum(r0 ** 2 - (xs - c0) ** 2, 0)), color="grey", lw=0.8, label="geodesic from -1/phi to phi")
    ax[2].plot(tau.real, tau.imag, lw=3, label="layers 0 -> 2 pi")
    ax[2].plot(tau.real[[0, -1]], tau.imag[[0, -1]], "ko", ms=4)
    ax[2].annotate("top = H(bottom)", (tau.real[-1], tau.imag[-1]), fontsize=8, xytext=(5, 5), textcoords="offset points")
    ax[2].set_aspect("equal"); ax[2].set_xlabel("Re tau"); ax[2].set_ylabel("Im tau"); ax[2].legend(fontsize=8, loc="lower center")
    ax[2].set_title("Sol: static layers spread along the axis of H\n(one hyperbolic step ln k = 4 ln phi per turn)", fontsize=10)
    fig.tight_layout(rect=(0, 0.02, 1, 1)); _credit(fig)
    fig.savefig(os.path.join(FIG, "X1_nil_bounce_sol_axis.png"), dpi=140); plt.close(fig)

    # X2: the evolved stacks in the upper half plane, with their glued images
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.2))
    for a_, nm in zip(ax, ("Nil", "Sol")):
        lift, S, tau = out[nm]
        for tv, col in ((0.5, "#1f6fb2"), (2.0, "#2a9d8f"), (8.0, "#e07b39")):
            i = int(np.argmin(abs(S["t"] - tv)))
            cur = np.append(tau[i], mobius(lift.A, tau[i, 0]))
            a_.plot(cur.real, cur.imag, color=col, lw=2, label=f"t = {S['t'][i]:.1f}")
            a_.plot([cur.real[0], cur.real[-1]], [cur.imag[0], cur.imag[-1]], "o", color=col, ms=4)
        a_.set_xlabel("Re tau"); a_.set_ylabel("Im tau"); a_.legend(fontsize=8)
        a_.set_title(f"{nm}: each stack is a curve from tau_bottom to "
                     f"{'tau_bottom + 1' if nm == 'Nil' else 'H(tau_bottom)'}", fontsize=10)
    fig.tight_layout(); _credit(fig)
    fig.savefig(os.path.join(FIG, "X2_nil_sol_curves.png"), dpi=140); plt.close(fig)

    # X3: colours across the glue
    fig, ax = plt.subplots(2, 2, figsize=(11, 7))
    for r_, nm in enumerate(("Nil", "Sol")):
        lift, S, tau = out[nm]
        i = int(np.argmin(abs(S["t"] - 2.0)))
        tb = tau[i, 0]; tt = mobius(lift.A, tb)
        flat_cell(ax[r_, 0], tb, title=f"{nm}, t = {S['t'][i]:.1f}: bottom layer\ntau = {tb.real:+.2f}{tb.imag:+.2f}i")
        c, d = lift.A[2], lift.A[3]
        flat_cell(ax[r_, 1], tt, title=f"top layer (glued) tau = {tt.real:+.2f}{tt.imag:+.2f}i\n"
                  + ("same lattice, colours unchanged" if nm == "Nil" else
                     f"colours turned 3 arg(tau+1) = {math.degrees(3 * np.angle(c * tb + d)):.0f} deg"))
        for a_ in ax[r_]:
            a_.set_xlim(-1.45, 1.45); a_.set_ylim(-0.75, 0.75)
    fig.suptitle("The author's colouring across the glue: Y_top = (c tau + d)^3 Y_bottom", fontsize=11)
    fig.tight_layout(rect=(0, 0.02, 1, 0.95), h_pad=3); _credit(fig)
    fig.savefig(os.path.join(FIG, "X3_glue_colours_nil_sol.png"), dpi=140); plt.close(fig)

    # X4: 3D stacks
    fig = plt.figure(figsize=(15, 9))
    for k, (nm, tv) in enumerate((("Nil", 0.5), ("Nil", 3.0), ("Nil", 11.0), ("Sol", 1.0), ("Sol", 11.0))):
        lift, S, tau = out[nm]
        i = int(np.argmin(abs(S["t"] - tv)))
        a_ = tall_axes(fig, 0.1 + 0.2 * k, 0.03, 0.85); draw_stack(a_, lift, S, tau, i)
        fig.text(0.1 + 0.2 * k, 0.88, f"{nm}\nt = {S['t'][i]:.2f}", ha="center", fontsize=10)
    fig.suptitle("Torus stacks glued by a Dehn twist (Nil) and by the golden hyperbolic map (Sol); "
                 "translucent top = bottom layer seen through the gluing", fontsize=10)
    _credit(fig)
    fig.savefig(os.path.join(FIG, "X4_nil_sol_stacks.png"), dpi=140); plt.close(fig)

    # X5: animation, Nil and Sol side by side
    fig = plt.figure(figsize=(8, 9))
    axs = [tall_axes(fig, 0.27, 0.05, 0.86), tall_axes(fig, 0.73, 0.05, 0.86)]
    ttl = fig.text(0.5, 0.965, "", ha="center", fontsize=10)
    S0 = out["Nil"][1]
    frames = np.unique(np.concatenate([np.arange(0, 50, 3), np.arange(50, len(S0["t"]), 5)]))

    def frame(k):
        for a_, nm in zip(axs, ("Nil", "Sol")):
            lift, S, tau = out[nm]
            a_.cla(); a_.set_facecolor("none"); draw_stack(a_, lift, S, tau, frames[k])
        ttl.set_text(f"Nil (left) and Sol (right) torus stacks   t = {S0['t'][frames[k]]:.2f}")
        return []
    _credit(fig, wrap=True)
    animation.FuncAnimation(fig, frame, frames=len(frames), blit=False).save(
        os.path.join(FIG, "X5_nil_sol_stacks.gif"), writer=animation.PillowWriter(fps=8))
    plt.close(fig)
    print("   wrote X1-X4 png and X5 gif")


if __name__ == "__main__":
    part_1()
    out, U0, V0 = part_2()
    part_3(out)
    if "--no-figures" not in sys.argv:
        part_4(out, U0)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "nil_sol_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
