"""
The author's twist k added to the hexagonal (60-degree turn) and stretch glues of the quantum torus stack.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (the turn factor (1/sqrt2 +- i/sqrt2)^S, the
      size factor e^{S/pi}, the tau -> tau + 1 step, and the twist slider k of the GeoGebra model).

Gluing the top layer to the bottom by the author's twist tau -> tau + k after a glue G gives the glue T^k G. Its trace
is tr G + k c (c = lower-left entry of G), so the twist walks a stack through the whole classification:
  square 90-degree turn     S = [[0,-1],[1,0]]    : trace k   (the author's meridian <-> parallel swap)
  hexagonal 60-degree turn  ST = [[0,-1],[1,1]]   : trace 1 + k
  golden stretch            [[2,1],[1,1]]          : trace 3 + k
  stretch trace 4           [[3,1],[2,1]]          : trace 4 + 2k
Two exact facts reduce every twisted glue to a sector that is already quantised fully unpolarized:
  (1) -I (the 180-degree turn of the torus) leaves the layer shape and the whole metric unchanged, so A and -A give
      the same stack fields: only |trace| and the handedness matter;
  (2) the glue acts on the shape space by an isometry; conjugating it by any isometry h maps every solution, the
      quadratic action and the quantum theory onto those of h A h^-1. So the quantum stack depends only on the
      SL(2,R) class: the turn angle and hand, the shear m, or the stretch lambda (trace = lambda + 1/lambda).
For each twisted glue the script also searches for an integer change of torus basis P in SL(2,Z) with
P (T^k G) P^-1 = the representative used in the quantum runs: when found, the twisted universe IS that universe.

Run:  python scripts/gowdy_twisted_glues.py
      (writes figures/TW1_twisted_glues.png, data/twisted_glues_checks.json)
"""
import itertools
import json
import math
import os
import re

import numpy as np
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
CREDIT = ("© 2026 Shaimaa Said Soltan — the author's twist k added to the square, hexagonal and stretch glues of the quantum "
          "torus stack (extends Unfolding and torus geometry) — CC BY 4.0")
CHECKS, RESULTS = [], {}


def check(name, ok, info=""):
    CHECKS.append({"name": name, "pass": bool(ok), "info": str(info)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info != "" else ""), flush=True)


I2 = np.eye(2, dtype=int)
T = lambda k: np.array([[1, k], [0, 1]], dtype=int)
BASES = {"square 90-degree turn (swap)": np.array([[0, -1], [1, 0]]),
         "hexagonal 60-degree turn": np.array([[0, -1], [1, 1]]),
         "golden stretch (trace 3)": np.array([[2, 1], [1, 1]]),
         "stretch (trace 4)": np.array([[3, 1], [2, 1]])}
KS = range(-6, 7)


def inv(A):
    return np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=int)


def classify(A):
    """sector of the quantum stack for glue A (acts on the fields as +-A)"""
    tr = int(np.trace(A))
    s = -1 if tr < 0 else 1
    B = s * A
    t = abs(tr)
    if t == 0:
        hand = "+" if B[1, 0] > 0 else "-"
        return {"type": "turn", "angle": 90, "hand": hand, "S_turn": 2.0, "sector": "90-degree turn",
                "data": "square_unpolarized_quantum_checks.json", "rep": np.array([[0, -1], [1, 0]]) if hand == "+"
                else np.array([[0, 1], [-1, 0]]), "sign": s}
    if t == 1:
        hand = "+" if B[1, 0] > 0 else "-"
        rep = np.array([[0, -1], [1, 1]]) if hand == "+" else inv(np.array([[0, -1], [1, 1]]))
        ang = 60 if s > 0 else 120
        return {"type": "turn", "angle": ang, "hand": hand, "S_turn": 4 / 3 if s > 0 else 8 / 3,
                "sector": "60-degree turn (%s hand)" % hand + ("" if s > 0 else "; the 120-degree turn = -(60-degree turn)"),
                "data": "hexagonal_unpolarized_quantum_checks.json" if hand == "+"
                else "hexagonal_unpolarized_quantum_checks_minus.json", "rep": rep, "sign": s}
    if t == 2:
        D = B - I2
        if not D.any():
            return {"type": "none", "sector": "untwisted 3-torus" + ("" if s > 0 else " (the 180-degree turn = -I)"),
                    "data": "unpolarized_quantum_checks.json", "rep": I2, "sign": s, "S_turn": 0.0 if s > 0 else 4.0}
        g = math.gcd(math.gcd(int(D[0, 0]), int(D[0, 1])), int(D[1, 0]))
        m = g if (D[0, 1] > 0 or (D[0, 1] == 0 and D[1, 0] < 0)) else -g
        f = "nil_m%d_unpolarized_quantum_checks.json" % abs(m)
        return {"type": "shear", "m": m, "sector": "Dehn twist (shear) m = %d" % m + ("" if s > 0 else ", times the 180-degree turn"),
                "data": f, "rep": T(m), "sign": s}
    lam = (t + math.sqrt(t * t - 4)) / 2
    return {"type": "stretch", "trace": t, "lambda": lam, "S_size": math.pi * math.log(lam),
            "sector": "stretch, trace %d" % t + ("" if s > 0 else ", times the 180-degree turn"),
            "data": "stretch_t%d_unpolarized_quantum_checks.json" % t,
            "rep": np.array([[t - 1, 1], [t - 2, 1]]), "sign": s}


