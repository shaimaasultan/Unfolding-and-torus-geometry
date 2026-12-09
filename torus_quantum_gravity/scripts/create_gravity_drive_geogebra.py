"""Add an Einstein-determined "gravity drive" (drive = 2) to the author's unified
torus / sphere / cone GeoGebra construction.

Author: Shaimaa Said Soltan
Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT. Generated figures/data: CC BY 4.0.
AI assistance: Anthropic Claude.
Cite: Soltan, Shaimaa Said. (2026). Torus quantum gravity: extending Unfolding and
      torus geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Input : geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb
        (Shaimaa Said Soltan, Unfolding and torus geometry, CC BY 4.0)
Output: geogebra/geogebra_torus_gravity_drive_3D.ggb   (the input is not modified)

Gravity mode (see TORUS_QUANTUM_GRAVITY.md, Sections 3.2-3.3):
  * the clock t_c is read as log cosmic time  sigma = ln(kappa t) = t_c - 2 pi,
  * the vacuum Einstein solution has modulus tau = i e^sigma,
  * the drawn torus is the SL(2,Z) representative with Im tau = e^-|sigma| <= 1,
  * its major radius R solves  tau_2(R, B) = e^-|sigma|  (5 Newton steps on the
    conformal-period integral of note eq. 21.2), so R is no longer a free choice,
  * m = eta = 0, so the surface is the regular Section 17 torus.

Run:  python scripts/create_gravity_drive_geogebra.py
"""
import math
import warnings
import xml.etree.ElementTree as E
import zipfile
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "geogebra/source/geogebra_torus_sphere_cone_time_3D.ggb"
DEST = ROOT / "geogebra/geogebra_torus_gravity_drive_3D.ggb"
NEWTON_STEPS = 5

with zipfile.ZipFile(SOURCE) as z:
    root = E.fromstring(z.read("geogebra.xml"))
root.set("id", "unified-torus-sphere-cone-time-gravity-drive")
c = root.find("construction")
c.set("title", "Torus, sphere and cone - with Einstein-determined gravity drive")
c.set("author", "Shaimaa Said Soltan")
c.set("date", "2026-12-08")


def find(tag, label):
    for i, node in enumerate(list(c)):
        if node.tag == tag and node.get("label") == label:
            return i, node
    raise KeyError(label)


# ---- 1. modify existing objects ---------------------------------------------
find("expression", "m")[1].set(
    "exp", "If(drive < 0.5,m_0,If(drive < 1.5,(1-cos(omega*t_c))/2,0))")
find("expression", "eta")[1].set(
    "exp", "If(drive < 0.5,eta_0,If(drive < 1.5,(1-sin(omega*t_c/2))/2,0))")
find("expression", "R_start")[1].set(
    "exp", "If(drive < 1.5,r_0*(exp(abs(B))+g),R_grav)")
find("element", "drive")[1].find("slider").set("max", "2")
guide = find("expression", "Guide")[1]
guide.set("exp", '"preset 0=torus, 1=sphere, 2=cone. drive: 0 manual, 1 prescribed clock, '
                 '2 gravity (Einstein-determined R). Manual controls: m_0 progress; '
                 'eta_0 selects sphere (0) to cone (1)."')

# ---- 2. new gravity objects, inserted before R_start (dependency order) ------
new_nodes = []


def expr(label, formula, kind=None):
    at = dict(label=label, exp=formula)
    if kind:
        at["type"] = kind
    new_nodes.append(E.Element("expression", at))


def base(kind, label, shown=False):
    el = E.Element("element", type=kind, label=label)
    E.SubElement(el, "show", object=str(shown).lower(), label="false")
    E.SubElement(el, "objColor", r="55", g="65", b="80", alpha="0")
    E.SubElement(el, "layer", val="0")
    E.SubElement(el, "labelMode", val="0")
    new_nodes.append(el)
    return el


def number(label, value, formula):
    expr(label, formula)
    el = base("numeric", label)
    E.SubElement(el, "value", val=str(value))
    E.SubElement(el, "auxiliary", val="false")


def text(label, formula):
    expr(label, formula, "text")
    el = base("text", label)
    E.SubElement(el, "isLaTeX", val="false")
    E.SubElement(el, "font", serif="false", sizeM="1", size="0", style="0")


W = "exp(B*sin(x))*sqrt(1+(B*cos(x))^2)"      # rho*sqrt(1+B^2cos^2)/r_0
DEN = "({R}+exp(B*sin(x))*cos(x))"            # d/r_0

