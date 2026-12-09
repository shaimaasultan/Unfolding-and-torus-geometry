"""Native GeoGebra 3D file: the hexagonal torus stack (1:1 quarter turn + tau -> tau+1 gluing).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Construction: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of
      the torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry (torus model, rotation factor
      (1+i)^S / e^(S/pi) from geogebra-export_rotation_axes.ggb, meridian <-> parallel swap).

Input : geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb (used for view settings only)
Output: geogebra/geogebra_hexagonal_torus_stack_3D.ggb

Eight layers theta_k = 2 pi k / 8 of one turn of the stack. Each layer's modulus is
    tau = (rho - conj(rho) w) / (1 - w),   rho = e^{2 pi i/3}  (hexagonal torus),
    w(t, theta) = eps [ J0(t/3) e^{-i theta/3} + c_2 i J0(2t/3) e^{2 i theta/3} ],
the third-integer gravitational waves about the hexagonal torus (report section 10.2, check H13).
For every eps the glue tau(theta + 2 pi) = -1/(tau(theta) + 1) holds exactly; the waves solve
Einstein's equations to first order in eps (the error at the default eps = 0.2 is printed by this script).
Each layer is drawn as the author's torus with R/r = sqrt(1 + 1/Im tau^2) together with its flat cell
(sides 1 and tau). A separate panel turns the hexagonal cell by the author's 1:1 factor e^{i pi S/4}.
"""
import cmath
import math
import sys
import xml.etree.ElementTree as E
import zipfile
from pathlib import Path

import numpy as np
from scipy.special import j0

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb"
DEST = ROOT / "geogebra/geogebra_hexagonal_torus_stack_3D.ggb"
NL = 8
GAP = 2.2
RHO = complex(-0.5, math.sqrt(3) / 2)

with zipfile.ZipFile(SOURCE) as z:
    root = E.fromstring(z.read("geogebra.xml"))
root.set("id", "hexagonal-torus-stack")
cs = root.find("euclidianView3D/coordSystem")
cs.set("scale", "26"); cs.set("xAngle", "25"); cs.set("zAngle", "-35")
cs.set("xZero", "0"); cs.set("yZero", "0"); cs.set("zZero", str(-GAP * NL / 2))
root.find("euclidianView3D/evSettings").set("axes", "false")
for axis in root.findall("euclidianView3D/axis"):
    axis.set("show", "false")
root.remove(root.find("construction"))
c = E.SubElement(root, "construction", title="Hexagonal torus stack - 1:1 turn plus tau -> tau+1",
                 author="Shaimaa Said Soltan", date="2026-12-08")
SLIDER_Y = [40]


def expr(label, formula, kind=None):
    at = dict(label=label, exp=formula)
    if kind:
        at["type"] = kind
    E.SubElement(c, "expression", at)


def base(kind, label, color=(55, 65, 80), shown=True, alpha=0.0):
    el = E.SubElement(c, "element", type=kind, label=label)
    E.SubElement(el, "show", object=str(shown).lower(), label="false")
    E.SubElement(el, "objColor", r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha=str(alpha))
    E.SubElement(el, "layer", val="0"); E.SubElement(el, "labelMode", val="0")
    return el


def number(label, value, limits=None, step=0.01, formula=None):
    expr(label, str(value) if formula is None else formula)
    el = base("numeric", label, shown=limits is not None)
    E.SubElement(el, "value", val=str(value)); E.SubElement(el, "auxiliary", val="false")
    if limits:
        E.SubElement(el, "slider", min=str(limits[0]), max=str(limits[1]), absoluteScreenLocation="true",
                     width="240", x="30", y=str(SLIDER_Y[0]), fixed="false", horizontal="true",
                     showAlgebra="true")
        SLIDER_Y[0] += 45
        E.SubElement(el, "animation", step=str(step), speed=".3", type="0", playing="false")
        E.SubElement(el, "lineStyle", thickness="6", type="0", typeHidden="1")


def text(label, formula):
    expr(label, formula, "text")
    el = base("text", label, shown=False)
    E.SubElement(el, "isLaTeX", val="false")
    E.SubElement(el, "font", serif="false", sizeM="1", size="0", style="0")


def surface(label, xyz, color, alpha, ur=("0", "2*pi"), vr=("0", "2*pi")):
    cmd = E.SubElement(c, "command", name="Surface")
    E.SubElement(cmd, "input", **dict(zip(("a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"),
                                           (*xyz, "u", *ur, "v", *vr))))
    E.SubElement(cmd, "output", a0=label)
    el = base("surfacecartesian3d", label, color, alpha=alpha)
    E.SubElement(el, "lineStyle", thickness="1", type="0", typeHidden="1")


