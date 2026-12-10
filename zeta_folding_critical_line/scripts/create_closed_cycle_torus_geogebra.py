"""GeoGebra: does the Z loop meet the teal x = 0 and x = 1/2 lines only when it closes a cycle?

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; construction CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

The trajectory of Soltan's Z = e(A+iB) + exp(pi + B sin(Ah)) exp(-iAh), h = S ln S / pi
(lift: revolution angle h, meridian angle q = A h, height -sin q) is drawn on the model's
elliptic torus (circular tube, R = sqrt(1+sqrt2), tau = i 2^(-1/4)), together with the teal
level lines Re wp' = 0 (x = 0) and Re wp' = 1/2 (x = 1/2). Slider j picks one of the 12 values
of A of CLOSED_CYCLE_TEST.md, slider S runs the point as in the model's own file; every crossing
reached so far is marked by kind (half revolution, planar-cycle closure, mid-cycle).
The numerical core (wp', the crossings) is taken from scripts/test_closed_cycle_hypothesis.py.
The research folder is only READ (layout template).
Usage: python scripts/create_closed_cycle_torus_geogebra.py
"""
from pathlib import Path
import json, math, zipfile
import xml.etree.ElementTree as E
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
src = (HERE/'test_closed_cycle_hypothesis.py').read_text(encoding='utf-8')
exec(compile(src[:src.index('# ------------------------------------------------------------------ the test over many A')],
             'closed_cycle_core', 'exec'))          # defines wpp_mp, wpp_np, model_ab, crossings, closure_kind, K, C, ...

ROOT = HERE.parent
MODEL = Path(r'C:\Gravity\_repo\unfolding')
TEMPLATE = MODEL/'geogebra'/'geogebra_complex_line_to_torus.ggb'
DEST = ROOT/'geogebra'/'geogebra_closed_cycle_torus.ggb'
DATA = ROOT/'data'/'closed_cycle_torus_verification.json'
R = float(Rm); Rs = f'{R:.12f}'; Ks = f'{K:.12f}'
H_USER = 20*math.log(20)/math.pi

cases = [('1', 1), ('2', 2), ('3', 3), ('4', 4), ('5', 5), ('1/2', .5), ('3/2', 1.5), ('5/2', 2.5), ('2/3', 2/3),
         ('sqrt 2', math.sqrt(2)), ('golden', (1 + math.sqrt(5))/2), ('pi', math.pi)]
closes = ['after 1 revolution']*5 + ['after 2 revolutions']*3 + ['after 3 revolutions'] + ['never (A irrational)']*3


def P(u, v): return ((R + math.cos(u))*math.cos(v), (R + math.cos(u))*math.sin(v), math.sin(u))


def um_of_b(b): return 2*math.atan2(K*math.sin(math.pi*b), math.cos(math.pi*b))


def traj(h, A): return ((R + math.cos(A*h))*math.cos(h), (R + math.cos(A*h))*math.sin(h), -math.sin(A*h))


# ------------------------------------------------------------------ crossings for every case (h up to the slider end)
cat = {k: [] for k in ('x0_half', 'x0_planar', 'x0_mid', 'xh_mid', 'xh_other')}
for name, A in cases:
    c0 = crossings(A, 0., H_USER); ch = crossings(A, .5, H_USER)
    k0 = [closure_kind(x, A) for x in c0]; kh = [closure_kind(x, A) for x in ch]
    cat['x0_half'].append([x for x, k in zip(c0, k0) if k == 'half'])
    cat['x0_planar'].append([x for x, k in zip(c0, k0) if k == 'planar'])
    cat['x0_mid'].append([x for x, k in zip(c0, k0) if k is None])
    cat['xh_mid'].append([x for x, k in zip(ch, kh) if k is None])
    cat['xh_other'].append([x for x, k in zip(ch, kh) if k is not None])
    print(name, len(c0), len(ch))

# ------------------------------------------------------------------ teal level lines (flat torus contours)
ga = np.linspace(0, 1, 401); GA, GB = np.meshgrid(ga, ga)
W = wpp_np(GA, GB); Wr = np.where(np.abs(W) > 300, np.nan, W.real)
cs = plt.contour(GA, GB, Wr, levels=[0., .5]); plt.close('all')
segs = {0: [s for s in cs.allsegs[0] if len(s) > 3], 1: [s for s in cs.allsegs[1] if len(s) > 3]}
# the meridians a = 0 and a = 1/2 lie in x = 0 exactly; add them whole (the contour grid only approximates them)
merid = [np.column_stack([np.full(200, a0), np.linspace(.02, .98, 200)]) for a0 in (0., .5)]