number("sigma", -2 * math.pi, "t_c-2*pi")
number("t_cosmic", math.exp(-2 * math.pi), "exp(sigma)")
number("tau_2", math.exp(-2 * math.pi), "exp(sigma)")
number("y_rep", math.exp(-2 * math.pi), "exp(-abs(sigma))")
number("Rh_0", 1.0, "sqrt(1+1/y_rep^2)*cosh(B)")
for k in range(NEWTON_STEPS):
    R = f"Rh_{k}"
    number(f"L_{k}", 1.0, f"Integral({W}/{DEN.format(R=R)},0,2*pi)")
    number(f"D_{k}", 1.0, f"Integral({W}/{DEN.format(R=R)}^2,0,2*pi)")
    number(f"Rh_{k+1}", 1.0, f"{R}+(L_{k}-2*pi*y_rep)/D_{k}")
RH = f"Rh_{NEWTON_STEPS}"
number("R_grav", 1.0, f"r_0*{RH}")
number("tau2_check", 1.0, f"Integral({W}/{DEN.format(R=RH)},0,2*pi)/(2*pi)")
number("area_ratio", 1.0, "t_cosmic")
number("York_T", -1.0, "-1/t_cosmic")
text("Gravity_note",
     '"drive=2: vacuum 2+1 Einstein solution on the torus. Clock: sigma = ln t = t_c - 2 pi. '
     'Modulus tau = i e^sigma. The drawn shape is the equivalent torus with Im tau = e^-|sigma| '
     '(meridian/parallel swap past the square torus at t_c = 2 pi). R is solved, not chosen. '
     'True size: area grows like t (area_ratio)."')
text("Gravity_readout",
     '"ln t = " + sigma + ",  Im tau = " + tau_2 + ",  drawn Im tau = " + y_rep + '
     '",  check = " + tau2_check + ",  R/r_0 = " + (R_grav/r_0) + ",  area ratio = " + area_ratio')

text("Credit",
     '"Author: Shaimaa Said Soltan (c) 2026. Torus quantum gravity, extending Unfolding and torus '
     'geometry. CC BY 4.0. Cite: Soltan, S. S. (2026), github.com/shaimaasultan/'
     'Unfolding-and-torus-geometry. AI assistance: Anthropic Claude."')

idx, _ = find("expression", "R_start")
for j, node in enumerate(new_nodes):
    c.insert(idx + j, node)

# ---- 3. independent numerical checks of the same chain ----------------------
warnings.filterwarnings("ignore")


def L(Rh, B):
    return quad(lambda u: math.exp(B * math.sin(u)) * math.sqrt(1 + (B * math.cos(u)) ** 2)
                / (Rh + math.exp(B * math.sin(u)) * math.cos(u)), 0, 2 * math.pi,
                limit=800, points=[math.pi])[0]


def D(Rh, B):
    return quad(lambda u: math.exp(B * math.sin(u)) * math.sqrt(1 + (B * math.cos(u)) ** 2)
                / (Rh + math.exp(B * math.sin(u)) * math.cos(u)) ** 2, 0, 2 * math.pi,
                limit=800, points=[math.pi])[0]


def rmin(B):
    u = np.linspace(0, 2 * np.pi, 200001)
    return float(np.max(-np.exp(B * np.sin(u)) * np.cos(u)))


def chain(tc, B):
    y = math.exp(-abs(tc - 2 * math.pi))
    Rh = math.sqrt(1 + 1 / y ** 2) * math.cosh(B)
    path = [Rh]
    for _ in range(NEWTON_STEPS):
        Rh = Rh + (L(Rh, B) - 2 * math.pi * y) / D(Rh, B)
        path.append(Rh)
    return y, Rh, path


checks = 0
worst = 0.0
for B in np.linspace(-1, 1, 21):
    rm = rmin(B)
    for tc in np.linspace(0, 4 * math.pi, 33):
        y, Rh, path = chain(tc, B)
        assert all(p > rm for p in path), (B, tc)           # every iterate is a regular torus
        checks += 1
        true = brentq(lambda R: L(R, B) / (2 * math.pi) - y, rm * 1.0001, 1e7)
        worst = max(worst, abs(Rh - true) / true)
        assert abs(Rh - true) / true < 1e-9, (B, tc, Rh, true)
        checks += 1
        assert abs(L(Rh, B) / (2 * math.pi) - y) < 1e-9 * max(1, y)
        checks += 1
        if B == 0:
            assert abs(Rh - math.sqrt(1 + 1 / y ** 2)) < 1e-9   # closed form R = r0 sqrt(1+1/tau2^2)
            checks += 1
# symmetry t -> 1/t (S-duality) gives identical drawn shapes
for B in (-0.7, 0.0, 0.55):
    for s in (0.3, 1.7, 5.0):
        assert abs(chain(2 * math.pi + s, B)[1] - chain(2 * math.pi - s, B)[1]) < 1e-12
        checks += 1

with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ("geogebra.xml", "geogebra_thumbnail.png"):
            out.writestr(item, src.read(item.filename))
    out.writestr("geogebra.xml", E.tostring(root, encoding="utf-8", xml_declaration=True))
print(DEST)
print(f"{checks} checks passed; worst Newton relative error {worst:.2e}")
