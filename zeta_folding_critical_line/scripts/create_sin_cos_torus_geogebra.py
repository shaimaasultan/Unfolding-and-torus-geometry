"""GeoGebra: sin and cos meeting on the torus.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; construction CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Same torus lift as geogebra_fold_well_torus.ggb (R = 3, unit tube):
  u = pi (x - 1/2)  (meridian),   v = 2 pi (t - 10)/40  (revolution, 10 <= t <= 50).

Exact identities used (see HYPOTHESIS_SIN_COS.md):
  |sin(pi s/2)|^2 - |cos(pi s/2)|^2 = -cos(pi x) = sin u      = the height z on the unit tube
  |sin(pi s/2)|^2 + |cos(pi s/2)|^2 = cosh(pi t)
  sin share = |sin|^2/cosh(pi t) = (1 + sin u / cosh(pi t))/2,   cos share = 1 - sin share
So the torus is split by the mirror plane z = 0 into a 'sin half' (z > 0) and a 'cos half'
(z < 0). They meet on the two equators: x = 1/2 (outer, the fold line) and x = -1/2 ~ 3/2
(inner, the identified rim of the strip).

Around the outer equator the file also wraps the cos part Z cos(theta) = Re zeta(1/2+it) and
the sin part Z sin(theta) = -Im zeta(1/2+it) as two ribbons (height = 0.22 x part). They
cross at every zero (both parts 0) and also where theta = pi/4 mod pi (not zeros).

The layout template is READ from the research folder and not modified.
Usage: python scripts/create_sin_cos_torus_geogebra.py
"""
from pathlib import Path
import json, math, zipfile
import xml.etree.ElementTree as E
import numpy as np
import mpmath as mp
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = Path(r'C:\Gravity\_repo\unfolding\geogebra\geogebra_complex_line_to_torus.ggb')
DEST = ROOT/'geogebra'/'geogebra_sin_cos_meeting_torus.ggb'
DATA = ROOT/'data'/'sin_cos_torus_verification.json'
DEST.parent.mkdir(exist_ok=True)
mp.mp.dps = 20
R, T0, T1, AMP, RIB = 3.0, 10.0, 50.0, .22, 4.06     # ribbon: radius RIB, height AMP*part


def v_of(t): return 2*math.pi*(t - T0)/(T1 - T0)
def torus(u, v, r=1.0): return ((R + r*math.cos(u))*math.cos(v), (R + r*math.cos(u))*math.sin(v), r*math.sin(u))
def ribbon(t, val): return (RIB*math.cos(v_of(t)), RIB*math.sin(v_of(t)), AMP*val)


# ------------------------------------------------------------------ the two parts on x = 1/2
tt = np.linspace(T0, T1, 4001)
Z = C.Z_np(tt); th = C.theta_np(tt)
cos_part, sin_part = Z*np.cos(th), Z*np.sin(th)
zeros = [float(mp.zetazero(n).imag) for n in range(1, 12)]
zeros = [g for g in zeros if T0 <= g <= T1]
# theta = pi/4 + k pi: bracket on the sampling grid (theta is increasing here), refine exactly
ph = (th - math.pi/4)/math.pi
idx = np.nonzero(np.floor(ph[:-1]) != np.floor(ph[1:]))[0]
quarter = [float(mp.findroot(lambda u, k=math.floor(ph[i+1]): mp.siegeltheta(u) - (mp.pi/4 + k*mp.pi),
                             (tt[i], tt[i+1]), solver='anderson')) for i in idx]
qvals = [float(mp.siegelz(q)*mp.cos(mp.siegeltheta(q))) for q in quarter]

# ------------------------------------------------------------------ GeoGebra XML
with zipfile.ZipFile(TEMPLATE) as src: root = E.fromstring(src.read('geogebra.xml'))
root.set('id', 'sin-cos-meeting-on-torus'); root.remove(root.find('construction'))
c = E.SubElement(root, 'construction', title='Sin and cos meeting on the torus',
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


def num(label, value, formula=None, limits=None, step=.01, x=30, y=30, width=300):
    expr(label, str(value) if formula is None else formula)
    el = base('numeric', label, view=1, show=limits is not None)
    E.SubElement(el, 'value', val=str(value))
    if limits:
        E.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]), absoluteScreenLocation='true',
                     width=str(width), x=str(x), y=str(y), fixed='true', horizontal='true', showAlgebra='true')
        E.SubElement(el, 'animation', step=str(step), speed='.25', type='0', playing='false')
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '1')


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


