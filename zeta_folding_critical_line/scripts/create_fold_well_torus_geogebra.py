"""GeoGebra: the zeta fold well wrapped on the torus.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; construction CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Torus lift (R = 3, tube radius 1):
  meridian   u = pi (x - 1/2),            x in [-1/2, 3/2]  ->  u in [-pi, pi]
  revolution v = 2 pi (t - T0)/(T1 - T0),  t in [T0, T1] = [10, 50]
The fold x -> 1 - x is u -> -u, i.e. the mirror z -> -z in the equatorial plane.
Its fixed line x = 1/2 is the OUTER EQUATOR (u = 0), the same circle as in the
model's Section 17.3, where wp' has its x = 0 zero at h = pi.

Fold well of one height t:  depth d(x,t) = max_x log|f(x+it)| - log|f(x+it)| >= 0.
It is drawn inside the tube with radius r = 1 - 0.85 (1 - exp(-d/1.5)), so the well
bottom is the point pulled deepest towards the tube's core circle.

The template geogebra_complex_line_to_torus.ggb (2D + 3D layout) is only READ
from the research folder; the new file is written to this project's geogebra/.

Usage: python scripts/create_fold_well_torus_geogebra.py
"""
from pathlib import Path
import json, math, zipfile
import xml.etree.ElementTree as E
import numpy as np
import mpmath as mp
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = Path(r'C:\Gravity\_repo\unfolding\geogebra\geogebra_complex_line_to_torus.ggb')
OUT = ROOT/'geogebra'; OUT.mkdir(exist_ok=True)
DEST = OUT/'geogebra_fold_well_torus.ggb'
DATA = ROOT/'data'/'fold_well_torus_verification.json'
mp.mp.dps = 20

R, T0, T1, DT = 3.0, 10.0, 50.0, 0.25
XS = np.linspace(-.5, 1.5, 81)                 # contains x = 1/2 exactly (index 40)
TS = np.round(np.arange(T0, T1 + 1e-9, DT), 2)
DEPTH_CLIP, DEPTH_SCALE = 6.0, 1.5

# ------------------------------------------------------------------ the two functions
g1, g2 = float(mp.zetazero(1).imag), float(mp.zetazero(2).imag)
t0 = float(mp.findroot(lambda u: mp.diff(C.Xi, u), (g1 + .3, g2 - .3), solver='anderson'))
m1 = float(C.Xi(t0)); TC = 17.0; BETA = 1/(40*TC**2); CC = 2*m1      # same as REPORT.md Sec. 7


def xi_c(s):
    return C.xi(s) - CC*mp.exp(-BETA*((s - .5)**2 + TC**2)**2)


FUNCS = {0: C.xi, 1: xi_c}


def u_of(x): return math.pi*(x - .5)
def v_of(t): return 2*math.pi*(t - T0)/(T1 - T0)


def torus(u, v, r=1.0):
    return ((R + r*math.cos(u))*math.cos(v), (R + r*math.cos(u))*math.sin(v), r*math.sin(u))


def radius(d): return 1 - .85*(1 - math.exp(-min(d, DEPTH_CLIP)/DEPTH_SCALE))


# ------------------------------------------------------------------ compute the slices
slices = {0: [], 1: []}
checks = 0
for mode, f in FUNCS.items():
    for t in TS:
        L = np.array([float(mp.log(abs(f(mp.mpc(x, t))))) for x in XS])
        d = L.max() - L
        # fold symmetry |f(x+it)| = |f(1-x+it)|  (exact for both functions)
        assert np.max(np.abs(d - d[::-1])) < 1e-8; checks += 1
        j = int(np.argmin(-d))                      # deepest grid point
        jj = j if XS[j] >= .5 else len(XS) - 1 - j  # report the x >= 1/2 member of the mirror pair
        slices[mode].append(dict(t=float(t), d=d.tolist(), bottom_x=float(XS[jj]),
                                 offset=float(abs(XS[jj] - .5))))