# ------------------------------------------------------------------ GeoGebra XML
with zipfile.ZipFile(TEMPLATE) as z_: root = E.fromstring(z_.read('geogebra.xml'))
root.set('id', 'closed-cycle-teal-torus'); root.remove(root.find('construction'))
c = E.SubElement(root, 'construction', title='Z loop and the teal x = 0, x = 1/2 lines: closed cycles',
                 author='Shaimaa Said Soltan', date='2026-12-09')


def expr(label, formula, kind=None):
    a = dict(label=label, exp=formula)
    if kind: a['type'] = kind
    E.SubElement(c, 'expression', a)


def base(kind, label, color=(45, 65, 90), view=4, show=True, alpha=0.):
    el = E.SubElement(c, 'element', type=kind, label=label)
    E.SubElement(el, 'show', object=str(show).lower(), label='false', ev='8' if view == 1 else '5')
    E.SubElement(el, 'objColor', r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha=str(alpha))
    E.SubElement(el, 'layer', val='0'); E.SubElement(el, 'labelMode', val='0'); E.SubElement(el, 'auxiliary', val='true')
    return el


def cond(el, cnd):
    if cnd: E.SubElement(el, 'condition', showObject=cnd)


def num(label, value, formula=None, limits=None, step=1, x=30, y=30, width=300, speed='1'):
    expr(label, str(value) if formula is None else formula)
    el = base('numeric', label, view=1, show=limits is not None); E.SubElement(el, 'value', val=str(value))
    if limits:
        E.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]), absoluteScreenLocation='true', width=str(width),
                     x=str(x), y=str(y), fixed='true', horizontal='true', showAlgebra='true')
        E.SubElement(el, 'animation', step=str(step), speed=speed, type='0', playing='false')
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '1')


def text(label, content, x, y, dynamic=False, color=(30, 30, 40), size='0', bold=False, cnd=None):
    expr(label, content if dynamic else json.dumps(content), 'text')
    el = base('text', label, color=color, view=1)
    E.SubElement(el, 'isLaTeX', val='false'); E.SubElement(el, 'absoluteScreenLocation', x=str(x), y=str(y))
    E.SubElement(el, 'font', serif='false', sizeM='1', size=size, style='1' if bold else '0'); cond(el, cnd)


def ptext(label, content, xy, color=(60, 60, 60)):
    cmd = E.SubElement(c, 'command', name='Text')
    E.SubElement(cmd, 'input', a0=json.dumps(content), a1=f'({xy[0]},{xy[1]})'); E.SubElement(cmd, 'output', a0=label)
    el = base('text', label, color=color, view=1); E.SubElement(el, 'isLaTeX', val='false')
    E.SubElement(el, 'font', serif='false', sizeM='1', size='-1', style='0')


def F(p): return '(' + ','.join(format(v, '.5f') for v in p) + ')'


def polyline(label, pts, color, view=4, thick=3, cnd=None, dash=False):
    cmd = E.SubElement(c, 'command', name='PolyLine')
    E.SubElement(cmd, 'input', a0='{' + ','.join(F(p) for p in pts) + '}'); E.SubElement(cmd, 'output', a0=label)
    el = base('polyline3d' if view == 4 else 'polyline', label, color, view=view)
    E.SubElement(el, 'lineStyle', thickness=str(thick), type='15' if dash else '0', typeHidden='1'); cond(el, cnd)


def point(label, formula, color, view=4, size=5, caption=None, at=(0, 0, 0), style='0'):
    three = view == 4
    expr(label, formula, 'point3d' if three else 'point')
    el = base('point3d' if three else 'point', label, color, view=view)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val=style)
    E.SubElement(el, 'coords', **(dict(x=str(at[0]), y=str(at[1]), z=str(at[2]), w='1') if three
                                  else dict(x=str(at[0]), y=str(at[1]), z='1')))
    if caption:
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3'); E.SubElement(el, 'caption', val=caption)