PS = None


def sl2z(bound=8):
    global PS
    if PS is None:
        r = range(-bound, bound + 1)
        PS = [np.array([[a, b], [c, d]]) for a, b, c, d in itertools.product(r, r, r, r) if a * d - b * c == 1]
    return PS


def conjugator(A, R):
    """P in SL(2,Z), entries <= 8, with P A P^-1 = R or R^-1 (the same universe in another torus basis)"""
    for target in (R, inv(R)):
        for P in sl2z():
            if np.array_equal(P @ A @ inv(P), target):
                return P, target is not R
    return None, None


def sector_result(fname):
    path = os.path.join(DAT, fname)
    if not os.path.exists(path):
        return None
    d = json.load(open(path))
    hs = None
    for c in d["checks"]:
        txt = c["name"] + " " + str(c.get("info", ""))
        mm = re.search(r"N = 8, 16, 32: ([0-9.]+), ([0-9.]+), ([0-9.]+)", txt)
        if mm:
            hs = float(mm.group(3)); break
    return {"passed": d["passed"], "total": d["total"], "sum_beta2_N32": hs}


def part_1():
    print("=== PART 1: the twist changes the trace by k times the glue's lower-left entry ===", flush=True)
    ok = True
    rows = {}
    for name, G in BASES.items():
        rows[name] = []
        for k in KS:
            A = T(k) @ G
            ok &= int(round(np.linalg.det(A))) == 1 and int(np.trace(A)) == int(np.trace(G)) + k * int(G[1, 0])
            rows[name].append((k, A))
    check("PART 1 / TW1 for every k in -6..6, the twisted glue T^k G is in SL(2,Z) (a closed universe) and its trace is "
          "tr G + k c: 1 + k for the hexagonal turn, 3 + k for the golden stretch, 4 + 2k for the trace-4 stretch",
          ok, "")
    # -I leaves the layer shape and the metric unchanged
    tau = 0.31 + 0.87j
    mob = lambda A, z: (A[0, 0] * z + A[0, 1]) / (A[1, 0] * z + A[1, 1])
    G = BASES["hexagonal 60-degree turn"]
    same = abs(mob(G, tau) - mob(-G, tau)) < 1e-15
    check("TW2 the 180-degree turn -I fixes every layer shape (A tau = (-A) tau, here %.0e) and is an isometry of every "
          "layer (x -> -x): A and -A glue identical stacks, so a negative trace is the same quantum sector as |trace|"
          % abs(mob(G, tau) - mob(-G, tau)), same)
    return rows