def J0_series(arg):
    return f"Sum((-1)^k*(({arg})/2)^(2*k)/(k!)^2,k,0,60)"


# ---- the same formulas in Python, to check the file ---------------------------------------------
def w_py(t, th, eps, c2):
    return eps * (j0(t / 3) * np.exp(-1j * th / 3) + 1j * c2 * j0(2 * t / 3) * np.exp(2j * th / 3))


def tau_py(t, th, eps, c2):
    w = w_py(t, th, eps, c2)
    wr, wi = w.real, w.imag
    s = math.sqrt(3) / 2
    nr, ni = -0.5 + wr / 2 - s * wi, s + wi / 2 + s * wr           # rho - conj(rho) w
    D = (1 - wr) ** 2 + wi ** 2
    return (nr * (1 - wr) - ni * wi) / D + 1j * (ni * (1 - wr) + nr * wi) / D


# ---- the construction ---------------------------------------------------------------------------
text("Title", '"HEXAGONAL TORUS STACK (3+1). Each torus is glued to the next by a 1:1 quarter turn plus '
              'tau -> tau+1, i.e. tau -> -1/(tau+1). Height theta is a space direction. Animate t; set eps = 0 '
              'for the uniform hexagonal stack; move S to turn the hexagonal cell by e^(i pi S/4)."')
text("Credit", '"Author: Shaimaa Said Soltan (c) 2026. Hexagonal torus stack, extending Unfolding and torus '
               'geometry and the rotation factor (1+i)^S/e^(S/pi). CC BY 4.0. Cite: Soltan, S. S. (2026), '
               'github.com/shaimaasultan/Unfolding-and-torus-geometry. AI assistance: Anthropic Claude."')
number("t", 0.1, (0.1, 14), 0.02)
number("eps", 0.2, (0, 0.6), 0.01)
number("c_2", 0.6, (0, 1), 0.05)
number("S", 0.0, (0, 8), 0.01)
number("s_3", math.sqrt(3) / 2, formula="sqrt(3)/2")
number("J_a", 1.0, formula=J0_series("t/3"))
number("J_b", 1.0, formula=J0_series("2*t/3"))
LAYER_COLORS = [(225, 100, 35), (235, 140, 70), (240, 180, 110), (200, 200, 170),
                (150, 190, 210), (90, 150, 205), (45, 115, 205), (80, 80, 170)]
for k in range(NL + 1):                         # k = NL is theta = 2 pi: the next turn, for the glue check
    th = f"(2*pi*{k}/{NL})"
    number(f"wr_{k}", 0.0, formula=f"eps*(J_a*cos({th}/3)-c_2*J_b*sin(2*{th}/3))")
    number(f"wi_{k}", 0.0, formula=f"eps*(-J_a*sin({th}/3)+c_2*J_b*cos(2*{th}/3))")
    nr, ni = f"(-0.5+wr_{k}/2-s_3*wi_{k})", f"(s_3+wi_{k}/2+s_3*wr_{k})"
    D = f"((1-wr_{k})^2+wi_{k}^2)"
    number(f"tau1_{k}", -0.5, formula=f"({nr}*(1-wr_{k})-{ni}*wi_{k})/{D}")
    number(f"tau2_{k}", math.sqrt(3) / 2, formula=f"({ni}*(1-wr_{k})+{nr}*wi_{k})/{D}")
# glued copy of layer 0 = -1/(tau_0 + 1); must equal layer NL computed from the wave
number("gA", 0.5, formula="tau1_0+1")
number("gq", 1.0, formula="gA^2+tau2_0^2")
number("tau1_g", -0.5, formula="-gA/gq")
number("tau2_g", math.sqrt(3) / 2, formula="tau2_0/gq")
number("glue_err", 0.0, formula=f"abs(tau1_g-tau1_{NL})+abs(tau2_g-tau2_{NL})")


def layer(tag, tr, ti, z, color, alpha):
    number(f"Rh_{tag}", 1.5, formula=f"sqrt(1+1/{ti}^2)")
    number(f"r_{tag}", 0.8, formula=f"1/sqrt(Rh_{tag})")
    number(f"sc_{tag}", 1.4, formula=f"1.9/sqrt({ti})")
    d = f"(Rh_{tag}*r_{tag}+r_{tag}*cos(u))"
    surface(f"L_{tag}", (f"{d}*cos(v)", f"{d}*sin(v)", f"{z}+r_{tag}*sin(u)"), color, alpha)
    # flat cell with sides 1 and tau (equal area), beside the torus
    surface(f"Cell_{tag}", (f"4.6+sc_{tag}*(u+v*{tr})", f"sc_{tag}*v*{ti}", f"{z}"), color, alpha * 0.9,
            ur=("0", "1"), vr=("0", "1"))


