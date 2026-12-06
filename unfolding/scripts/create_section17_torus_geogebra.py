"""Build the Section 17 surface as a native GeoGebra 3D construction."""
from pathlib import Path
import math
import random
import xml.etree.ElementTree as E
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'geogebra/geogebra-export_pi_ln_S3.ggb'
DEST = ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
with zipfile.ZipFile(SOURCE) as archive:
    root = E.fromstring(archive.read('geogebra.xml'))
root.set('subApp', '3d')
root.set('id', 'section17-periodic-radius-torus')
root.find('kernel/angleUnit').set('val', 'radian')
root.find('kernel/decimals').set('val', '8')
for view in root.findall('gui/perspectives/perspective/views/view'):
    if view.get('id') == '1':
        view.set('visible', 'false')
    elif view.get('id') == '512':
        view.set('visible', 'true'); view.set('location', '1');view.set('size', '1000')
    elif view.get('id') == '2':
        view.set('visible', 'true'); view.set('location', '3');view.set('size', '460')
old = root.find('euclidianView3D')
if old is not None:
    root.remove(old)
view3 = E.Element('euclidianView3D')
E.SubElement(view3, 'coordSystem', xZero='0', yZero='0', zZero='0',
             scale='3.5', xAngle='50', zAngle='-45')
E.SubElement(view3, 'evSettings', axes='true', grid='false', gridIsBold='false',
             pointCapturing='3', rightAngleStyle='1', checkboxSize='26', gridType='3')
E.SubElement(view3, 'bgColor', r='255', g='255', b='255')
E.SubElement(view3, 'axesColor', r='70', g='70', b='75')
E.SubElement(view3, 'gridColor', r='210', g='210', b='215')
for j, label in enumerate(('x', 'y', 'z')):
    E.SubElement(view3, 'axis', id=str(j), show='true', label=label,
                 unitLabel='', tickStyle='1', showNumbers='true')
E.SubElement(view3, 'plate', show='false')
E.SubElement(view3, 'clipping', use='false', show='false', size='1')
E.SubElement(view3, 'projection', type='0')
root.insert(list(root).index(root.find('algebraView')), view3)
root.remove(root.find('construction'))
c = E.SubElement(root, 'construction', title='Section 17 - Torus from a periodic-radius meridian',
                 author='Shaimaa Said Soltan', date='2026-12-05')


def base(kind, label, color=(55,65,80), shown=True, label_shown=False, alpha=0):
    el = E.SubElement(c, 'element', type=kind, label=label)
    E.SubElement(el, 'show', object=str(shown).lower(), label=str(label_shown).lower())
    E.SubElement(el, 'objColor', r=str(color[0]), g=str(color[1]), b=str(color[2]), alpha=str(alpha))
    E.SubElement(el, 'layer', val='0');E.SubElement(el, 'labelMode', val='0')
    return el


def expr(label, formula, kind=None):
    at = dict(label=label, exp=formula)
    if kind:
        at['type'] = kind
    E.SubElement(c, 'expression', at)


def number(label, value, limits=None, step=.01, formula=None, auxiliary=False, script=None):
    expr(label, str(value) if formula is None else formula)
    el = base('numeric', label, shown=limits is not None, label_shown=limits is not None)
    E.SubElement(el, 'value', val=str(value))
    E.SubElement(el, 'auxiliary', val=str(auxiliary).lower())
    if limits:
        E.SubElement(el, 'slider', min=str(limits[0]), max=str(limits[1]),
                     absoluteScreenLocation='true', width='210', x='30', y='40',
                     fixed='false', horizontal='true', showAlgebra='true')
        E.SubElement(el, 'animation', step=str(step), speed='1', type='0', playing='false')
        E.SubElement(el, 'lineStyle', thickness='6', type='0', typeHidden='1')
        el.find('labelMode').set('val','1')
    if script:
        E.SubElement(el,'ggbscript',onUpdate=script)
    return el


def curve(label, xyz, color, shown=True):
    cmd = E.SubElement(c, 'command', name='CurveCartesian')
    E.SubElement(cmd, 'input', **dict(zip(('a0','a1','a2','a3','a4','a5'),
                                         (*xyz, 't','0','2*pi'))))
    E.SubElement(cmd, 'output', a0=label)
    el = base('curvecartesian3d',label,color,shown=shown)
    E.SubElement(el, 'lineStyle', thickness='5',type='0',typeHidden='1')


