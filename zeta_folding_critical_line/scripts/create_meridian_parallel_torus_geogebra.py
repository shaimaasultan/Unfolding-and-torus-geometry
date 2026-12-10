"""GeoGebra: meridian (cos) and parallel (sin) along the teal x = 1/2 line of the model torus.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for calculations, code and document preparation.
License: code MIT; construction CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Mode 0 - the model's elliptic torus (circular tube, R = sqrt(1+sqrt2), tau = i 2^(-1/4)):
  teal x = 1/2 line  wp'(zeta(T)) = 1/2 + iT  (branch 2, through Z1-Z6), T from 0 to 10^6;
  slider k walks along it (uniform in log10(1+T)); blue meridian circle = cos part (angle u),
  red parallel circle = sin part (angle v); gold diagonal u = v = where the parts meet.
Mode 1 - zeta's own phase: the fold circle x = 1/2 with each zero at parallel angle
  theta(gamma) (= pi^2 e h(t/2pi e) - pi/8), Gram ticks at theta = k pi, half-way phases at
  theta = pi/2 + k pi; histogram of the steps (theta_{n+1}-theta_n)/pi.
See MERIDIAN_PARALLEL_TEST.md. The research folder is only READ (layout template, Z1-Z6 data).
Usage: python scripts/create_meridian_parallel_torus_geogebra.py
"""
from pathlib import Path
import json, math, zipfile
import xml.etree.ElementTree as E
import numpy as np
import mpmath as mp
import zeta_fold_core as C

ROOT = Path(__file__).resolve().parents[1]
MODEL = Path(r'C:\Gravity\_repo\unfolding')
TEMPLATE = MODEL/'geogebra'/'geogebra_complex_line_to_torus.ggb'
DEST = ROOT/'geogebra'/'geogebra_meridian_parallel_teal_half.ggb'
DATA = ROOT/'data'/'meridian_parallel_torus_verification.json'
mp.mp.dps = 30

# ------------------------------------------------------------------ model torus and the teal line
tI = mp.power(2, -mp.mpf(1)/4); Rm = mp.sqrt(1 + mp.sqrt(2)); K = mp.sqrt((Rm + 1)/(Rm - 1))
q = mp.exp(-mp.pi*tI); th2, th3, th4 = [mp.jtheta(j, 0, q)**4 for j in (2, 3, 4)]
e1 = mp.pi**2*(th3 + th4)/3; e2 = mp.pi**2*(th2 - th4)/3; e3 = -mp.pi**2*(th2 + th3)/3
g2 = -4*(e1*e2 + e1*e3 + e2*e3); d = mp.sqrt(e1 - e3); m = (e2 - e3)/(e1 - e3)
R = float(Rm)


def wp(z):
    s = mp.ellipfun('sn', d*z, m); c = mp.ellipfun('cn', d*z, m); n = mp.ellipfun('dn', d*z, m)
    return e3 + (e1 - e3)/s**2, -2*d**3*c*n/s**3


def ang(z):
    b = float(z.imag/tI)
    return 2*math.atan2(float(K)*math.sin(math.pi*b), math.cos(math.pi*b)), 2*math.pi*float(z.real)


def P(u, v, r=1.0): return ((R + r*math.cos(u))*math.cos(v), (R + r*math.cos(u))*math.sin(v), r*math.sin(u))


contours = json.loads((MODEL/'data/torus_zeta_contours.json').read_text(encoding='utf-8'))
st = [r for r in contours['branches'][contours['highlighted_branch'] - 1] if abs(r['T']) < 1e-12][0]
zeros = json.loads((ROOT/'data/zeta_fold_results.json').read_text(encoding='utf-8'))['counting']['zeros']
S_slider = np.round(np.arange(0, 6.0001, .01), 2)              # s = log10(1+T)
T_slider = 10**S_slider - 1
meet = dict(uv0=[0.903242, 50.715371], cos_sin=[1140.313104], uv_pi=[109.397521])  # MERIDIAN_PARALLEL_TEST.md
Z_MARK = 30
targets = np.unique(np.concatenate([np.arange(0, 60, .02), np.arange(60, 1000, .25), np.geomspace(1000, 1e6, 800),
                                    T_slider, zeros[:Z_MARK], sum(meet.values(), [])]))
