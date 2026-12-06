"""Create a separate periodic-radius GeoGebra construction."""
from pathlib import Path
import cmath
import copy
import math
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'geogebra' / 'geogebra-export_pi_ln_S3.ggb'
DEST = ROOT / 'geogebra' / 'geogebra_exact_return_B_positive.ggb'

with zipfile.ZipFile(SOURCE) as archive:
    root = ET.fromstring(archive.read('geogebra.xml'))

root.set('id', 'exact-return-periodic-radius')
root.find('kernel/angleUnit').set('val', 'radian')
root.find('kernel/decimals').set('val', '10')
view = root.find('euclidianView')
view.find('size').attrib.update(width='1000', height='825')
view.find('coordSystem').attrib.update(xZero='350', yZero='410', scale='4', yscale='4')
view.find('evSettings').set('grid', 'true')
old = root.find('construction')
root.remove(old)
c = ET.SubElement(root, 'construction', title='Exact return with a periodic radius',
                  author='Shaimaa Said Soltan', date='2026-12-05')

def base(kind, label, color, shown=True, label_shown=True):
    el = ET.SubElement(c, 'element', type=kind, label=label)
    ET.SubElement(el, 'show', object=str(shown).lower(), label=str(label_shown).lower())
    ET.SubElement(el, 'objColor', r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha='0')
    ET.SubElement(el, 'layer', val='0')
    ET.SubElement(el, 'labelMode', val='0')
    return el

def expression(label, exp, kind=None):
    attrs = dict(label=label, exp=exp)
    if kind:
        attrs['type'] = kind
    ET.SubElement(c, 'expression', attrs)

def numeric(label, value, limits=None, step=None, y=50, exp=None, script=None):
    expression(label, str(value) if exp is None else exp)
    el = base('numeric', label, (45, 55, 75), shown=limits is not None)
    ET.SubElement(el, 'value', val=str(value))
    if limits:
        ET.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]),
                      absoluteScreenLocation='true', width='230', x='35', y=str(y),
                      fixed='false', horizontal='true', showAlgebra='true')
        ET.SubElement(el, 'animation', step=str(step), speed='1', type='0', playing='false')
        ET.SubElement(el, 'lineStyle', thickness='6', type='0', typeHidden='1')
        el.find('labelMode').set('val', '1')
    else:
        ET.SubElement(el, 'auxiliary', val='true')
    if script:
        ET.SubElement(el, 'ggbscript', onUpdate=script)
    return el

def point(label, exp, xy, color, size=6, style=0):
    expression(label, exp, 'point')
    el = base('point', label, color)
    ET.SubElement(el, 'coordStyle', style='complex')
    ET.SubElement(el, 'pointSize', val=str(size))
    ET.SubElement(el, 'pointStyle', val=str(style))
    ET.SubElement(el, 'coords', x=str(xy[0]), y=str(xy[1]), z='1')
    return el

def curve(label, x, y, color):
    cmd = ET.SubElement(c, 'command', name='CurveCartesian')
    ET.SubElement(cmd, 'input', a0=x, a1=y, a2='t', a3='0', a4='2*pi')
    ET.SubElement(cmd, 'output', a0=label)
    el = base('curvecartesian', label, color, label_shown=False)
    ET.SubElement(el, 'lineStyle', thickness='3', type='0', typeHidden='1')

returns = []
for k in range(5):
    lo, hi = 1., 10.
    for _ in range(90):
        s = (lo + hi) / 2
        if s * math.log(s) < 2 * math.pi**2 * k / 9:
            lo = s
        else:
            hi = s
    returns.append((lo + hi) / 2)

numeric('S', 1, (1, 5.5), .005, 45)
numeric('B', 1, (0, 4), 1, 100)
numeric('k', 0, (0, 4), 1, 155,
        script='SetValue(S, Element({' + ','.join(map(repr, returns)) + '}, k + 1))')
numeric('h', 0, exp='S*ln(S)/pi').find('auxiliary').set('val', 'false')
numeric('q', 0, exp='9*h').find('auxiliary').set('val', 'false')
numeric('r', math.exp(math.pi), exp='ℯ^(pi+B*sin(q))')

e, R = math.e, math.exp(math.pi)
point('C_0', '9*ℯ+0*ί', (9*e, 0), (140, 140, 145), 3)
point('C_B', '9*ℯ+ί*B*ℯ', (9*e, e), (140, 140, 145), 3)
curve('c_0', '9*ℯ+ℯ^pi*cos(t)', '-ℯ^pi*sin(t)', (110, 135, 175))
curve('c_B', '9*ℯ+ℯ^(pi+B*sin(t))*cos(t)',
      'B*ℯ-ℯ^(pi+B*sin(t))*sin(t)', (157, 100, 182))
point('P_0', '9*ℯ+ℯ^pi+0*ί', (9*e+R, 0), (40, 90, 170), 9, 2)
point('P_B', '9*ℯ+ℯ^pi+ί*B*ℯ', (9*e+R, e), (210, 95, 40), 9, 2)
point('Z_0', '9*ℯ+ℯ^pi*ℯ^(-ί*q)', (9*e+R, 0), (40, 90, 170))
point('Z_B', '9*ℯ+ί*B*ℯ+ℯ^(pi+B*sin(q))*ℯ^(-ί*q)',
      (9*e+R, e), (210, 95, 40))
distance = numeric('D', 0, exp='abs(Z_B-P_B)')
distance.find('auxiliary').set('val', 'false')
ET.SubElement(distance, 'caption', val='Return distance')

# Independent endpoint and variable-radius checks against the intended map.
for b in (0, 1, 2, 3, 4):
    initial = 9*e + 1j*b*e + R
    for s in returns:
        phase = 9*s*math.log(s)/math.pi
        z = 9*e + 1j*b*e + cmath.exp(math.pi+b*math.sin(phase)-1j*phase)
        assert abs(z-initial) < 1e-10, (b, s, z)
assert abs(math.exp(math.pi+math.sin(math.pi/2))-R) > 1

xml = ET.tostring(root, encoding='utf-8', xml_declaration=True)
with zipfile.ZipFile(SOURCE) as source, zipfile.ZipFile(DEST, 'w', zipfile.ZIP_DEFLATED) as target:
    for info in source.infolist():
        if info.filename in ('geogebra.xml', 'geogebra_thumbnail.png'):
            continue
        target.writestr(info, source.read(info.filename))
    target.writestr('geogebra.xml', xml)
print(DEST)
print('Return S values:', returns)
print('Verified return for B=0..4, k=0..4; radius varies during a turn.')