# the zeta well bottom is on the fold at every height; the counterexample leaves it near t = 14.8
assert all(s['offset'] == 0 for s in slices[0]); checks += len(TS)
moved = [s['t'] for s in slices[1] if s['offset'] > 0]
assert moved and min(moved) < 14.9 < max(moved)

zeros = [float(mp.zetazero(n).imag) for n in range(1, 12)]
zeros = [g for g in zeros if T0 <= g <= T1]
z_c = mp.findroot(xi_c, mp.mpc(1.4, 14.8)); assert abs(z_c.real - .5) > .5
zc_pair = [(float(z_c.real), float(z_c.imag)), (float(1 - z_c.real), float(z_c.imag))]

# ------------------------------------------------------------------ GeoGebra XML
with zipfile.ZipFile(TEMPLATE) as src: root = E.fromstring(src.read('geogebra.xml'))
root.set('id', 'zeta-fold-well-on-torus'); root.remove(root.find('construction'))
c = E.SubElement(root, 'construction', title='The zeta fold well on the torus',
                 author='Shaimaa Said Soltan', date='2026-12-09')


def expr(label, formula, kind=None):
    at = dict(label=label, exp=formula)
    if kind: at['type'] = kind
    E.SubElement(c, 'expression', at)


def base(kind, label, color=(45, 65, 90), view=4, show=True, alpha=0., aux=True):
    el = E.SubElement(c, 'element', type=kind, label=label)
    E.SubElement(el, 'show', object=str(show).lower(), label='false', ev='8' if view == 1 else '5')
    E.SubElement(el, 'objColor', r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha=str(alpha))
    E.SubElement(el, 'layer', val='0'); E.SubElement(el, 'labelMode', val='0')
    E.SubElement(el, 'auxiliary', val=str(aux).lower())
    return el


def num(label, value, formula=None, limits=None, step=.25, x=30, y=30, width=300):
    expr(label, str(value) if formula is None else formula)
    el = base('numeric', label, view=1, show=limits is not None)
    E.SubElement(el, 'value', val=str(value))
    if limits:
        E.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]), absoluteScreenLocation='true',
                     width=str(width), x=str(x), y=str(y), fixed='true', horizontal='true', showAlgebra='true')
        E.SubElement(el, 'animation', step=str(step), speed='.25', type='0', playing='false')
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '1')
    return el


def boolean(label, value, caption, x, y):
    expr(label, str(value).lower()); el = base('boolean', label, view=1)
    E.SubElement(el, 'value', val=str(value).lower()); E.SubElement(el, 'checkbox', fixed='true')
    E.SubElement(el, 'labelOffset', x=str(x), y=str(y))
    el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3')
    E.SubElement(el, 'caption', val=caption)


def text(label, content, x, y, dynamic=False, color=(30, 30, 40), size='0', bold=False):
    expr(label, content if dynamic else json.dumps(content), 'text')
    el = base('text', label, color=color, view=1)
    E.SubElement(el, 'isLaTeX', val='false'); E.SubElement(el, 'absoluteScreenLocation', x=str(x), y=str(y))
    E.SubElement(el, 'font', serif='false', sizeM='1', size=size, style='1' if bold else '0')


def fmt(p): return '(' + ','.join(format(v, '.6f') for v in p) + ')'