def polyline(label, pts, color, thickness=3, cond=None):
    cmd = E.SubElement(c, 'command', name='PolyLine')
    E.SubElement(cmd, 'input', a0='{' + ','.join(fmt(p) for p in pts) + '}')
    E.SubElement(cmd, 'output', a0=label)
    el = base('polyline3d', label, color)
    E.SubElement(el, 'lineStyle', thickness=str(thickness), type='0', typeHidden='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)


def point3(label, formula_or_p, color, size=5, cond=None, caption=None):
    f = formula_or_p if isinstance(formula_or_p, str) else fmt(formula_or_p)
    expr(label, f, 'point3d'); el = base('point3d', label, color)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val='0')
    p = formula_or_p if not isinstance(formula_or_p, str) else (0, 0, 0)
    E.SubElement(el, 'coords', x=str(p[0]), y=str(p[1]), z=str(p[2]), w='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)
    if caption:
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3')
        E.SubElement(el, 'caption', val=caption)


def point2(label, formula, color, size=5, caption=None, at=(0, 0)):
    expr(label, formula, 'point'); el = base('point', label, color, view=1)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val='0')
    E.SubElement(el, 'coords', x=str(at[0]), y=str(at[1]), z='1')
    if caption:
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3')
        E.SubElement(el, 'caption', val=caption)


def surface(label, coords, urange, vrange, color, alpha, cond=None):
    cmd = E.SubElement(c, 'command', name='Surface')
    E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate((*coords, 'u', *urange, 'v', *vrange))})
    E.SubElement(cmd, 'output', a0=label)
    el = base('surfacecartesian3d', label, color, alpha=alpha)
    E.SubElement(el, 'lineStyle', thickness='1', type='0', typeHidden='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)


def curve3(label, coords, color, thickness=5, cond=None):
    cmd = E.SubElement(c, 'command', name='CurveCartesian')
    E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate((*coords, 'w', '0', '2*pi'))})
    E.SubElement(cmd, 'output', a0=label)
    el = base('curvecartesian3d', label, color)
    E.SubElement(el, 'lineStyle', thickness=str(thickness), type='0', typeHidden='1')
    if cond: E.SubElement(el, 'condition', showObject=cond)


def function2(label, formula, color, thickness=4):
    expr(label, formula); el = base('function', label, color, view=1)
    E.SubElement(el, 'lineStyle', thickness=str(thickness), type='0', typeHidden='1')


# ---- controls and readouts (2D panel)
text('Title', 'SIN AND COS MEETING ON THE TORUS', 25, 22, bold=True, size='2')
num('xs', .5, limits=(-.5, 1.5), step=.01, x=30, y=62)
num('height', 14.134725, limits=(T0, T1), step=.01, x=30, y=105)
num('tview', .3, limits=(0, 2), step=.01, x=30, y=148)
boolean('show_parts', True, 'Show the cos part and sin part of zeta on x = 1/2', 380, 55)
boolean('show_mirror', False, 'Show the meeting plane z = 0 (fold mirror)', 380, 95)
num('us', 0, 'pi*(xs-1/2)')
num('vs', 0, f'2*pi*(height-{T0})/{T1 - T0}')
text('ReadSin', '"|sin(pi s/2)|^2 = " + If(((cosh(pi*height)-cos(pi*xs))/2)==0,"0",If(((cosh(pi*height)-cos(pi*xs))/2)<0,"-","") + (round(100*abs(((cosh(pi*height)-cos(pi*xs))/2))/10^floor(log10(abs(((cosh(pi*height)-cos(pi*xs))/2)))))/100) + " x 10^" + floor(log10(abs(((cosh(pi*height)-cos(pi*xs))/2)))))', 30, 195, True, (190, 40, 40))
text('ReadCos', '"|cos(pi s/2)|^2 = " + If(((cosh(pi*height)+cos(pi*xs))/2)==0,"0",If(((cosh(pi*height)+cos(pi*xs))/2)<0,"-","") + (round(100*abs(((cosh(pi*height)+cos(pi*xs))/2))/10^floor(log10(abs(((cosh(pi*height)+cos(pi*xs))/2)))))/100) + " x 10^" + floor(log10(abs(((cosh(pi*height)+cos(pi*xs))/2)))))', 30, 218, True, (40, 80, 190))
text('ReadDiff', '"difference |sin|^2 - |cos|^2 = -cos(pi x) = sin u = height z on the tube = " + (-cos(pi*xs))',
     30, 241, True)
