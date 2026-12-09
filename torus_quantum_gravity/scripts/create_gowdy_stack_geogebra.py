"""Native GeoGebra 3D file: the Gowdy torus stack (3+1 extension of the torus model).

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Construction: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and
      torus geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry; helper layout
      follows the author's create_unified_space_time_geogebra.py.

Input : geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb (used for view settings only)
Output: geogebra/geogebra_gowdy_torus_stack_3D.ggb

Eight layers theta_k = 2 pi k / 8 of the 3-torus. Layer k is the author's circular-tube
torus with R/r = sqrt(1 + e^{2 P_k}), i.e. Im tau = e^{-P_k}, where
   P(t, theta) = a_1 J0(t) cos(theta) + a_2 J0(2t) cos(2 theta + phi_2)
solves the polarized Gowdy wave equation P_tt + P_t/t - P_thth = 0.
J0 is computed in GeoGebra from its power series (60 terms). Every layer is drawn with
the same embedded area, so only its shape changes; a transparent copy of layer 0 on top
shows the gluing theta = 2 pi ~ 0.
"""
import math
import xml.etree.ElementTree as E
import zipfile
from pathlib import Path

from scipy.special import j0

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb"
DEST = ROOT / "geogebra/geogebra_gowdy_torus_stack_3D.ggb"
NL = 8
GAP = 2.2

with zipfile.ZipFile(SOURCE) as z:
    root = E.fromstring(z.read("geogebra.xml"))
root.set("id", "gowdy-torus-stack")
cs = root.find("euclidianView3D/coordSystem")
cs.set("scale", "28"); cs.set("xAngle", "25"); cs.set("zAngle", "-35")
cs.set("xZero", "0"); cs.set("yZero", "0"); cs.set("zZero", str(-GAP * NL / 2))
root.find("euclidianView3D/evSettings").set("axes", "false")
for axis in root.findall("euclidianView3D/axis"):
    axis.set("show", "false")
root.remove(root.find("construction"))
c = E.SubElement(root, "construction", title="Gowdy torus stack - 3+1 extension of the torus model",
                 author="Shaimaa Said Soltan", date="2026-12-08")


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
                     width="240", x="30", y="40", fixed="false", horizontal="true", showAlgebra="true")
        E.SubElement(el, "animation", step=str(step), speed=".3", type="0", playing="false")
        E.SubElement(el, "lineStyle", thickness="6", type="0", typeHidden="1")


def text(label, formula):
    expr(label, formula, "text")
    el = base("text", label, shown=False)
    E.SubElement(el, "isLaTeX", val="false")
    E.SubElement(el, "font", serif="false", sizeM="1", size="0", style="0")


def surface(label, xyz, color, alpha):
    cmd = E.SubElement(c, "command", name="Surface")
    E.SubElement(cmd, "input", **dict(zip(("a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"),
                                           (*xyz, "u", "0", "2*pi", "v", "0", "2*pi"))))
    E.SubElement(cmd, "output", a0=label)
    el = base("surfacecartesian3d", label, color, alpha=alpha)
    E.SubElement(el, "lineStyle", thickness="1", type="0", typeHidden="1")


def J0_series(arg):
    return f"Sum((-1)^k*(({arg})/2)^(2*k)/(k!)^2,k,0,60)"


text("Title", '"GOWDY TORUS STACK (3+1). Each layer is a torus; height theta is a space direction; '
              'the top layer is glued to the bottom (space = 3-torus). Animate t."')
text("Credit", '"Author: Shaimaa Said Soltan (c) 2026. Gowdy torus stack, extending Unfolding and '
               'torus geometry. CC BY 4.0. Cite: Soltan, S. S. (2026), github.com/shaimaasultan/'
               'Unfolding-and-torus-geometry. AI assistance: Anthropic Claude."')
number("t", 0.05, (0.05, 14), 0.02)
number("a_1", 0.6, (0, 1), 0.05)
number("a_2", 0.35, (0, 1), 0.05)
number("phi_2", 0.9, (0, round(2 * math.pi, 4)), 0.05)
number("J_1", 1.0, formula=J0_series("t"))
number("J_2", 1.0, formula=J0_series("2*t"))
COLORS = [(214, 96, 77), (244, 165, 130), (253, 219, 199), (209, 229, 240),
          (146, 197, 222), (67, 147, 195), (33, 102, 172), (120, 120, 200)]
for k in range(NL):
    th = f"(2*pi*{k}/{NL})"
    number(f"P_{k}", 0.0, formula=f"a_1*J_1*cos({th})+a_2*J_2*cos(2*{th}+phi_2)")
    number(f"tau2_{k}", 1.0, formula=f"exp(-P_{k})")
    number(f"Rh_{k}", math.sqrt(2), formula=f"sqrt(1+exp(2*P_{k}))")
    number(f"r_{k}", 1.0, formula=f"1/sqrt(Rh_{k})")
    z = f"{GAP * k}"
    d = f"(Rh_{k}*r_{k}+r_{k}*cos(u))"
    surface(f"L_{k}", (f"{d}*cos(v)", f"{d}*sin(v)", f"{z}+r_{k}*sin(u)"), COLORS[k], 0.85)
d = "(Rh_0*r_0+r_0*cos(u))"
surface("Glue_top", (f"{d}*cos(v)", f"{d}*sin(v)", f"{GAP * NL}+r_0*sin(u)"), COLORS[0], 0.25)
text("Readout", '"Im tau by layer (bottom to top): " + ' +
     ' + ", " + '.join(f"tau2_{k}" for k in range(NL)))
text("Physics", '"P solves P_tt + P_t/t - P_thth = 0 (vacuum Einstein, polarized Gowdy T^3). Im tau = e^-P. '
                'Every layer has true area 4 pi^2 t; drawings are equal-area so only shape changes. '
                'Layer spacing is drawn uniform (true proper spacing: see the report)."')

# independent check of the series against scipy
for tv in (0.05, 3.3, 7.7, 14.0):
    for x in (tv, 2 * tv):
        s = sum((-1) ** k * (x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(61))
        assert abs(s - j0(x)) < 1e-6, (x, s, j0(x))

with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ("geogebra.xml", "geogebra_thumbnail.png"):
            out.writestr(item, src.read(item.filename))
    out.writestr("geogebra.xml", E.tostring(root, encoding="utf-8", xml_declaration=True))
print(DEST)