z = mp.mpc(st['a'], st['b']*tI); Tp = 0.0; path = {}
for T in targets:
    Y = mp.mpc(.5, T)
    if T > 0:
        x, _ = wp(z); z = z + 1j*(T - Tp)/(6*x*x - g2/2)
    for _ in range(30):
        x, y = wp(z); stp = (y - Y)/(6*x*x - g2/2); z -= stp
        if abs(stp) < mp.mpf(10)**-25: break
    assert abs(wp(z)[1] - Y) < 1e-18*(1 + abs(Y))
    path[float(T)] = ang(z); Tp = T
Ts = np.array(sorted(path)); U = np.unwrap([path[t][0] for t in Ts]); V = np.array([path[t][1] for t in Ts])
idx = {t: i for i, t in enumerate(Ts)}
def at(T):
    i = idx.get(float(T))
    if i is None:
        i = int(np.argmin(np.abs(Ts - float(T)))); assert abs(Ts[i] - float(T)) < 1e-9
    return U[i], V[i]

# ------------------------------------------------------------------ zeta's own phase
th = np.array([float(mp.siegeltheta(g)) for g in zeros])
steps = np.diff(th)/np.pi
hist, edges = np.histogram(steps, bins=np.arange(0, 3.01, .1))

# ------------------------------------------------------------------ GeoGebra XML helpers
with zipfile.ZipFile(TEMPLATE) as src: root = E.fromstring(src.read('geogebra.xml'))
root.set('id', 'meridian-parallel-teal-half'); root.remove(root.find('construction'))
c = E.SubElement(root, 'construction', title='Meridian (cos) and parallel (sin) on the teal x = 1/2 line',
                 author='Shaimaa Said Soltan', date='2026-12-09')


def expr(label, formula, kind=None):
    a = dict(label=label, exp=formula)
    if kind: a['type'] = kind
    E.SubElement(c, 'expression', a)


def base(kind, label, color=(45, 65, 90), view=4, show=True, alpha=0.):
    el = E.SubElement(c, 'element', type=kind, label=label)
    E.SubElement(el, 'show', object=str(show).lower(), label='false', ev='8' if view == 1 else '5')
    E.SubElement(el, 'objColor', r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha=str(alpha))
    E.SubElement(el, 'layer', val='0'); E.SubElement(el, 'labelMode', val='0')
    E.SubElement(el, 'auxiliary', val='true')
    return el


def cond(el, cnd):
    if cnd: E.SubElement(el, 'condition', showObject=cnd)


def num(label, value, formula=None, limits=None, step=1, x=30, y=30, width=320):
    expr(label, str(value) if formula is None else formula)
    el = base('numeric', label, view=1, show=limits is not None)
    E.SubElement(el, 'value', val=str(value))
    if limits:
        E.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]), absoluteScreenLocation='true',
                     width=str(width), x=str(x), y=str(y), fixed='true', horizontal='true', showAlgebra='true')
        E.SubElement(el, 'animation', step=str(step), speed='1', type='0', playing='false')
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '1')


def lst(label, values, fmtv='.6f'):
    expr(label, '{' + ','.join(format(v, fmtv) for v in values) + '}'); base('list', label, view=1, show=False)


def text(label, content, x, y, dynamic=False, color=(30, 30, 40), size='0', bold=False, cnd=None):
    expr(label, content if dynamic else json.dumps(content), 'text')
    el = base('text', label, color=color, view=1)
    E.SubElement(el, 'isLaTeX', val='false'); E.SubElement(el, 'absoluteScreenLocation', x=str(x), y=str(y))
    E.SubElement(el, 'font', serif='false', sizeM='1', size=size, style='1' if bold else '0'); cond(el, cnd)


def ptext(label, content, xy, color=(60, 60, 60), cnd=None):
    cmd = E.SubElement(c, 'command', name='Text')
    E.SubElement(cmd, 'input', a0=json.dumps(content), a1=f'({xy[0]},{xy[1]})'); E.SubElement(cmd, 'output', a0=label)
    el = base('text', label, color=color, view=1); E.SubElement(el, 'isLaTeX', val='false')
    E.SubElement(el, 'font', serif='false', sizeM='1', size='0', style='0'); cond(el, cnd)