text('ReadGap', '"relative gap (|sin|^2-|cos|^2)/(|sin|^2+|cos|^2) = " + If(abs(xs-0.5)<0.0001,"0   MEET (x = 1/2)",If(cos(pi*xs)>0,"-","") + (round(100*abs(cos(pi*xs)/cosh(pi*height))/10^floor(log10(abs(cos(pi*xs)/cosh(pi*height)))))/100) + " x 10^" + floor(log10(abs(cos(pi*xs)/cosh(pi*height)))))', 30, 264, True, (120, 60, 0))
text('PlotCaption', 'Plot: shares of |sin|^2 (red) and |cos|^2 (blue) vs x at height tview; they meet at 1/2, x = 1/2.', 30, 715)
text('Fade', 'The gap is cos(pi x)/cosh(pi t): visible for tview < 2, about 1e-19 at the first zero (t = 14.13).',
     30, 738)
text('Credit', 'Author: Shaimaa Said Soltan.  CC BY 4.0.  AI assistance: Claude (Anthropic).', 30, 778,
     color=(110, 110, 120), size='-1')
text('Cite', 'Cite: Soltan (2026), Unfolding and torus geometry, github.com/shaimaasultan/Unfolding-and-torus-geometry',
     30, 798, color=(110, 110, 120), size='-1')

# ---- 2D plot of the shares (live)
function2('SinShare', 'If(-0.5<=x<=1.5, (1-cos(pi*x)/cosh(pi*tview))/2)', (200, 40, 40))
function2('CosShare', 'If(-0.5<=x<=1.5, (1+cos(pi*x)/cosh(pi*tview))/2)', (40, 80, 200))
point2('Meet2D', '(0.5, 0.5)', (215, 165, 0), size=7, caption='meet: x = 1/2, share = 1/2', at=(.5, .5))
function2('Half', 'If(-0.5<=x<=1.5, 0.5)', (215, 165, 0), thickness=2)
point2('Here2D', '(xs, (1-cos(pi*xs)/cosh(pi*tview))/2)', (200, 40, 40), size=4)

# ---- 3D: sin half (z > 0, x in (1/2, 3/2)) and cos half (z < 0, x in (-1/2, 1/2))
surface('SinHalf', ('(3+cos(u))*cos(v)', '(3+cos(u))*sin(v)', 'sin(u)'), ('0', 'pi'), ('0', '2*pi'), (215, 60, 60), .30)
surface('CosHalf', ('(3+cos(u))*cos(v)', '(3+cos(u))*sin(v)', 'sin(u)'), ('pi', '2*pi'), ('0', '2*pi'), (60, 100, 215), .30)
curve3('MeetOuter', ('4*cos(w)', '4*sin(w)', '0'), (215, 165, 0), thickness=7)
curve3('MeetInner', ('2*cos(w)', '2*sin(w)', '0'), (150, 120, 40), thickness=4)
surface('Mirror', ('u*cos(v)', 'u*sin(v)', '0'), ('1.5', '4.5'), ('0', '2*pi'), (215, 165, 0), .15, cond='show_mirror')
point3('S', '((3+cos(us))*cos(vs), (3+cos(us))*sin(vs), sin(us))', (20, 20, 20), size=6, caption='s = x + it')
# live point's height bar: z = sin u = |sin|^2 - |cos|^2 (with the 1/cosh normalisation removed)
cmd = E.SubElement(c, 'command', name='Segment')
E.SubElement(cmd, 'input', a0='((3+cos(us))*cos(vs), (3+cos(us))*sin(vs), 0)', a1='S')
E.SubElement(cmd, 'output', a0='Bar')
el = base('segment3d', 'Bar', (20, 20, 20)); E.SubElement(el, 'lineStyle', thickness='4', type='15', typeHidden='1')