def polyline(label, pts, color, view=4, thickness=2, cond=None, alpha=0.):
    cmd = E.SubElement(c, 'command', name='PolyLine')
    E.SubElement(cmd, 'input', a0='{' + ','.join(fmt(p) for p in pts) + '}')
    E.SubElement(cmd, 'output', a0=label)
    el = base('polyline3d' if view == 4 else 'polyline', label, color, view=view, alpha=alpha)
    E.SubElement(el, 'lineStyle', thickness=str(thickness), type='0', typeHidden='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)
    return el


def point3(label, p, color, size=5, cond=None, caption=None):
    expr(label, fmt(p), 'point3d'); el = base('point3d', label, color)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val='0')
    E.SubElement(el, 'coords', x=str(p[0]), y=str(p[1]), z=str(p[2]), w='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)
    if caption:
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3')
        E.SubElement(el, 'caption', val=caption)


def surface(label, coords, urange, vrange, color, alpha, cond=None):
    cmd = E.SubElement(c, 'command', name='Surface')
    args = (*coords, 'u', *urange, 'v', *vrange)
    E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate(args)})
    E.SubElement(cmd, 'output', a0=label)
    el = base('surfacecartesian3d', label, color, alpha=alpha)
    E.SubElement(el, 'lineStyle', thickness='1', type='0', typeHidden='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)


# controls and texts (2D panel)
text('Title', 'THE ZETA FOLD WELL ON THE TORUS', 25, 22, bold=True, size='2')
num('height', 14.0, limits=(T0, T1), step=DT, x=30, y=70)
num('mode', 0, limits=(0, 1), step=1, x=30, y=120, width=120)
boolean('show_sleeve', True, 'Show all slices (the well sleeve)', 380, 60)
boolean('show_mirror', False, 'Show the fold mirror (equatorial plane)', 380, 100)
num('k', 1, f'round((height-{T0})/{DT})+1')
expr('BottomZeta', '{' + ','.join(f"{s['offset']:.4f}" for s in slices[0]) + '}')
base('list', 'BottomZeta', view=1, show=False)
expr('BottomC', '{' + ','.join(f"{s['offset']:.4f}" for s in slices[1]) + '}')
base('list', 'BottomC', view=1, show=False)
text('ModeRead', 'If(mode<0.5,"mode 0: zeta  -  xi(s)","mode 1: counterexample  xi minus c g  (same two folds)")',
     30, 165, dynamic=True, color=(150, 40, 40))
text('BottomRead', '"well bottom: |x - 1/2| = " + If(mode<0.5,Element(BottomZeta,k),Element(BottomC,k))'
     ' + If(If(mode<0.5,Element(BottomZeta,k),Element(BottomC,k))<0.001,"   (on the fold)","   (OFF the fold: double well)")',
     30, 192, dynamic=True)
text('PlotCaption', 'Left plot: -depth  -(max log|f| - log|f(x+it)|)  against x;  dashed: fold x = 1/2', 30, 700)
text('Lift', 'Torus: meridian u = pi(x - 1/2), revolution v = 2 pi (t-10)/40.  Fold x -> 1-x  =  mirror z -> -z.', 30, 725)
text('Fixed', 'Gold outer equator = x = 1/2 (fold-fixed line, as in Section 17.3). Red = zeta zeros 10 < t < 50.', 30, 750)
text('Credit', 'Author: Shaimaa Said Soltan.  CC BY 4.0.  AI assistance: Claude (Anthropic).', 30, 780,
     color=(110, 110, 120), size='-1')
text('Cite', 'Cite: Soltan (2026), Unfolding and torus geometry, github.com/shaimaasultan/Unfolding-and-torus-geometry',
     30, 800, color=(110, 110, 120), size='-1')

# 2D plot frame
polyline('FoldLine2D', [(0, .5), (0, -6.3)], (200, 150, 20), view=1, thickness=3)
c[-1].find('lineStyle').set('type', '15')
polyline('Rim2D', [(-4, 0), (4, 0)], (160, 160, 170), view=1, thickness=1)

# 3D: torus, fold circle, mirror
surface('Torus', ('(3+cos(u))*cos(v)', '(3+cos(u))*sin(v)', 'sin(u)'), ('0', '2*pi'), ('0', '2*pi'), (155, 140, 185), .12)
polyline('FoldCircle', [torus(0, 2*math.pi*j/240) for j in range(241)], (215, 165, 0), thickness=6)
polyline('CoreCircle', [torus(0, 2*math.pi*j/240, 0) for j in range(241)], (120, 120, 130), thickness=1)
surface('FoldMirror', ('u*cos(v)', 'u*sin(v)', '0'), ('1.6', '4.4'), ('0', '2*pi'), (215, 165, 0), .18, cond='show_mirror')
for j, g in enumerate(zeros):
    point3(f'Zero_{j+1}', torus(0, v_of(g)), (210, 30, 40), size=5,
           cond=None if j > 1 else 'mode<0.5', caption=f'g{j+1}')
for j, (x, t) in enumerate(zc_pair):
    point3(f'OffZero_{j+1}', torus(u_of(x), v_of(t)), (230, 110, 0), size=6, cond='mode>0.5',
           caption=f'x={x:.3f}')
point3('Pole_of_x', torus(math.pi, 0), (90, 90, 95), size=3)   # rim x = -1/2 ~ 3/2 identified (inner equator)

# slices
cols = {0: (35, 100, 220), 1: (205, 85, 20)}
for mode in (0, 1):
    for s in slices[mode]:
        t = s['t']; tag = f"{mode}_{int(round((t - T0)/DT))}"
        pts3 = [torus(u_of(x), v_of(t), radius(d)) for x, d in zip(XS, s['d'])]
        mcond = f'mode{"<" if mode == 0 else ">"}0.5'
        polyline(f'Sleeve_{tag}', pts3, tuple(int(.45*v + 140) for v in cols[mode]), thickness=1,
                 cond=f'show_sleeve && {mcond}')
        polyline(f'Slice_{tag}', pts3, cols[mode], thickness=6, cond=f'abs(height-{t})<0.01 && {mcond}')
        pts2 = [(4*(x - .5), -min(d, DEPTH_CLIP)) for x, d in zip(XS, s['d'])]
        polyline(f'Plot_{tag}', pts2, cols[mode], view=1, thickness=4, cond=f'abs(height-{t})<0.01 && {mcond}')

# views
pers = root.find('gui/perspectives/perspective')
pers.find('panes/pane').set('divider', '.46')
v2d = root.find('euclidianView')
v2d.find('coordSystem').attrib.update(xZero='370', yZero='300', scale='80', yscale='60')
for ax in v2d.findall('axis'): ax.set('label', '4(x - 1/2)' if ax.get('id') == '0' else '-depth')
root.find('euclidianView3D/coordSystem').attrib.update(scale='70', xAngle='28', zAngle='-60')

with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml', 'geogebra_javascript.js', 'geogebra_thumbnail.png'):
            out.writestr(item, src.read(item.filename))
    out.writestr('geogebra.xml', E.tostring(root, encoding='utf-8', xml_declaration=True))
    out.writestr('geogebra_javascript.js', 'function ggbOnInit() {}')

# ------------------------------------------------------------------ independent checks
for mode in (0, 1):
    for s in slices[mode]:
        for x, d in zip(XS, s['d']):
            p = torus(u_of(x), v_of(s['t']), radius(d)); q = torus(u_of(1 - x), v_of(s['t']), radius(d))
            # mirror: the fold x->1-x is z -> -z ; every slice point lies inside the solid torus
            assert abs(p[0] - q[0]) < 1e-12 and abs(p[1] - q[1]) < 1e-12 and abs(p[2] + q[2]) < 1e-12
            rr = math.hypot(math.hypot(p[0], p[1]) - R, p[2]); assert .14 < rr <= 1 + 1e-12
            checks += 2
for g in zeros:
    p = torus(0, v_of(g)); assert abs(math.hypot(p[0], p[1]) - (R + 1)) < 1e-12 and p[2] == 0; checks += 1
with zipfile.ZipFile(DEST) as z: E.fromstring(z.read('geogebra.xml')); checks += 1
info = dict(C.attribution(), file=str(DEST.relative_to(ROOT)), checks=checks,
            lift='u = pi(x-1/2), v = 2 pi (t-10)/40, R = 3, tube radius 1',
            depth='d = max_x log|f| - log|f(x+it)|; drawn radius 1 - 0.85(1 - exp(-min(d,6)/1.5))',
            zeta_bottom_on_fold_all_slices=True, slices_per_mode=len(TS),
            counterexample=dict(t0=t0, bump_centre=TC, beta=BETA, c=CC, offline_pair=zc_pair,
                                heights_with_bottom_off_fold=[min(moved), max(moved)]),
            zeros_marked=zeros)
DATA.write_text(json.dumps(info, indent=1) + '\n', encoding='utf-8')
print(DEST); print(json.dumps({k: v for k, v in info.items() if k != 'zeros_marked'}, indent=1))