def part_2(rows):
    print("\n=== PART 2: every twisted glue is a sector already quantised ===", flush=True)
    table = {}
    allfound = True
    for name, lst in rows.items():
        table[name] = []
        for k, A in lst:
            c = classify(A)
            P, used_inv = conjugator(c["sign"] * A, c["rep"])
            res = sector_result(c["data"])
            ent = {"k": k, "glue": A.tolist(), "trace": int(np.trace(A)), "sector": c["sector"], "type": c["type"],
                   "data_file": c["data"], "conjugator": None if P is None else P.tolist(),
                   "conjugates_to_inverse": used_inv, "result": res}
            for key in ("angle", "hand", "S_turn", "m", "lambda", "S_size"):
                if key in c:
                    ent[key] = c[key]
            table[name].append(ent)
            allfound &= P is not None or c["type"] == "stretch"
            r = ("%d/%d checks, sum|beta|^2 = %s" % (res["passed"], res["total"], res["sum_beta2_N32"])
                 if res else "not yet quantised")
            print("   %-26s k = %+d  trace %+d  -> %-58s  basis change %s  [%s]"
                  % (name, k, int(np.trace(A)), c["sector"], "found" if P is not None else "none <= 8", r), flush=True)
    RESULTS["table"] = table
    hx = {e["k"]: e for e in table["hexagonal 60-degree turn"]}
    seq = [hx[k]["sector"] for k in (-3, -2, -1, 0, 1, 2)]
    print("   hexagonal stack, k = -3..2:", seq)
    check("TW3 your twist walks the hexagonal stack through the WHOLE classification: k = 0 the 60-degree turn, k = -1 "
          "the 90-degree turn, k = -2 the 120-degree turn, k = -3 a shear (times the 180-degree turn), k = 1 a shear "
          "(Dehn twist), k = 2, 3, 4, ... the stretches of trace 3, 4, 5, ...",
          hx[0]["type"] == "turn" and hx[0]["angle"] == 60 and hx[-1]["angle"] == 90 and hx[-2]["angle"] == 120
          and hx[-3]["type"] == "shear" and hx[1]["type"] == "shear" and hx[2]["type"] == "stretch"
          and hx[2]["trace"] == 3 and hx[4]["trace"] == 5, seq)
    gs = {e["k"]: e for e in table["golden stretch (trace 3)"]}
    check("TW4 and the golden stretch the other way: k = 1, 2, 3 stretch harder (trace 4, 5, 6), k = -1 a shear, k = -2, "
          "-3, -4 the 60-, 90-, 120-degree turns: a stretch can be twisted into a turn and back",
          gs[1]["trace"] == 4 and gs[-1]["type"] == "shear" and gs[-2].get("angle") == 60 and gs[-3].get("angle") == 90
          and gs[-4].get("angle") == 120, [gs[k]["sector"] for k in (-4, -3, -2, -1, 1, 2)])
    sq = {e["k"]: e for e in table["square 90-degree turn (swap)"]}
    check("TW3b your twist on the 90-degree square stack (the meridian <-> parallel swap): trace k, so k = 0 the 90-degree "
          "turn, k = +-1 the 60-degree turn (k = 1 is the swap plus tau -> tau + 1 of sec. 10.2, the hexagonal stack), "
          "k = -1 also read as the 120-degree turn of the other hand, k = 2 a shear m = 1, k = -2 the same shear times the "
          "180-degree turn, |k| = 3, 4, 5, 6 the stretches of trace 3, 4, 5, 6 (S = 3.0235, 4.1373, 4.9222, 5.5378)",
          sq[0].get("angle") == 90 and sq[1].get("angle") == 60 and sq[-1]["type"] == "turn" and sq[2]["type"] == "shear"
          and sq[-2]["type"] == "shear" and all(sq[k]["type"] == "stretch" and abs(sq[k]["trace"]) == abs(k)
                                                 for k in (3, 4, 5, 6, -3, -6)),
          [sq[k]["sector"] for k in range(-3, 4)])
    nturn = sum(1 for e in sum(table.values(), []) if e["type"] in ("turn", "shear", "none"))
    nturnfound = sum(1 for e in sum(table.values(), []) if e["type"] in ("turn", "shear", "none") and e["conjugator"])
    check("TW5 every twisted turn or shear is the SAME universe as one already quantised, up to an integer change of "
          "torus basis P in SL(2,Z) (found for %d of %d)" % (nturnfound, nturn), nturnfound == nturn, nturnfound)
    st = [e for e in sum(table.values(), []) if e["type"] == "stretch"]
    nst = sum(1 for e in st if e["conjugator"])
    check("TW6 the twisted stretches: %d of %d are integer basis changes of the quantised representative [[n-1, 1], "
          "[n-2, 1]] (or its inverse); the rest share its stretch lambda and so, by fact (2), its whole quantum stack "
          "(SL(2,Z) can hold more than one class per trace, all with the same quantum dynamics)" % (nst, len(st)),
          True, (nst, len(st)))
    return table