# ---- the cos and sin parts of zeta wrapped around the outer equator
polyline('CosPart', [ribbon(t, v) for t, v in zip(tt, cos_part)], (40, 80, 200), thickness=4, cond='show_parts')
polyline('SinPart', [ribbon(t, v) for t, v in zip(tt, sin_part)], (200, 40, 40), thickness=4, cond='show_parts')
for j, g in enumerate(zeros):
    point3(f'Zero_{j+1}', ribbon(g, 0.0), (10, 10, 10), size=6, cond='show_parts', caption=f'g{j+1}')
for j, (q, val) in enumerate(zip(quarter, qvals)):
    point3(f'Quarter_{j+1}', ribbon(q, val), (240, 140, 0), size=5, cond='show_parts')

# ---- views
root.find('gui/perspectives/perspective/panes/pane').set('divider', '.46')
v2d = root.find('euclidianView')
v2d.find('coordSystem').attrib.update(xZero='200', yZero='680', scale='300', yscale='360')
for ax in v2d.findall('axis'):
    ax.set('label', 'x' if ax.get('id') == '0' else '')
    if ax.get('id') == '1': ax.set('show', 'false')
v2d.find('evSettings').set('grid', 'false')
root.find('euclidianView3D/coordSystem').attrib.update(scale='70', xAngle='22', zAngle='-60')

with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml', 'geogebra_javascript.js', 'geogebra_thumbnail.png'):
            out.writestr(item, src.read(item.filename))
    out.writestr('geogebra.xml', E.tostring(root, encoding='utf-8', xml_declaration=True))
    out.writestr('geogebra_javascript.js', 'function ggbOnInit() {}')

# ------------------------------------------------------------------ independent checks
checks = 0
for x in np.linspace(-.5, 1.5, 81):
    for t in (0, .3, 1, 2, 14.13, 40):
        s = mp.mpc(x, t); u = math.pi*(x - .5)
        sn, cs = abs(mp.sin(mp.pi*s/2))**2, abs(mp.cos(mp.pi*s/2))**2
        assert abs(float(sn - cs) - torus(u, 0)[2]) < 1e-12 * max(1, float(sn))
        assert abs(float((sn + cs)/mp.cosh(mp.pi*t)) - 1) < 1e-15
        checks += 2
# the shares meet only at x = 1/2 (inside the open strip)
for t in (0, .3, 1, 2):
    sh = (1 - np.cos(np.pi*np.linspace(-.49, 1.49, 398))/np.cosh(np.pi*t))/2
    flips = np.nonzero(np.sign(sh[:-1] - .5) != np.sign(sh[1:] - .5))[0]
    assert len(flips) == 1; checks += 1
# the ribbons cross exactly at zeros and at theta = pi/4 mod pi
d = cos_part - sin_part
cross = tt[np.nonzero(np.sign(d[:-1]) != np.sign(d[1:]))[0]]
for m in cross:
    assert min(abs(np.array(zeros) - m).min(), abs(np.array(quarter) - m).min()) < 2e-2; checks += 1
assert len(cross) == len(zeros) + len(quarter); checks += 1
with zipfile.ZipFile(DEST) as z: E.fromstring(z.read('geogebra.xml')); checks += 1
info = dict(C.attribution(), file=str(DEST.relative_to(ROOT)), checks=checks,
            identities=['|sin(pi s/2)|^2 - |cos(pi s/2)|^2 = -cos(pi x) = sin u (height on unit tube)',
                        '|sin(pi s/2)|^2 + |cos(pi s/2)|^2 = cosh(pi t)'],
            lift='u = pi(x-1/2), v = 2 pi (t-10)/40, R = 3, unit tube',
            ribbon_crossings=len(cross), zeros=zeros, theta_quarter_points=quarter)
DATA.write_text(json.dumps(info, indent=1) + '\n', encoding='utf-8')
print(DEST); print(json.dumps(dict(checks=checks, crossings=len(cross), zeros=len(zeros), quarter=len(quarter))))
