"""Native GeoGebra morph from the Section 17 torus to an exact sphere.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; construction: CC BY 4.0.
The intermediate family is allowed to pinch and self-intersect.
"""
from pathlib import Path
import math
import random
import xml.etree.ElementTree as E
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
DEST = ROOT/'geogebra/geogebra_torus_to_sphere_3D.ggb'
with zipfile.ZipFile(SOURCE) as z:
    root=E.fromstring(z.read('geogebra.xml'))
root.set('id','section17-torus-to-sphere')
root.find('euclidianView3D/coordSystem').set('scale','2.6')
root.find('euclidianView3D/coordSystem').set('xAngle','35')
root.find('euclidianView3D/coordSystem').set('zAngle','-35')
root.find('euclidianView3D/evSettings').set('axes','false')
for axis in root.findall('euclidianView3D/axis'):axis.set('show','false')
root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Torus to sphere - explicit morph with singular transition',
               author='Shaimaa Said Soltan',date='2026-12-06')


def expr(label,formula,kind=None):
    at=dict(label=label,exp=formula)
    if kind:at['type']=kind
    E.SubElement(c,'expression',at)


def base(kind,label,color=(55,65,80),shown=True,alpha=0):
    el=E.SubElement(c,'element',type=kind,label=label)
    E.SubElement(el,'show',object=str(shown).lower(),label='false')
    E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha=str(alpha))
    E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0')
    return el


def number(label,value,limits=None,step=.01,formula=None,script=None):
    expr(label,str(value) if formula is None else formula)
    el=base('numeric',label,shown=limits is not None)
    E.SubElement(el,'value',val=str(value));E.SubElement(el,'auxiliary',val='false')
    if limits:
        E.SubElement(el,'slider',min=str(limits[0]),max=str(limits[1]),
                     absoluteScreenLocation='true',width='240',x='30',y='40',
                     fixed='false',horizontal='true',showAlgebra='true')
        E.SubElement(el,'animation',step=str(step),speed='.5',type='0',playing='false')
        E.SubElement(el,'lineStyle',thickness='6',type='0',typeHidden='1')
    if script:E.SubElement(el,'ggbscript',onUpdate=script)


def text(label,message):
    expr(label,'"'+message+'"','text')
    el=base('text',label,shown=False)
    E.SubElement(el,'isLaTeX',val='false')
    E.SubElement(el,'font',serif='false',sizeM='1',size='0',style='0')


def curve(label,xyz,color,start='0',end='2*pi'):
    cmd=E.SubElement(c,'command',name='CurveCartesian')
    E.SubElement(cmd,'input',**dict(zip(('a0','a1','a2','a3','a4','a5'),(*xyz,'t',start,end))))
    E.SubElement(cmd,'output',a0=label)
    el=base('curvecartesian3d',label,color)
    E.SubElement(el,'lineStyle',thickness='5',type='0',typeHidden='1')


def point(label,xyz,initial,color=(40,100,195),shown=True):
    expr(label,'('+', '.join(xyz)+')','point3d')
    el=base('point3d',label,color,shown=shown)
    E.SubElement(el,'pointSize',val='6');E.SubElement(el,'pointStyle',val='0')
    E.SubElement(el,'coords',x=str(initial[0]),y=str(initial[1]),z=str(initial[2]),w='1')


def coords(u,v):
    rho=f'(r_0*exp(b_eff*sin({u})))';d=f'(R_M+{rho}*cos({u}))'
    return (f'{d}*cos({v})',f'{d}*sin({v})',f'{rho}*sin({u})')


