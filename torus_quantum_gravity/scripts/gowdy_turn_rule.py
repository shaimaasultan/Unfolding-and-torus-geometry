"""
The author's turn rule for the torus stack: the normalised factor (1/sqrt2 +- i/sqrt2)^S = e^{+-i pi S/4} turns
the torus by pi S/4; on the layer shape tau it acts as the disc rotation w -> e^{-+i pi S/2} w about the glue's
fixed point, so every quantum wave sits at k in Z -+ S/4. This script checks the rule for every turn that closes
a torus universe (S = 0, 4/3, 2, 8/3, 4), shows which quantum theories they reduce to, and shows why a size
factor cannot be included.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (rotation factor W(S) = (1+i)^S / e^{S/pi};
      the 1:1 factor at S = 4/3).

Run:  python scripts/gowdy_turn_rule.py   (writes data/turn_rule_checks.json)
"""
import json
import math
import os

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
DAT = os.path.join(os.path.dirname(HERE), "data")
ATTRIBUTION = {
    "author": "Shaimaa Said Soltan",
    "copyright": "(c) 2026 Shaimaa Said Soltan",
    "license": "data CC BY 4.0; code MIT",
    "ai_assistance": "Anthropic Claude",
    "cite": "Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the "
            "torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry",
}
CHECKS, TABLE = [], []


def check(name, ok, detail=""):
    CHECKS.append({"name": name, "detail": str(detail), "pass": bool(ok)})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