def F(p): return '(' + ','.join(format(v, '.6f') for v in p) + ')'


def polyline(label, pts, color, view=4, thick=3, cnd=None, dash=False):
    cmd = E.SubElement(c, 'command', name='PolyLine')
    E.SubElement(cmd, 'input', a0='{' + ','.join(F(p) for p in pts) + '}'); E.SubElement(cmd, 'output', a0=label)
    el = base('polyline3d' if view == 4 else 'polyline', label, color, view=view)
    E.SubElement(el, 'lineStyle', thickness=str(thick), type='15' if dash else '0', typeHidden='1'); cond(el, cnd)


def point(label, formula, color, view=4, size=5, cnd=None, caption=None, at=(0, 0, 0)):
    three = view == 4
    expr(label, formula, 'point3d' if three else 'point')
    el = base('point3d' if three else 'point', label, color, view=view)
    E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val='0')
    E.SubElement(el, 'coords', **(dict(x=str(at[0]), y=str(at[1]), z=str(at[2]), w='1') if three
                                  else dict(x=str(at[0]), y=str(at[1]), z='1')))
    cond(el, cnd)
    if caption:
        el.find('show').set('label', 'true'); el.find('labelMode').set('val', '3')
        E.SubElement(el, 'caption', val=caption)


def pfix(label, p, color, size=5, cnd=None, caption=None):
    point(label, F(p), color, size=size, cnd=cnd, caption=caption, at=p)


def plist(label, pts, color, size=4, cnd=None):
    expr(label, '{' + ','.join(F(p) for p in pts) + '}')
    el = base('list', label, color); E.SubElement(el, 'pointSize', val=str(size)); E.SubElement(el, 'pointStyle', val='0')
    cond(el, cnd)


def curve(label, coords, color, thick=4, cnd=None, dash=False):
    cmd = E.SubElement(c, 'command', name='CurveCartesian')
    E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate((*coords, 'w', '0', '2*pi'))})
    E.SubElement(cmd, 'output', a0=label)
    el = base('curvecartesian3d', label, color)
    E.SubElement(el, 'lineStyle', thickness=str(thick), type='15' if dash else '0', typeHidden='1'); cond(el, cnd)


M0, M1 = 'mode<0.5', 'mode>0.5'
Rs = f'{R:.12f}'

# ------------------------------------------------------------------ controls, lists, readouts
text('Title', 'MERIDIAN (cos) AND PARALLEL (sin) ON THE TEAL x = 1/2 LINE', 25, 20, bold=True, size='1')
num('mode', 0, limits=(0, 1), step=1, x=30, y=58, width=110)
num('k', 1, limits=(1, len(S_slider)), step=1, x=230, y=58, width=330)
uk = [at(t)[0] for t in T_slider]; vk = [at(t)[1] for t in T_slider]
lst('Tk', T_slider, '.6f'); lst('Uk', uk); lst('Vk', vk)
num('uu', 0, 'Element(Uk,k)'); num('vv', 0, 'Element(Vk,k)'); num('RR', R, Rs)
text('ModeRead', 'If(mode<0.5,"mode 0: the model elliptic torus, teal line Re wp\' = 1/2","mode 1: zeta\'s own phase theta on the fold circle x = 1/2")',
     30, 100, True, (150, 40, 40))