def dlist(label, formula, color, view=4, size=5, style='0'):
    expr(label, formula); el = base('list', label, color, view=view)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val=style)


def curve(label, coords, t0, t1, color, thick=4, dash=False, alpha=0.):
    cmd = E.SubElement(c, 'command', name='CurveCartesian')
    E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate((*coords, 't', t0, t1))}); E.SubElement(cmd, 'output', a0=label)
    el = base('curvecartesian3d', label, color, alpha=alpha)
    E.SubElement(el, 'lineStyle', thickness=str(thick), type='15' if dash else '0', typeHidden='1')


def nested(vals): return '{' + ','.join('{' + ','.join(f'{v:.9f}' for v in row) + '}' for row in vals) + '}'


# ------------------------------------------------------------------ controls and data
text('Title', 'Z LOOP vs TEAL x = 0 / x = 1/2 : DO THEY MEET ONLY AT CLOSED CYCLES?', 25, 20, bold=True, size='1')
num('j', 3, limits=(1, len(cases)), step=1, x=30, y=62, width=240)
num('S', 1, limits=(1, 20), step=.01, x=320, y=62, width=240, speed='.15')
expr('Alist', '{' + ','.join(f'{A:.12f}' for _, A in cases) + '}'); base('list', 'Alist', view=1, show=False)
expr('Aname', '{' + ','.join(json.dumps(n) for n, _ in cases) + '}'); base('list', 'Aname', view=1, show=False)
expr('Close', '{' + ','.join(json.dumps(t) for t in closes) + '}'); base('list', 'Close', view=1, show=False)
num('A', 3, 'Element(Alist,j)'); num('hh', 0, 'S*ln(S)/pi'); num('RR', R, Rs)
for k, rows in cat.items():
    expr('All_' + k, nested(rows)); base('list', 'All_' + k, view=1, show=False)
    expr('H_' + k, f'Element(All_{k},j)'); base('list', 'H_' + k, view=1, show=False)
for lab, cap, script, x in (('Play', 'Play S', 'StartAnimation(S,true)', 30), ('Pause', 'Pause', 'StartAnimation(S,false)', 120),
                            ('Restart', 'Restart', 'StartAnimation(S,false)\nSetValue(S,1)', 210)):
    expr(lab, json.dumps(cap), 'button'); el = base('button', lab, view=1); E.SubElement(el, 'caption', val=cap)
    E.SubElement(el, 'absoluteScreenLocation', x=str(x), y='100'); E.SubElement(el, 'ggbscript', onClick=script)

cnt = lambda k: f'CountIf(x<=hh, H_{k})'
text('ReadA', '"A = " + Element(Aname,j) + "   (Z winds A times round the tube per revolution; full closure " + Element(Close,j) + ")"', 30, 150, True, (150, 40, 40))
text('ReadH', '"h = " + hh + " = " + (hh/(2*pi)) + " revolutions;   q = A h = " + (A*hh/(2*pi)) + " tube turns"', 30, 174, True)
text('ReadC', '"closed planar loops of Z so far (q = 2 pi k): " + floor(A*hh/(2*pi)) + "     half revolutions (h = k pi): " + floor(hh/pi)', 30, 198, True, (20, 20, 20))
text('Read0', f'"crossings of x = 0 so far:  at h = k pi: " + {cnt("x0_half")} + "   at a planar closure: " + {cnt("x0_planar")} + "   mid-cycle: " + {cnt("x0_mid")}', 30, 228, True, (190, 110, 0))
text('Read5', f'"crossings of x = 1/2 so far: at any closure: " + {cnt("xh_other")} + "   mid-cycle: " + {cnt("xh_mid")}', 30, 252, True, (0, 120, 120))
text('Verdict', 'Most meetings are mid-cycle; x = 1/2 is never met at a closure. x = 0 holds the whole meridians h = 0, pi,', 30, 284)
text('Verdict2', 'and a planar closure lands on x = 0 (at the fold point zeta = 1/2) only when the numerator of A is even.', 30, 304)
text('Key', 'Markers: grey = x=0 at h = k pi, red = x=0 at a planar closure, orange = x=0 mid-cycle, teal = x=1/2 mid-cycle,', 30, 334, color=(90, 90, 90), size='-1')
text('Key2', 'black squares = planar loop of Z closes (q = 2 pi k), red star = start / full closure = pole O of wp\'.', 30, 352, color=(90, 90, 90), size='-1')
text('Credit', 'Author: Shaimaa Said Soltan.  CC BY 4.0.  AI assistance: Claude (Anthropic).', 30, 778, color=(110, 110, 120), size='-1')
text('Cite', 'Cite: Soltan (2026), Unfolding and torus geometry, github.com/shaimaasultan/Unfolding-and-torus-geometry',
     30, 798, color=(110, 110, 120), size='-1')