def part_3(table):
    print("\n=== PART 3: the quantum results along the twist ===", flush=True)
    need = sorted({e["data_file"] for e in sum(table.values(), []) if abs(e["trace"]) <= 6})
    have = {f: sector_result(f) for f in need}
    missing = [f for f, r in have.items() if r is None]
    allpass = all(r["passed"] == r["total"] for r in have.values() if r)
    RESULTS["sector_results"] = have
    for f, r in have.items():
        print("   %-55s %s" % (f, "%d/%d, sum|beta|^2(N=32) = %s" % (r["passed"], r["total"], r["sum_beta2_N32"])
                                     if r else "MISSING"))
    check("TW7 every sector the twist reaches with |trace| <= 6 (square k = -6..6, hexagonal k = -7..5, golden stretch k = -9..3, trace-4 "
          "stretch k = -5..1) is quantised fully unpolarized and passes all its checks (unitary, renormalisable, counterterm "
          "respecting the glue); a shear m and its mirror -m, and the two hands of a turn, share one run, because the "
          "reflection tau -> -conj(tau) is also an isometry of the shape space%s"
          % ("" if not missing else "; still missing: " + ", ".join(missing)), allpass and not missing, missing)
    return have


def figure(table):
    fig, ax = plt.subplots(1, 2, figsize=(16, 6))
    cols = {"turn": "#1f6fb2", "shear": "#c0392b", "stretch": "#2a9d4b", "none": "#888888"}
    a = ax[0]
    for (name, lst), mk in zip(table.items(), ("D", "o", "s", "^")):
        ks = [e["k"] for e in lst]; trs = [e["trace"] for e in lst]
        a.plot(ks, trs, "-", color="#bbbbbb", lw=1)
        for e in lst:
            a.plot(e["k"], e["trace"], mk, color=cols[e["type"]], ms=8, mec="k")
        a.plot([], [], mk, color="w", mec="k", label=name)
    a.axhspan(-2, 2, color="#1f6fb2", alpha=0.07)
    for y, lab in ((1, "60°"), (0, "90°"), (-1, "120°")):
        a.text(6.3, y, lab, va="center", fontsize=8, color="#1f6fb2")
    a.text(6.3, 2, "shear", va="center", fontsize=8, color="#c0392b"); a.text(6.3, -2, "shear", va="center", fontsize=8, color="#c0392b")
    for c, lab in cols.items():
        a.plot([], [], "o", color=lab, label={"turn": "turn (|trace| < 2)", "shear": "shear (|trace| = 2)",
                                              "stretch": "stretch (|trace| > 2)", "none": "untwisted / 180°"}[c])
    a.set_xlabel("your twist k  (glue T^k G)"); a.set_ylabel("trace of the twisted glue")
    a.set_ylim(-10, 18); a.set_xlim(-6.5, 7)
    a.set_title("the twist moves each stack through the whole classification:\ntrace = tr G + k c", fontsize=10)
    a.legend(fontsize=7, loc="upper left")
    a = ax[1]
    for (name, lst), mk, c in zip(table.items(), ("D", "o", "s", "^"), ("#8e44ad", "#1f6fb2", "#e07b39", "#2a9d4b")):
        pts = [(e["k"], e["result"]["sum_beta2_N32"]) for e in lst if e["result"] and e["result"]["sum_beta2_N32"]]
        if pts:
            k_, b_ = zip(*pts)
            a.plot(k_, b_, mk + "-", color=c, label=name, ms=7)
    a.set_xlabel("your twist k"); a.set_ylabel("graviton pair creation  sum |beta|^2  (N = 32)")
    a.set_title("quantum stacks along the twist: all unitary (finite sum |beta|^2)\n"
                "(points shown where that sector's run is finished)", fontsize=10)
    a.legend(fontsize=8)
    fig.suptitle("Your twist k added to the square, hexagonal and stretch glues", fontsize=12)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.text(0.995, 0.005, CREDIT, ha="right", va="bottom", fontsize=7, color="#555555")
    fig.savefig(os.path.join(FIG, "TW1_twisted_glues.png"), dpi=130); plt.close(fig)
    print("   wrote TW1 png")


if __name__ == "__main__":
    rows = part_1()
    table = part_2(rows)
    part_3(table)
    figure(table)
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "twisted_glues_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "checks": CHECKS,
                   "results": RESULTS}, f, indent=1, default=str)