tau = sp.symbols("tau")
RHO = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
act = lambda M, z: (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
ST = sp.Matrix([[0, -1], [1, 1]]); S_ = sp.Matrix([[0, -1], [1, 0]])
CASES = [  # S, lattice turn, glue matrix, fixed point, where it was quantised
    (sp.Integer(0), "0", sp.eye(2), sp.I, "3-torus, sec. 7.1-7.2"),
    (sp.Rational(4, 3), "60", ST, RHO, "hexagonal, sec. 10.4 (+)"),
    (sp.Integer(2), "90", S_, sp.I, "quarter turn, sec. 8.1"),
    (sp.Rational(8, 3), "120", ST ** 2, RHO, "same tau-glue as (ST)^-1: sec. 10.4 (-)"),
    (sp.Integer(4), "180", ST ** 3, RHO, "acts trivially on tau: same as S = 0"),
]
pt = sp.Rational(3, 10) + sp.I * sp.Rational(4, 5)


def main():
    print("=== the turn rule on the layer shape ===")
    for S, deg, M, c, where in CASES:
        disc = lambda z: (z - c) / (z - sp.conjugate(c))
        mult = complex(sp.N((disc(act(M, tau)) / disc(tau)).subs(tau, pt), 30))
        turn = complex(sp.N((1 / sp.sqrt(2) + sp.I / sp.sqrt(2)) ** S, 30))
        pred = complex(sp.N(sp.exp(-sp.I * sp.pi * S / 2), 30))
        shift = S / 4 - sp.floor(S / 4 + sp.Rational(1, 2))       # k in Z - S/4, reduced to [-1/2, 1/2)
        lat = "Z" if shift == 0 else (f"Z - {shift}" if shift > 0 else f"Z + {-shift}")
        ok = abs(mult - pred) < 1e-12 and abs(turn ** 2 - complex(sp.N(sp.exp(sp.I * sp.pi * S / 2), 30))) < 1e-12
        check(f"T S = {S}: the {deg}-degree glue {list(M)} turns the layer shape by e^{{-i pi S/2}} = "
              f"{sp.nsimplify(sp.exp(-sp.I * sp.pi * S / 2).expand(complex=True))}, the inverse square of the "
              f"author's turn (1/sqrt2 + i/sqrt2)^S; waves at k in {lat}", ok,
              f"disc multiplier {mult:.6f}")
        TABLE.append({"S": str(S), "turn_deg": deg, "glue_matrix": str(list(M)), "disc_multiplier": str(mult),
                      "wave_numbers": lat, "quantised_in": where})
    for S in (sp.Integer(1), sp.Rational(1, 2), sp.Rational(5, 3)):
        a = sp.pi * S / 4
        tr = sp.nsimplify(sp.N(2 * sp.cos(a), 30))
        check(f"C S = {S}: a {sp.N(180 * S / 4, 4)}-degree turn has trace 2 cos(pi S/4) = {sp.N(tr, 6)}, not an "
              f"integer, so it maps no lattice to itself: no torus universe closes (crystallographic restriction)",
              not tr.is_integer, f"trace {sp.N(tr, 6)}")
    S = sp.Rational(4, 3)
    check("E (ST)^2 acts on tau exactly as (ST)^-1, so the 120-degree stack and the mirror 60-degree stack have the "
          "same layer-shape quantum theory", sp.simplify(act(ST ** 2, tau) - act(ST.inv(), tau)) == 0)
    check("F (ST)^3 = -I acts trivially on tau, so the 180-degree stack and the 3-torus have the same layer-shape "
          "quantum theory (they differ only in how the torus directions are oriented)",
          ST ** 3 == -sp.eye(2) and sp.simplify(act(ST ** 3, tau) - tau) == 0)
    x, y = sp.symbols("x y", real=True)
    for label, lam in (("e^{-S/pi}", sp.exp(-S / sp.pi)), ("(1+i)^S modulus 2^{S/2}", 2 ** (S / 2)),
                       ("full W(S) = (1+i)^S/e^{S/pi}", 2 ** (S / 2) * sp.exp(-S / sp.pi))):
        ratio = sp.N((lam ** 2 * (1 - x ** 2 - y ** 2) ** 2 / (1 - lam ** 2 * (x ** 2 + y ** 2)) ** 2)
                     .subs({x: sp.Rational(3, 10), y: sp.Rational(1, 5)}), 8)
        check(f"G a size factor {label} = {sp.N(lam, 5)} at S = 4/3 makes the glue a spiral: the shape-space metric "
              f"is not preserved (ratio {ratio} at a sample point), so only the normalised turn |lambda| = 1 can glue",
              abs(ratio - 1) > 1e-3, f"ratio {ratio}")
    # the author's ratio form: ((1+i)^(pi/S)) / ((1-i)^(pi/S))
    Sr = sp.symbols("S", positive=True)
    check("R1 the author's ratio form ((1+i)^(pi/S))/((1-i)^(pi/S)): (1+i)/(1-i) = i, so it equals i^(pi/S) = "
          "e^{i pi^2/(2S)}, a pure turn of 90*pi/S degrees with modulus exactly 1 for every S: the sqrt2 growth of "
          "(1+i)^S cancels between top and bottom", sp.simplify((1 + sp.I) / (1 - sp.I)) == sp.I)
    RATIO = []
    for Sv, deg in ((3 * sp.pi / 2, 60), (sp.pi, 90), (3 * sp.pi / 4, 120), (sp.pi / 2, 180)):
        v = complex(sp.N(((1 + sp.I) ** (sp.pi / Sv)) / ((1 - sp.I) ** (sp.pi / Sv)), 30))
        Sold = 2 * sp.pi / Sv
        vold = complex(sp.N((1 / sp.sqrt(2) + sp.I / sp.sqrt(2)) ** Sold, 30))
        ok = abs(abs(v) - 1) < 1e-12 and abs(v - vold) < 1e-12 and abs(v - complex(sp.N(sp.exp(sp.I * sp.pi * deg / 180), 30))) < 1e-12
        check(f"R2 ratio form at S = {Sv}: modulus 1, turn {deg} degrees, identical to the normalised turn "
              f"(1/sqrt2 + i/sqrt2)^S' with S' = 2 pi/S = {Sold}: a closing stack", ok, f"{v:.6f}")
        RATIO.append({"S_ratio_form": str(Sv), "turn_deg": deg, "equivalent_S_turn_rule": str(Sold)})
    for Sv in (sp.Rational(4, 3), sp.Integer(2), sp.Integer(4)):
        deg = float(sp.N(90 * sp.pi / Sv)) % 360
        tr = 2 * math.cos(math.radians(deg))
        check(f"R3 ratio form at S = {Sv}: turn {deg:.3f} degrees, trace {tr:.4f} not an integer: no torus universe "
              f"closes", abs(tr - round(tr)) > 1e-6)
    TABLE.append({"ratio_form_closing_values": RATIO})
    npass = sum(c["pass"] for c in CHECKS)
    print(f"\n{npass}/{len(CHECKS)} checks passed")
    with open(os.path.join(DAT, "turn_rule_checks.json"), "w") as f:
        json.dump({"attribution": ATTRIBUTION, "passed": npass, "total": len(CHECKS), "table": TABLE,
                   "checks": CHECKS}, f, indent=2)


if __name__ == "__main__":
    main()