# ------------------------------------------------------------------ 2D: the flat torus square (a, b)
polyline('Square', [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], (90, 90, 90), view=1, thick=2)
for lvl, col, lab in ((0, (217, 140, 0), 'F0'), (1, (0, 128, 128), 'F5')):
    for i, s in enumerate(segs[lvl]):
        polyline(f'{lab}_{i}', s[::max(1, len(s)//120)], col, view=1, thick=3)
for i, s in enumerate(merid):
    polyline(f'F0m_{i}', s[::10], (217, 140, 0), view=1, thick=3)
for k, (name, A) in enumerate(cases):                      # flat path of each case, split where it wraps
    h = np.linspace(0, H_USER, 4000); a, b = model_ab(h, A)
    br = np.nonzero((np.abs(np.diff(a)) > .5) | (np.abs(np.diff(b)) > .5))[0] + 1
    for i, (sa, sb) in enumerate(zip(np.split(a, br), np.split(b, br))):
        if len(sa) > 1:
            polyline(f'Flat{k+1}_{i}', list(zip(sa[::8].tolist() + [sa[-1]], sb[::8].tolist() + [sb[-1]])), (100, 140, 210),
                     view=1, thick=1, cnd=f'j=={k+1}')
bexpr = f'atan2(sin(-A*{{h}}/2),{Ks}*cos(-A*{{h}}/2))/pi'
fl = lambda hx: (f'({hx}/(2*pi)-floor({hx}/(2*pi)), {bexpr.format(h=hx)}-floor({bexpr.format(h=hx)}))')
point('Now2D', fl('hh'), (35, 100, 220), view=1, size=6)
for k, col, sty in (('x0_half', (90, 90, 90), '0'), ('x0_planar', (220, 30, 30), '0'), ('x0_mid', (230, 150, 0), '0'),
                    ('xh_mid', (0, 140, 140), '0'), ('xh_other', (0, 140, 140), '0')):
    dlist(f'M2_{k}', f'Sequence({fl(f"Element(H_{k},i)")}, i, 1, {cnt(k)})', col, view=1, size=4, style=sty)
dlist('Closures2D', f'Sequence({fl("(2*pi*k/A)")}, k, 1, floor(A*hh/(2*pi)))', (0, 0, 0), view=1, size=4, style='10')
ptext('AxA', 'a = h / 2pi  (revolution)', (.3, -.07)); ptext('AxB', 'b (tube, from q)', (-.17, 1.03))
ptext('Lab0', 'orange: x = 0', (1.03, .9), (217, 140, 0)); ptext('Lab5', 'teal: x = 1/2', (1.03, .83), (0, 128, 128))

# ------------------------------------------------------------------ 3D
cmd = E.SubElement(c, 'command', name='Surface')
E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate(
    (f'({Rs}+cos(u))*cos(v)', f'({Rs}+cos(u))*sin(v)', 'sin(u)', 'u', '0', '2*pi', 'v', '0', '2*pi'))})
E.SubElement(cmd, 'output', a0='Torus')
el = base('surfacecartesian3d', 'Torus', (155, 140, 185), alpha=.18); E.SubElement(el, 'lineStyle', thickness='1', type='0', typeHidden='1')


def lift(s): return [P(um_of_b(b), 2*math.pi*a) for a, b in s]


for lvl, col, lab in ((0, (217, 140, 0), 'T0'), (1, (0, 128, 128), 'T5')):
    for i, s in enumerate(segs[lvl]):
        polyline(f'{lab}_{i}', lift(s[::max(1, len(s)//150)]), col, thick=4)
for i, s in enumerate(merid):
    polyline(f'T0m_{i}', lift(s[::5]), (217, 140, 0), thick=4)
tr = lambda hx: (f'({Rs}+cos(A*{hx}))*cos({hx})', f'({Rs}+cos(A*{hx}))*sin({hx})', f'-sin(A*{hx})')
curve('FullPath', tr('t'), '0', f'{H_USER:.6f}', (150, 175, 215), thick=2)
curve('Trace', tr('t'), '0', 'hh', (35, 100, 220), thick=6)
point('Zpt', '(' + ','.join(tr('hh')) + ')', (35, 100, 220), size=8)
p3 = lambda hx: '(' + ','.join(tr(hx)) + ')'
for k, col in (('x0_half', (90, 90, 90)), ('x0_planar', (220, 30, 30)), ('x0_mid', (230, 150, 0)),
               ('xh_mid', (0, 140, 140)), ('xh_other', (0, 140, 140))):
    dlist(f'M3_{k}', f'Sequence({p3(f"Element(H_{k},i)")}, i, 1, {cnt(k)})', col, size=6)
dlist('Closures3D', f'Sequence({p3("(2*pi*k/A)")}, k, 1, floor(A*hh/(2*pi)))', (0, 0, 0), size=5, style='10')
point('PoleO', F(P(0, 0)), (220, 0, 0), size=7, caption='start = pole O', at=P(0, 0), style='3')
point('FoldHalf', F(P(0, math.pi)), (217, 140, 0), size=7, caption='fold point zeta = 1/2', at=P(0, math.pi), style='2')

# ------------------------------------------------------------------ views and write
root.find('gui/perspectives/perspective/panes/pane').set('divider', '.46')
v2d = root.find('euclidianView')
v2d.find('coordSystem').attrib.update(xZero='70', yZero='735', scale='330', yscale='330')
for ax in v2d.findall('axis'): ax.set('show', 'false')
v2d.find('evSettings').set('grid', 'false')
root.find('euclidianView3D/coordSystem').attrib.update(scale='95', xAngle='35', zAngle='-60')
with zipfile.ZipFile(TEMPLATE) as z_, zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as out:
    for item in z_.infolist():
        if item.filename not in ('geogebra.xml', 'geogebra_javascript.js', 'geogebra_thumbnail.png'):
            out.writestr(item, z_.read(item.filename))
    out.writestr('geogebra.xml', E.tostring(root, encoding='utf-8', xml_declaration=True))
    out.writestr('geogebra_javascript.js', 'function ggbOnInit() {}')

# ------------------------------------------------------------------ independent checks
checks = 0
for (name, A) in cases:                                      # the drawn path equals the model-torus lift of model_ab
    for h in np.linspace(0, H_USER, 60):
        a, b = model_ab(np.array([h]), A); assert math.dist(traj(h, A), P(um_of_b(float(b[0])), 2*math.pi*float(a[0]))) < 1e-9; checks += 1
for k, rows in cat.items():                                  # every marker really is on its teal line
    lvl = .5 if k.startswith('xh') else 0.
    for (name, A), row in zip(cases, rows):
        for h in row:
            a, b = model_ab(np.array([h]), A); w = wpp_mp(float(a[0]), float(b[0]))
            assert abs(w.real - lvl) < 1e-7*(1 + abs(w)); checks += 1
for lvl in (0, 1):                                           # contour lines lie on their level (grid accuracy)
    for s in segs[lvl]:
        for a, b in s[::40]:
            w = wpp_mp(float(a), float(b)); assert abs(w.real - .5*lvl) < 2e-2*(1 + abs(w)); checks += 1
for e in E.fromstring(zipfile.ZipFile(DEST).read('geogebra.xml')).iter('expression'):
    assert e.get('exp').count('(') == e.get('exp').count(')'); checks += 1
counts = {n: {k: len(cat[k][i]) for k in cat} for i, (n, _) in enumerate(cases)}
DATA.write_text(json.dumps(dict(C.attribution(), file=str(DEST.relative_to(ROOT)), checks=checks, h_max=H_USER,
                                contour_segments={'x=0': len(segs[0]) + 2, 'x=1/2': len(segs[1])},
                                crossings_up_to_h_max=counts), indent=1) + '\n', encoding='utf-8')
print(DEST); print(json.dumps(dict(checks=checks, segs=[len(segs[0]), len(segs[1])])))