text('ReadT', '"T = " + Element(Tk,k) + "     (point 1/2 + iT on the teal line)"', 30, 126, True, cnd=M0)
text('ReadU', '"meridian u = " + (uu/pi) + " pi      cos u = " + cos(uu)', 30, 150, True, (40, 80, 200), cnd=M0)
text('ReadV', '"parallel  v = " + (vv/pi) + " pi      sin v = " + sin(vv)', 30, 174, True, (200, 40, 40), cnd=M0)
text('ReadD', '"u - v = " + ((uu-vv)/pi) + " pi" + If(abs(uu-vv)<0.01,"   <- the parts MEET (u = v)","")', 30, 198, True, cnd=M0)
text('Turns', 'Whole line T = 0 .. 10^6: meridian turns -0.484, parallel -0.485 (less than half a turn).', 30, 226, cnd=M0)
text('Meets', 'u - v hits a multiple of pi only twice (gold, T = 0.903 and 50.715); no zero is a meeting.', 30, 248, cnd=M0)
text('Ph1', 'Each zero n sits on the fold circle at parallel angle v = theta(gamma_n) (mod 2 pi).', 30, 126, cnd=M1)
text('Ph2', 'Red rose: number of zeros in each phase sector (dashed = no preference). Purple: Gram theta = k pi; green: half-way pi/2 + k pi.', 30, 150, cnd=M1)
text('Ph3', f'649 zeros, t <= 1000: mean step {steps.mean():.5f} pi (one zero per pi on average),', 30, 174, cnd=M1)
text('Ph4', f'but single steps range {steps.min():.2f} pi .. {steps.max():.2f} pi: no exact pi, 2pi, 3pi rhythm.', 30, 198, cnd=M1)
text('Plot0', 'Plot: u/pi (blue), v/pi (red), (u-v)/pi (black) against log10(1+T), 0 .. 6; grey ticks = zeros.', 30, 705, cnd=M0)
text('Plot1', 'Plot: how many zero-to-zero steps of theta have each size; dotted marks at pi, 2pi, 3pi.', 30, 705, cnd=M1)
text('Credit', 'Author: Shaimaa Said Soltan.  CC BY 4.0.  AI assistance: Claude (Anthropic).', 30, 778, color=(110, 110, 120), size='-1')
text('Cite', 'Cite: Soltan (2026), Unfolding and torus geometry, github.com/shaimaasultan/Unfolding-and-torus-geometry',
     30, 798, color=(110, 110, 120), size='-1')

# ------------------------------------------------------------------ 2D panel
sx = np.log10(1 + Ts)
polyline('Uplot', list(zip(sx, U/np.pi)), (40, 80, 200), view=1, cnd=M0)
polyline('Vplot', list(zip(sx, V/np.pi)), (200, 40, 40), view=1, cnd=M0)
polyline('Dplot', list(zip(sx, (U - V)/np.pi)), (20, 20, 20), view=1, thick=2, cnd=M0)
polyline('ZeroTicks', sum([[(math.log10(1 + g), -.3), (math.log10(1 + g), -.25), (math.log10(1 + g), -.3)] for g in zeros], []),
         (150, 150, 150), view=1, thick=1, cnd=M0)
point('Now2D', '(log10(1+Element(Tk,k)), (uu-vv)/pi)', (20, 20, 20), view=1, size=5)
c[-1].append(E.Element('condition', showObject=M0))
for yv, lab in ((1, 'angle = pi'), (.5, 'angle = pi/2')):
    polyline(f'Guide{int(yv*10)}', [(0, yv), (6.2, yv)], (190, 190, 190), view=1, thick=1, cnd=M0, dash=True)
    ptext(f'GuideLab{int(yv*10)}', lab, (5.3, yv + .03), cnd=M0)
ptext('ZeroLab', 'zeta zeros', (3.05, -.33), (130, 130, 130), cnd=M0)
for kk, lab in ((1, 'pi'), (2, '2 pi'), (3, '3 pi')):
    ptext(f'HistLab{kk}', 'step = ' + lab, (2*kk - .25, .85), cnd=M1)
for cnt in (20, 40, 60, 80):
    ptext(f'CountLab{cnt}', str(cnt), (-.3, cnt/60 - .02), (120, 120, 120), cnd=M1)
polyline('BaseLine', [(0, 0), (6.2, 0)], (90, 90, 90), view=1, thick=2)
for kk in range(7):
    polyline(f'Tick{kk}', [(kk, -.02), (kk, .02)], (90, 90, 90), view=1, thick=2)
    ptext(f'TickT{kk}', 'T=0' if kk == 0 else f'T~10^{kk}', (kk - .2, -.08), cnd=M0)
    ptext(f'TickS{kk}', '0' if kk == 0 else f'{kk/2:g} pi', (kk - .15, -.08), cnd=M1)
hb = []
for h, a0 in zip(hist, edges[:-1]):
    x0, x1 = 2*a0, 2*(a0 + .1); y = h/60
    hb += [(x0, 0), (x0, y), (x1, y), (x1, 0)]