def point(label, xyz, color, initial):
    expr(label, '('+', '.join(xyz)+')', 'point3d')
    el = base('point3d',label,color,label_shown=True)
    E.SubElement(el, 'pointSize',val='6');E.SubElement(el,'pointStyle',val='0')
    E.SubElement(el, 'coords',x=str(initial[0]),y=str(initial[1]),z=str(initial[2]),w='1')


def coordinates(u,v):
    rho = f'(r_0*exp(B*sin({u})))'
    radial = f'(R_M+{rho}*cos({u}))'
    return (f'{radial}*cos({v})', f'{radial}*sin({v})', f'{rho}*sin({u})')


def value(u,v,b=.55,a=1,g=2.6-math.exp(.55)):
    r0=a*math.exp(math.pi);major=r0*(math.exp(abs(b))+g)
    rho=r0*math.exp(b*math.sin(u))
    return ((major+rho*math.cos(u))*math.cos(v),
            (major+rho*math.cos(u))*math.sin(v),rho*math.sin(u))


number('B',.55,(-1,1),.05)
number('a',1,(.5,1.5),.05)
number('g',2.6-math.exp(.55),(.2,2),.05)
number('r_0',math.exp(math.pi),formula='a*ℯ^pi')
number('R_M',2.6*math.exp(math.pi),formula='r_0*(exp(abs(B))+g)')
expr('rho', 'rho(x)=r_0*exp(B*sin(x))', 'function')
fn=base('function','rho',shown=False)
E.SubElement(fn,'lineStyle',thickness='3',type='0',typeHidden='1')
number('u_0',math.pi/4,(0,2*math.pi),.02)
number('v_0',math.pi/6,(0,2*math.pi),.02)
number('S',1,(1,10),.01)
return_s=8.988796730153
number('k',0,(0,1),1,script=f'SetValue(S,Element({{1,{return_s}}},k+1))')
number('h',0,formula='S*ln(S)/pi')
number('U',0,formula='9*h')
number('V',0,formula='h')
number('margin',math.exp(math.pi)*(2.6-math.exp(.55)),
       formula='R_M-r_0*exp(abs(B))')

cmd=E.SubElement(c,'command',name='Surface')
xyz=coordinates('u','v')
E.SubElement(cmd,'input',**dict(zip(('a0','a1','a2','a3','a4','a5','a6','a7','a8'),
                                  (*xyz,'u','0','2*pi','v','0','2*pi'))))
E.SubElement(cmd,'output',a0='T')
el=base('surfacecartesian3d','T',(139,105,177),alpha=.72)
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')

curve('meridian',coordinates('t','v_0'),(210,108,43))
curve('parallel',coordinates('u_0','t'),(35,140,145))
curve('S_path',coordinates('9*t','t'),(45,95,190),shown=False)
point('M',coordinates('u_0','v_0'),(35,35,40),value(math.pi/4,math.pi/6))
point('P',coordinates('U','V'),(35,95,195),value(0,0))
point('P_start',coordinates('0','0'),(210,80,40),value(0,0))
number('D',0,formula='Distance(P,P_start)')

# Verify the two seams, positivity, and the sample closed orbit independently.
checks=0;rng=random.Random(17)
for _ in range(100):
    b=rng.uniform(-1,1);a=rng.uniform(.5,1.5);gap=rng.uniform(.2,2)
    u=rng.uniform(0,2*math.pi);v=rng.uniform(0,2*math.pi)
    def dist(p,q): return math.sqrt(sum((x-y)**2 for x,y in zip(p,q)))
    p=value(u,v,b,a,gap)
    assert dist(p,value(u+2*math.pi,v,b,a,gap))<1e-9
    assert dist(p,value(u,v+2*math.pi,b,a,gap))<1e-9
    r0=a*math.exp(math.pi);rho=r0*math.exp(b*math.sin(u))
    major=r0*(math.exp(abs(b))+gap)
    assert major+rho*math.cos(u)>0
    jac=(major+rho*math.cos(u))**2*rho**2*(1+b*b*math.cos(u)**2)
    assert jac>0
    checks+=4
phase=return_s*math.log(return_s)/math.pi
assert math.sqrt(sum((x-y)**2 for x,y in zip(value(9*phase,phase),value(0,0))))<1e-8
checks+=1

with zipfile.ZipFile(SOURCE) as source,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as target:
    for info in source.infolist():
        if info.filename in ('geogebra.xml','geogebra_thumbnail.png'):
            continue
        target.writestr(info,source.read(info.filename))
    target.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
print(DEST)
print(f'{checks} checks passed: angular seams, positive revolution radius, regularity and sample return.')
