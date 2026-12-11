"""Build the offline fold color scanner from sampled Hardy Z values.

Requires mpmath and numpy. The interpolation samples do not use zero heights.
"""

import json
from pathlib import Path

import mpmath as mp
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
END = 42
DEGREE = 28


def build_color_data():
    mp.mp.dps = 35
    nodes = np.polynomial.chebyshev.chebpts2(DEGREE + 1)
    validation = [(k + .37) / 19 for k in range(19)]
    intervals = []
    error = 0.0
    for start in range(END):
        # -Hardy Z has the sign of ξ(1/2 + it), with its positive scale removed.
        values = [-float(mp.siegelz(start + (1 + float(node)) / 2)) for node in nodes]
        coefficients = np.polynomial.chebyshev.chebfit(nodes, values, DEGREE)
        for fraction in validation:
            estimate = np.polynomial.chebyshev.chebval(2 * fraction - 1, coefficients)
            actual = -float(mp.siegelz(start + fraction))
            error = max(error, abs(estimate - actual))
        intervals.append(coefficients.tolist())
    if error > 1e-11:
        raise ValueError(f"Interpolation error on the validation grid: {error}")
    return {"end": END, "intervals": intervals, "checkError": error}


def main():
    data = build_color_data()
    elliptic = (ROOT / "scripts/linked_line_torus.js").read_text(encoding="utf-8")
    elliptic = elliptic.split("function LT_update(", 1)[0]
    template = (ROOT / "scripts/torus_color_scan_web.html").read_text(encoding="utf-8")
    html = template.replace("/* ELLIPTIC_MAP */", elliptic)
    html = html.replace("/* COLOR_DATA */", "const colorData = " + json.dumps(data) + ";")
    destination = ROOT / "html/torus-color-scan.html"
    destination.write_text(html, encoding="utf-8")
    print(f"{destination} (interpolation check error {data['checkError']:.3g})")


if __name__ == "__main__":
    main()