polyline('Hist', hb, (30, 150, 70), view=1, thick=3, cnd=M1)
for kk in (1, 2, 3):
    polyline(f'HistMark{kk}', [(2*kk, 0), (2*kk, .8)], (60, 60, 60), view=1, thick=1, cnd=M1, dash=True)

# ------------------------------------------------------------------ 3D: the torus
cmd = E.SubElement(c, 'command', name='Surface')
E.SubElement(cmd, 'input', **{f'a{i}': a for i, a in enumerate(
    (f'({Rs}+cos(u))*cos(v)', f'({Rs}+cos(u))*sin(v)', 'sin(u)', 'u', '0', '2*pi', 'v', '0', '2*pi'))})
E.SubElement(cmd, 'output', a0='Torus')
el = base('surfacecartesian3d', 'Torus', (155, 140, 185), alpha=.16); E.SubElement(el, 'lineStyle', thickness='1', type='0', typeHidden='1')
curve('OuterEq', (f'({Rs}+1)*cos(w)', f'({Rs}+1)*sin(w)', '0'), (215, 165, 0), thick=3, cnd=M0)
curve('InnerEq', (f'({Rs}-1)*cos(w)', f'({Rs}-1)*sin(w)', '0'), (150, 150, 160), thick=2, cnd=M0)

# mode 0: teal line, meridian/parallel through the moving point, diagonal u = v, markers
keep = (Ts <= 1e6)
polyline('TealHalf', [P(u, v) for u, v in zip(U[keep], V[keep])], (0, 125, 125), thick=6, cnd=M0)
curve('Diagonal', (f'({Rs}+cos(w))*cos(w)', f'({Rs}+cos(w))*sin(w)', 'sin(w)'), (215, 165, 0), thick=2, cnd=M0, dash=True)
point('Pk', f'(({Rs}+cos(uu))*cos(vv), ({Rs}+cos(uu))*sin(vv), sin(uu))', (10, 10, 10), size=7, caption='point')
c[-1].append(E.Element('condition', showObject=M0))
curve('MeridianNow', (f'({Rs}+cos(w))*cos(vv)', f'({Rs}+cos(w))*sin(vv)', 'sin(w)'), (40, 80, 200), thick=5, cnd=M0)
curve('ParallelNow', (f'({Rs}+cos(uu))*cos(w)', f'({Rs}+cos(uu))*sin(w)', 'sin(uu)'), (200, 40, 40), thick=5, cnd=M0)
pfix('Fold_x0', P(0, math.pi), (230, 120, 0), size=7, cnd=M0, caption="x=0 fold: wp'=0")
pfix('Fold_xhalf', P(*at(0.0)), (0, 125, 125), size=7, cnd=M0, caption="x=1/2 fold (T=0)")
for j, g in enumerate(zeros[:Z_MARK]):
    pfix(f'Z_{j+1}', P(*at(g)), (210, 30, 40), size=4 if j >= 6 else 5, cnd=M0, caption=f'g{j+1}' if j < 6 else None)
for j, t in enumerate(meet['uv0']):
    pfix(f'Meet_{j+1}', P(*at(t)), (230, 180, 0), size=8, cnd=M0, caption=f'u=v, T={t:.3f}')
pfix('Meet_cos_sin', P(*at(meet['cos_sin'][0])), (130, 60, 170), size=7, cnd=M0, caption='cos u = sin v, T=1140')
pfix('Pole', P(0, 0), (90, 90, 95), size=4, cnd=M0, caption='pole O')

# mode 1: zeta's own phase on the fold circle
plist('ZetaZeros', [P(0, t, 1.0) for t in th], (210, 30, 40), size=3, cnd=M1)
plist('GramTicks', [P(0, 0), P(0, math.pi)], (130, 60, 170), size=8, cnd=M1)
plist('HalfWay', [P(0, math.pi/2), P(0, 3*math.pi/2)], (30, 150, 70), size=8, cnd=M1)
curve('FoldCircle', (f'({Rs}+1)*cos(w)', f'({Rs}+1)*sin(w)', '0'), (215, 165, 0), thick=5, cnd=M1)
# rose diagram: zeros counted by parallel phase theta mod 2pi (36 bins), drawn radially outside the fold circle
ph = th % (2*math.pi); nb = 36; cnt, _ = np.histogram(ph, bins=nb, range=(0, 2*math.pi)); sc = .035
rose = []
for i, n_ in enumerate(cnt):
    a0, a1 = 2*math.pi*i/nb, 2*math.pi*(i + 1)/nb; r = R + 1 + sc*n_
    rose += [((R + 1)*math.cos(a0), (R + 1)*math.sin(a0), 0), (r*math.cos(a0), r*math.sin(a0), 0),
             (r*math.cos(a1), r*math.sin(a1), 0), ((R + 1)*math.cos(a1), (R + 1)*math.sin(a1), 0)]