number('m',0,(0,1),.01)
number('stage',0,(0,3),1,script='SetValue(m,Element({0,0.4,0.8,1},stage+1))')
text('Guide','m=0: original torus; m=1: exact sphere. stage jumps through four examples.')
text('Transition','A handle cannot disappear through regular embedded tori: intermediate stages may pinch or self-intersect.')
number('B',.55,(-1,1),.05)
number('a',1,(.5,1.5),.05)
number('g',2.6-math.exp(.55),(.2,2),.05)
number('r_0',math.exp(math.pi),formula='a*ℯ^pi')
number('b_eff',.55,formula='(1-m)*B')
number('R_M',2.6*math.exp(math.pi),formula='(1-m)*r_0*(exp(abs(B))+g)')
number('safe_gap',math.exp(math.pi)*(2.6-math.exp(.55)),formula='R_M-r_0*exp(abs(b_eff))')
text('Gap_note','safe_gap>0 guarantees a regular torus. A nonpositive value alone does not classify the transition.')
text('Sphere_note','At m=1, b_eff=0 and R_M=0: x^2+y^2+z^2=r_0^2. The native sphere is shown at that endpoint.')
number('u_0',math.pi/4,(0,2*math.pi),.02)
number('v_0',math.pi/6,(0,2*math.pi),.02)
number('A',9,(-10,10),.1)
number('S',1,(1,10),.01)
number('h',0,formula='S*ln(S)/pi')
number('U',0,formula='A*h')
number('V',0,formula='h')

cmd=E.SubElement(c,'command',name='Surface')
E.SubElement(cmd,'input',**dict(zip(('a0','a1','a2','a3','a4','a5','a6','a7','a8'),
                                  (*coords('u','v'),'u','0','2*pi','v','0','2*pi'))))
E.SubElement(cmd,'output',a0='T')
el=base('surfacecartesian3d','T',(139,105,177),alpha=.8)
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
E.SubElement(el,'condition',showObject='m < 1')

point('O',('0','0','0'),(0,0,0),shown=False)
cmd=E.SubElement(c,'command',name='Sphere')
E.SubElement(cmd,'input',a0='O',a1='r_0');E.SubElement(cmd,'output',a0='Sphere_end')
el=base('quadric3d','Sphere_end',(90,160,170),alpha=.8)
E.SubElement(el,'condition',showObject='m >= 1')
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
curve('meridian',coords('t','v_0'),(210,108,43))
curve('parallel',coords('u_0','t'),(35,140,145))
point('P',coords('U','V'),(3.6*math.exp(math.pi),0,0))
number('P_norm',3.6*math.exp(math.pi),formula='Distance(P,O)')
number('sphere_error',((3.6*math.exp(math.pi))**2-math.exp(2*math.pi)),
       formula='x(P)^2+y(P)^2+z(P)^2-r_0^2')
text('Check_note','At m=1, sphere_error=0 for every A and S. At other stages it is not expected to vanish.')


def value(m,b,a,g,u,v):
    r0=a*math.exp(math.pi);be=(1-m)*b;rr=(1-m)*r0*(math.exp(abs(b))+g)
    rho=r0*math.exp(be*math.sin(u));d=rr+rho*math.cos(u)
    return (d*math.cos(v),d*math.sin(v),rho*math.sin(u))


checks=0;rng=random.Random(1817)
for _ in range(150):
    b=rng.uniform(-1,1);a=rng.uniform(.5,1.5);g=rng.uniform(.2,2)
    u=rng.uniform(-8,8);v=rng.uniform(-8,8);m=rng.random()
    p=value(m,b,a,g,u,v)
    for q in (value(m,b,a,g,u+2*math.pi,v),value(m,b,a,g,u,v+2*math.pi)):
        assert math.dist(p,q)<1e-9;checks+=1
    q=value(1,b,a,g,u,v);r0=a*math.exp(math.pi)
    assert abs(sum(x*x for x in q)-r0*r0)<1e-9;checks+=1
    rr=r0*(math.exp(abs(b))+g)
    assert rr>r0*math.exp(abs(b));checks+=1
# B=0 reduces to standard ring/horn/spindle stages and sphere image at R=0.
gap=2.6-math.exp(.55)
horn=1-1/(1+gap)
assert abs(value(horn,0,1,gap,math.pi,0)[0])<1e-12;checks+=1
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):
            out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
print(DEST)
print(f'{checks} checks passed: angular seams, initial radius gap, sphere identity and standard horn transition.')