for k in range(NL):
    layer(str(k), f"tau1_{k}", f"tau2_{k}", f"{GAP * k}", LAYER_COLORS[k], 0.85)
layer("g", "tau1_g", "tau2_g", f"{GAP * NL}", LAYER_COLORS[0], 0.25)

# the author's 1:1 rotation e^{i pi S/4} applied to the hexagonal cell (regular hexagon, circumradius 1/sqrt 3)
HX = "(1/sqrt(3))*u*(sqrt(3)/2)/cos(v-floor(v/(pi/3))*(pi/3)-pi/6)"
surface("Hex_fixed", (f"-7+{HX}*cos(v+pi/6)", f"{HX}*sin(v+pi/6)", f"{GAP * NL / 2}"), (150, 150, 150), 0.35, ur=("0", "3.4"))
surface("Hex_turned", (f"-7+{HX}*cos(v+pi/6+pi*S/4)", f"{HX}*sin(v+pi/6+pi*S/4)", f"{GAP * NL / 2 + 0.05}"), (225, 100, 35), 0.75,
        ur=("0", "3.4"))
number("turn_deg", 0.0, formula="45*S")
number("hex_match", 1.0, formula="abs(sin(3*pi*S/4))")
text("Readout", '"Re tau, Im tau by layer (bottom to top): " + ' +
     ' + "; " + '.join(f'"(" + tau1_{k} + ", " + tau2_{k} + ")"' for k in range(NL)) +
     ' + "   glue error = " + glue_err')
text("TurnText", '"Hexagon turned by e^(i pi S/4): " + turn_deg + " deg. It fits back onto the lattice only when '
                 'hex_match = 0, i.e. S = 4/3, 8/3, 4, ... (60 deg steps); 45 deg (S = 1) does not fit."')
text("Physics", '"tau = (rho - conj(rho) w)/(1 - w), rho = e^(2 pi i/3); w = eps[J0(t/3) e^(-i theta/3) + i c_2 '
                'J0(2t/3) e^(2 i theta/3)] solves Einstein to first order in eps; the glue tau -> -1/(tau+1) is '
                'exact for every eps. Layers drawn with equal area; spacing drawn uniform."')

# ---- checks of the formulas written into the file ---------------------------------------------
ok = True
for tv in (0.1, 3.3, 7.7, 14.0):
    for x in (tv / 3, 2 * tv / 3):
        s_ = sum((-1) ** k * (x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(61))
        ok &= abs(s_ - j0(x)) < 1e-9
    for eps in (0.0, 0.35, 0.6):
        t0 = tau_py(tv, 0.0, eps, 0.6); t1 = tau_py(tv, 2 * math.pi, eps, 0.6)
        ok &= abs(t1 - (-1 / (t0 + 1))) < 1e-12                       # exact glue
        w = w_py(tv, np.linspace(0, 2 * np.pi, 50), eps, 0.6)
        tt = tau_py(tv, np.linspace(0, 2 * np.pi, 50), eps, 0.6)
        ok &= np.max(np.abs(tt - (RHO - RHO.conjugate() * w) / (1 - w))) < 1e-12   # real form = complex form
        ok &= bool(np.all(tt.imag > 0))
ok &= abs(tau_py(1.0, 0.3, 0.0, 0.6) - RHO) < 1e-15
print("formula checks:", "PASS" if ok else "FAIL")

# first-order accuracy at the default eps: compare with the full nonlinear evolution
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gowdy_hexagonal_stack as H  # noqa: E402
t_eval = np.unique(np.concatenate([np.geomspace(0.1, 1.0, 30), np.linspace(1.0, 12.0, 111)]))
Wv = H.evolve(192, t_eval, eps=0.2)
tl = tau_py(Wv["t"][:, None], Wv["th"][None, :], 0.2, 0.6)
lin_err = float(np.max(np.abs(H.tau_of(Wv) - tl)))
print(f"eps = 0.2: max |tau_nonlinear - tau_file| over t in [0.1, 12] = {lin_err:.3f}")

with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ("geogebra.xml", "geogebra_thumbnail.png"):
            out.writestr(item, src.read(item.filename))
    out.writestr("geogebra.xml", E.tostring(root, encoding="utf-8", xml_declaration=True))
print(DEST)