polyline('Rose', rose, (210, 30, 40), thick=3, cnd=M1)
curve('RoseUniform', (f'({R + 1 + sc*len(th)/nb:.6f})*cos(w)', f'({R + 1 + sc*len(th)/nb:.6f})*sin(w)', '0'),
      (120, 120, 120), thick=2, cnd=M1, dash=True)
pfix('LabGram', P(0, 0, 1.0), (130, 60, 170), size=1, cnd=M1, caption='Gram: theta = 0 mod pi')
pfix('LabHalf', ((R + 1 + sc*cnt.max() + .2)*0, R + 1 + sc*cnt.max() + .2, 0), (30, 150, 70), size=1, cnd=M1, caption='half-way: theta = pi/2')
rose_info = dict(bins=nb, counts=cnt.tolist())

# ------------------------------------------------------------------ views
root.find('gui/perspectives/perspective/panes/pane').set('divider', '.46')
v2d = root.find('euclidianView')
v2d.find('coordSystem').attrib.update(xZero='60', yZero='560', scale='100', yscale='250')
for ax in v2d.findall('axis'):
    ax.set('label', '')
    ax.set('show', 'false')
v2d.find('evSettings').set('grid', 'false')
root.find('euclidianView3D/coordSystem').attrib.update(scale='95', xAngle='35', zAngle='-70')

with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml', 'geogebra_javascript.js', 'geogebra_thumbnail.png'):
            out.writestr(item, src.read(item.filename))
    out.writestr('geogebra.xml', E.tostring(root, encoding='utf-8', xml_declaration=True))
    out.writestr('geogebra_javascript.js', 'function ggbOnInit() {}')

# ------------------------------------------------------------------ independent checks
checks = 0
pre = json.loads((MODEL/'data/torus_zeta_zero_preimages.json').read_text(encoding='utf-8'))['records']
for r in pre:                                              # Z1..Z6 positions agree with the model's
    p = P(*at(float(r['zero_imag']))); assert math.dist(p, P(float(r['u']), float(r['v']))) < 1e-8; checks += 1
for u, v in zip(U, V):                                     # every teal point on the torus surface
    x, y, zz = P(u, v); assert abs((math.hypot(x, y) - R)**2 + zz*zz - 1) < 1e-12; checks += 1
assert abs(U[0] - math.pi) < 1e-9 and abs(at(0.0)[1] - 2*math.pi*st['a']) < 1e-9; checks += 1
for t in meet['uv0']:                                      # stored meetings really are u = v
    u, v = at(t); assert abs(u - v) < 1e-4; checks += 1
u, v = at(meet['cos_sin'][0]); assert abs(math.cos(u) - math.sin(v)) < 1e-4; checks += 1
turns = ((U[-1] - U[0])/(2*math.pi), (V[-1] - V[0])/(2*math.pi)); assert abs(turns[0]) < .5 and abs(turns[1]) < .5; checks += 1
assert abs(steps.mean() - 1) < 1e-4; checks += 1
for e in E.fromstring(zipfile.ZipFile(DEST).read('geogebra.xml')).iter('expression'):
    assert e.get('exp').count('(') == e.get('exp').count(')'); checks += 1
info = dict(C.attribution(), file=str(DEST.relative_to(ROOT)), checks=checks, samples_on_teal_line=len(Ts),
            slider_points=len(S_slider), turns_meridian_parallel=turns, meetings=meet,
            theta_step_mean_over_pi=float(steps.mean()), rose=rose_info)
DATA.write_text(json.dumps(info, indent=1) + '\n', encoding='utf-8')
print(DEST); print(json.dumps(dict(checks=checks, samples=len(Ts), turns=turns)))
