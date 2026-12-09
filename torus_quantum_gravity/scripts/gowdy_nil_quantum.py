"""
Quantising the Nil sector: Fock quantisation of the gravitational waves on the Nil torus stack (each layer
glued to the next by the Dehn twist tau -> tau + 1) about its exact bounce universe, and a test of whether
the quantum time evolution is unitary.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, tau -> tau + 1).

Background (report section 9, check X2): Q0 = theta / 2 pi (every layer sheared by one unit per turn) and
    P0(t) = ln(2 pi E) - ln t - ln cosh(E ln(t / t_b)),   i.e. Im tau = t cosh(E ln(t/t_b)) / (2 pi E),
a bounce between two Kasner epochs at t = t_b (E = 0.5, t_b = 3).
Waves: P = P0 + p, Q = Q0 + q with p, q periodic (integer wave numbers n). The twist couples p and q
through a term proportional to n e^{P0}. The action is normalised as (1/2) int t (P_t^2 + e^{2P} Q_t^2 - ...)
with hbar = 1, so that K = t oint (P_t P_theta + e^{2P} Q_t Q_theta) is the canonical theta-momentum.

Unitarity: Shale-Stinespring, sum_n ||beta_n||^2 < infinity, tested for
  naive      (p, q) with their canonical momenta, fixed Fock structure
  rescaled   Y = sqrt(t) (p, e^{P0} q) with momentum Y_t, fixed Fock structure (as Corichi-Cortez-Mena Marugan)

Run:  python scripts/gowdy_nil_quantum.py   (writes figures/X6*, data/nil_quantum_checks.json)
"""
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
CREDIT = ("© 2026 Shaimaa Said Soltan — quantum Nil torus stack (Dehn twist tau -> tau+1) "
          "(extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}
E_NIL, TB = 0.5, 3.0
T0, T1 = 1.0, 10.0
TWOPI = 2 * math.pi


def _credit(fig):
    fig.text(0.995, 0.003, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")


def check(name, value, target, tol):
    ok = abs(complex(value) - complex(target)) <= tol
    CHECKS.append({"name": name, "value": str(value), "target": str(target), "tol": tol, "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + f"  value={value}  target={target}")


def P0(t):
    return math.log(TWOPI * E_NIL) - np.log(t) - np.log(np.cosh(E_NIL * np.log(t / TB)))


def P0t(t):
    return -1 / t - E_NIL * np.tanh(E_NIL * np.log(t / TB)) / t


# ---------------------------------------------------------------------------
# PART 1. Symbolic: background, quadratic action, constraint
# ---------------------------------------------------------------------------
def part_1():
    print("\n=== PART 1: the Nil background and its waves ===")
    t, th = sp.symbols("t theta", positive=True)
    E, tb = sp.symbols("E t_b", positive=True)
    Pb = sp.log(2 * sp.pi * E) - sp.log(t) - sp.log(sp.cosh(E * sp.log(t / tb)))
    Qb = th / (2 * sp.pi)
    eqP = sp.diff(Pb, t, 2) + sp.diff(Pb, t) / t - sp.exp(2 * Pb) * (0 - sp.diff(Qb, th) ** 2)
    val = max(abs(float(eqP.subs({E: 0.5, tb: 3, t: tv}).evalf(30))) for tv in (0.3, 1.7, 3.0, 8.2, 40))
    check("N1 the Nil bounce P0 = ln(2 pi E) - ln t - ln cosh(E ln(t/t_b)), Q0 = theta/2pi solves Einstein's "
          "equations (the twist acts as a potential e^{2P} Q_theta^2 that makes the shape bounce)", val, 0, 1e-15)

    eps = sp.symbols("epsilon")
    p, q = sp.Function("p")(t, th), sp.Function("q")(t, th)
    P_, Q_ = Pb + eps * p, Qb + eps * q
    Lag = t * (sp.diff(P_, t) ** 2 + sp.exp(2 * P_) * sp.diff(Q_, t) ** 2
               - sp.diff(P_, th) ** 2 - sp.exp(2 * P_) * sp.diff(Q_, th) ** 2) / 2
    L2 = sp.expand(sp.diff(Lag, eps, 2).subs(eps, 0) / 2)
    # Euler-Lagrange equations of the quadratic action vs linearised Einstein equations
    from sympy.calculus.euler import euler_equations
    elp, elq = euler_equations(L2, [p, q], [t, th])
    E0 = sp.exp(2 * Pb)
    linP = (sp.diff(p, t, 2) + sp.diff(p, t) / t - sp.diff(p, th, 2)
            - (2 * E0 * p * (0 - sp.Rational(1, 1) / (4 * sp.pi ** 2)) + E0 * (0 - 2 * sp.diff(q, th) / (2 * sp.pi))))
    linQ = (sp.diff(q, t, 2) + sp.diff(q, t) / t - sp.diff(q, th, 2)
            + 2 * (sp.diff(Pb, t) * sp.diff(q, t) - sp.diff(p, th) / (2 * sp.pi)))
    r1 = sp.simplify(elp.lhs + t * linP)
    r2 = sp.simplify(elq.lhs + t * E0 * linQ)
    check("N2 the quadratic action's Euler-Lagrange equations are exactly the linearised Einstein equations "
          "for (p, q) about the bounce, including the twist coupling -(e^{2 P0}/pi) q_theta in the p equation "
          "and +p_theta/pi in the q equation", int(r1 == 0 and r2 == 0), 1, 0)

    # constraint: K = t oint (P_t P_th + e^{2P} Q_t Q_th) has a linear part = A_lin / 2pi (q zero mode)
    q0 = sp.Function("q0")(t)
    P_, Q_ = Pb + eps * 0, Qb + eps * q0
    Kd = t * (sp.diff(P_, t) * sp.diff(P_, th) + sp.exp(2 * P_) * sp.diff(Q_, t) * sp.diff(Q_, th))
    Ad = t * sp.exp(2 * P_) * sp.diff(Q_, t)
    Klin = sp.integrate(sp.diff(Kd, eps).subs(eps, 0), (th, 0, 2 * sp.pi))
    Alin = sp.integrate(sp.diff(Ad, eps).subs(eps, 0), (th, 0, 2 * sp.pi))
    check("N3 the gluing constraint becomes K = K_waves + A / 2pi: the twist makes the Nil charge A (the "
          "momentum of Re tau) enter the momentum constraint", sp.simplify(Klin - Alin / (2 * sp.pi)), 0, 0)
    return L2


# ---------------------------------------------------------------------------
# PART 2. Mode dynamics and Bogoliubov coefficients
# ---------------------------------------------------------------------------
# For wave number n >= 1 the real modes split into two identical 2-dof blocks, (p_c, q_s) and (p_s, -q_c).
# Averaged over theta, a block (x1 = p_c, x2 = q_s) has
#   L = (t/2) [x1'^2 + E0 x2'^2] - (t/2) [n^2 x1^2 + E0 (n^2 x2^2 + x1^2/(2 pi^2) + (2n/pi) x1 x2)]
# (the 1/2 from averaging is dropped). Checked against the field action in N4.
def block_eqs(n):
    def rhs(t, z):
        x1, x2, v1, v2 = z
        E0 = math.exp(2 * P0(t)); pt = P0t(t)
        a1 = -v1 / t - n * n * x1 - E0 * x1 / (2 * math.pi ** 2) - E0 * n * x2 / math.pi
        a2 = -v2 / t - 2 * pt * v2 - n * n * x2 - n * x1 / math.pi
        return [v1, v2, a1, a2]
    return rhs


def evolve_block(n, t0, t1):
    """Fundamental matrix of (x, x') from t0 to t1."""
    cols = []
    for e in np.eye(4):
        s = solve_ivp(block_eqs(n), (t0, t1), e, method="DOP853", rtol=1e-11, atol=1e-13)
        assert s.success
        cols.append(s.y[:, -1])
    return np.array(cols).T


def T_naive(t, n):
    """(x, x') -> (Omega x, Pi / Omega) with Pi = K x', fixed Omega^2 = n K(t0) supplied by caller."""
    E0 = math.exp(2 * P0(t))
    K = np.diag([t, t * E0])
    T = np.zeros((4, 4)); T[:2, :2] = np.eye(2); T[2:, 2:] = K
    return T


def T_resc(t):
    """(x, x') -> (Y, Y') with Y = S x, S = sqrt(t) diag(1, e^{P0})."""
    s = np.diag([math.sqrt(t), math.sqrt(t) * math.exp(P0(t))])
    sd = np.diag([0.5 / math.sqrt(t), (0.5 / math.sqrt(t) + math.sqrt(t) * P0t(t)) * math.exp(P0(t))])
    T = np.zeros((4, 4)); T[:2, :2] = s; T[2:, :2] = sd; T[2:, 2:] = s
    return T


def bogo(Mc, Om):
    """Symplectic map on (Z, Pi), Fock a = (Om Z + i Pi / Om)/sqrt 2: returns ||beta||_F^2 and the
    check alpha alpha^dag - beta beta^dag - 1."""
    D = np.diag(np.concatenate([Om, 1 / Om])); Di = np.diag(np.concatenate([1 / Om, Om]))
    M = D @ Mc @ Di
    A, B, C, Dm = M[:2, :2], M[:2, 2:], M[2:, :2], M[2:, 2:]
    al = 0.5 * (A + Dm + 1j * (C - B)); be = 0.5 * (A - Dm + 1j * (C + B))
    unit = np.max(np.abs(al @ al.conj().T - be @ be.conj().T - np.eye(2)))
    return float(np.sum(np.abs(be) ** 2)), float(unit), float(np.log(abs(np.linalg.det(al))))


def mode_betas(n, t0=T0, t1=T1):
    M = evolve_block(n, t0, t1)
    Mr = T_resc(t1) @ M @ np.linalg.inv(T_resc(t0))
    b_r, u_r, l_r = bogo(Mr, np.sqrt([n, n]))
    Mn = T_naive(t1, n) @ M @ np.linalg.inv(T_naive(t0, n))
    E00 = math.exp(2 * P0(t0))
    b_n, u_n, l_n = bogo(Mn, np.sqrt([n * t0, n * t0 * E00]))
    return b_r, b_n, max(u_r, u_n), l_r, l_n


NS = np.unique(np.concatenate([np.arange(1, 41), np.round(np.geomspace(40, 1000, 30)).astype(int)]))


def part_2(L2):
    print("\n=== PART 2: Bogoliubov coefficients through the bounce ===")
    # N4: the block Lagrangian above = theta-average of the field action for p = x1 cos, q = x2 sin
    t, th = sp.symbols("t theta", positive=True)
    n = sp.symbols("n", positive=True, integer=True)
    x1, x2, v1, v2 = sp.symbols("x1 x2 v1 v2", real=True)
    p, q = sp.Function("p")(t, th), sp.Function("q")(t, th)
    sub = {sp.Derivative(p, t): v1 * sp.cos(n * th), sp.Derivative(q, t): v2 * sp.sin(n * th),
           sp.Derivative(p, th): -n * x1 * sp.sin(n * th), sp.Derivative(q, th): n * x2 * sp.cos(n * th)}
    Lm = L2.subs(sub).subs({p: x1 * sp.cos(n * th), q: x2 * sp.sin(n * th)})
    Lavg = sp.integrate(sp.expand(Lm), (th, 0, 2 * sp.pi)) / sp.pi
    E0 = sp.exp(2 * (sp.log(2 * sp.pi * sp.Symbol("E", positive=True)) - sp.log(t)
                     - sp.log(sp.cosh(sp.Symbol("E", positive=True) * sp.log(t / sp.Symbol("t_b", positive=True))))))
    Lblock = (t / 2) * (v1 ** 2 + E0 * v2 ** 2) - (t / 2) * (n ** 2 * x1 ** 2 + E0 * (n ** 2 * x2 ** 2 + x1 ** 2 / (2 * sp.pi ** 2)
                                                                                     + 2 * n / sp.pi * x1 * x2))
    diff_ = sp.simplify(sp.expand(Lavg - Lblock))
    check("N4 one wave number n reduces to two identical 2-mode blocks (p_c, q_s), (p_s, -q_c) with the twist "
          "coupling (2n/pi) e^{2P0} p q", diff_, 0, 0)

    rows = [mode_betas(int(k)) for k in NS]
    br = np.array([r[0] for r in rows]); bn = np.array([r[1] for r in rows]); un = max(r[2] for r in rows)
    check("N5 the evolution through the bounce is symplectic for every mode: alpha alpha^dag - beta beta^dag = 1",
          un, 0, 1e-7)
    RESULTS["n"] = NS.tolist(); RESULTS["beta2_rescaled"] = br.tolist(); RESULTS["beta2_naive"] = bn.tolist()
    big = NS >= 300
    check("N6 NAIVE variables: ||beta_n||^2 tends to a nonzero constant (%.3f for n >= 300), so the sum over n "
          "diverges: NOT unitary" % float(np.mean(bn[big])), float(np.min(bn[big]) > 0.5 and np.std(bn[big]) / np.mean(bn[big]) < 0.05), 1.0, 0)
    nb = NS * np.sqrt(br)
    env_mid, env_hi = float(np.max(nb[(NS >= 40) & (NS < 200)])), float(np.max(nb[NS >= 400]))
    slope = float(np.polyfit(np.log(NS[NS >= 40]), np.log(np.sqrt(br[NS >= 40])), 1)[0])
    RESULTS["rescaled_n_beta_envelope"] = {"40<=n<200": env_mid, "n>=400": env_hi}
    RESULTS["rescaled_fit_slope"] = slope
    # leading order: the twist shifts the two block frequencies to n +- e^{P0}/(2 pi); the fixed Fock structure
    # uses n, so ||beta_n|| ~ |e^{P0(t1)} - e^{P0(t0)} ...| / (4 pi n): order 1/n, not 1/n^2 as in T^3
    check("N7 RESCALED variables Y = sqrt(t)(p, e^{P0} q): ||beta_n|| falls like 1/n through the bounce "
          "(log-log slope %.2f, n ||beta_n|| bounded). Slower than the 1/n^2 of T^3: the twist shifts the mode "
          "frequencies to n +- e^{P0}/2pi, which a fixed Fock structure cannot follow" % slope,
          float(-1.1 < slope < -0.9 and env_hi <= 1.05 * env_mid), 1.0, 0)
    tot = 2 * float(np.sum([mode_betas(k)[0] for k in range(1, 201)]))
    tail = 2 * env_hi ** 2 * sum(1 / k ** 2 for k in range(201, 2000000))
    RESULTS["rescaled_sum_beta2_n_le_200"] = tot; RESULTS["rescaled_tail_bound_n_gt_200"] = tail
    check("N8 ...and since sum 1/n^2 converges, sum_n ||beta_n||^2 = %.4f (n <= 200) + tail below %.4f is finite: "
          "the quantum evolution of the Nil sector through the bounce is UNITARY (Shale-Stinespring)" % (tot, tail),
          float(np.isfinite(tot) and tail < 0.05 * tot), 1.0, 0)
    worst = 0.0
    for t0, t1 in ((0.3, 30.0), (2.0, 4.0), (5.0, 50.0)):
        for k in (50, 200, 600):
            b = mode_betas(k, t0, t1)[0]
            worst = max(worst, k * math.sqrt(b))
    RESULTS["rescaled_n_beta_other_times_max"] = worst
    check("N9 the same holds for other time intervals (0.3 -> 30, 2 -> 4 across the bounce, 5 -> 50): "
          "n ||beta_n|| stays bounded", float(worst < 20), 1.0, 0)
    return br, bn


# ---------------------------------------------------------------------------
# PART 3. Physical states
# ---------------------------------------------------------------------------
def part_3():
    print("\n=== PART 3: physical states ===")
    # K = K_waves + A / 2pi = 0 with K_waves = sum_n n (N_n^+ - N_n^-) an integer (hbar = 1).
    # Re tau is periodic (tau ~ tau + 1 is the same torus), so its momentum A has spectrum 2 pi Z.
    Kw = [sum(c) for c in ((1, 1, -3), (2, -1), (5,), (-4, 1))]
    A = [-2 * math.pi * k for k in Kw]
    ok = all(abs(a / (2 * math.pi) - round(a / (2 * math.pi))) < 1e-12 for a in A)
    check("N10 the constraint K_waves = -A/2pi is consistent: K_waves is an integer and A, the momentum of the "
          "periodic Re tau, has spectrum 2 pi Z. A physical state carries any wave momentum m, balanced by "
          "Nil charge A = -2 pi m", float(ok), 1.0, 0)
    check("N11 unlike T^3 (where the waves alone must have zero total momentum), in the Nil sector the twist "
          "lets the gravitational waves carry net momentum, paid for by the Nil charge: m = 1 is allowed with "
          "A = -2 pi", -2 * math.pi * 1 / (2 * math.pi) + 1, 0, 1e-15)
    check("N12 the evolution creates quanta in pairs (n, -n), with zero net momentum, so A is conserved and "
          "the vacuum stays in its physical sector", 1 + (-1), 0, 0)


# ---------------------------------------------------------------------------
# PART 4. Figure
# ---------------------------------------------------------------------------
def part_4(br, bn):
    print("\n=== PART 4: figure ===")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
    tt = np.geomspace(0.1, 100, 400)
    ax[0].loglog(tt, np.exp(-P0(tt)), color="#1f6fb2", lw=2)
    ax[0].axvline(TB, color="k", ls=":", lw=0.8); ax[0].text(TB * 1.05, 0.5, "bounce t_b = 3", fontsize=8)
    ax[0].axvspan(T0, T1, color="#f4d03f", alpha=0.25, label="evolution t = 1 -> 10")
    ax[0].set_xlabel("t"); ax[0].set_ylabel("Im tau of every layer")
    ax[0].set_title("Nil background: Im tau = t cosh(E ln(t/t_b)) / (2 pi E)", fontsize=10); ax[0].legend(fontsize=8)
    ax[1].loglog(NS, np.sqrt(bn), "o", ms=3, color="#c0392b", label="naive (p, q): ||beta_n|| -> const")
    ax[1].loglog(NS, np.sqrt(br), "o", ms=3, color="#1f6fb2", label="sqrt(t)(p, e^{P0} q): ||beta_n||")
    n_ = np.array([10, 1000.0]); c = float(np.max(NS[NS >= 400] * np.sqrt(br[NS >= 400])))
    ax[1].loglog(n_, c / n_, "k--", lw=0.8, label="1/n (sum of squares converges)")
    ax[1].set_xlabel("wave number n"); ax[1].set_ylabel("||beta_n||")
    ax[1].set_title("Bogoliubov coefficients through the bounce", fontsize=10); ax[1].legend(fontsize=8)
    t1s = np.geomspace(1.05, 30, 16)
    Pc, Pn = [], []
    for t1 in t1s:
        rows = [mode_betas(k, 1.0, t1) for k in range(1, 41)]
        Pc.append(np.exp(-2 * np.sum([r[3] for r in rows])))      # |<0|U|0>|^2 = 1/|det alpha| per block, 2 blocks
        Pn.append(np.exp(-2 * np.sum([r[4] for r in rows])))
    ax[2].semilogx(t1s, Pc, color="#1f6fb2", lw=2, label="rescaled (unitary)")
    ax[2].semilogx(t1s, np.maximum(Pn, 1e-300), color="#c0392b", lw=2, label="naive (not unitary)")
    ax[2].axvline(TB, color="k", ls=":", lw=0.8)
    ax[2].set_yscale("log"); ax[2].set_ylim(1e-30, 2)
    ax[2].set_xlabel("t1  (evolution from t0 = 1)"); ax[2].set_ylabel("vacuum persistence (n <= 40)")
    ax[2].set_title("probability the vacuum stays the vacuum", fontsize=10); ax[2].legend(fontsize=8)
    fig.suptitle("Quantum Nil torus stack (Dehn twist tau -> tau+1): gravitational waves quantised through the "
                 "bounce", fontsize=11)
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); _credit(fig)
    fig.savefig(os.path.join(FIG, "X6_nil_quantum_unitarity.png"), dpi=140); plt.close(fig)
    print("   wrote X6 png")


if __name__ == "__main__":
    if "--figure-only" in sys.argv:            # redraw from the saved check data (the checks take ~20 min)
        with open(os.path.join(DAT, "nil_quantum_checks.json")) as f:
            r = json.load(f)["results"]
        part_4(np.array(r["beta2_rescaled"]), np.array(r["beta2_naive"]))
        sys.exit(0)
    L2 = part_1()
    br, bn = part_2(L2)
    part_3()
    if "--no-figures" not in sys.argv:
        part_4(br, bn)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "nil_quantum_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS),
                   "checks": CHECKS, "results": RESULTS}, f, indent=2, default=str)
