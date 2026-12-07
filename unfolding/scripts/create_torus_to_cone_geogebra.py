"""Native GeoGebra morph from the Section 17 torus to an exact finite cone surface.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; construction: CC BY 4.0.
The torus meridian collapses onto a cone generator at the endpoint.
"""
from pathlib import Path
import math
import random
import xml.etree.ElementTree as E
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
DEST = ROOT/'geogebra/geogebra_torus_to_cone_3D.ggb'
with zipfile.ZipFile(SOURCE) as z:
    root=E.fromstring(z.read('geogebra.xml'))
root.set('id','section17-torus-to-cone')
root.find('euclidianView3D/coordSystem').set('scale','2.6')
root.find('euclidianView3D/coordSystem').set('xAngle','35')
root.find('euclidianView3D/coordSystem').set('zAngle','-35')
root.find('euclidianView3D/evSettings').set('axes','false')
for axis in root.findall('euclidianView3D/axis'):axis.set('show','false')
root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Torus to cone - explicit morph with singular transition',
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
    rho=f'(r_0*exp(B*sin({u})))'
    d0=f'(R_start+{rho}*cos({u}))'
    z0=f'({rho}*sin({u}))'
    k=f'((1-cos({u}))/2)'
    d=f'((1-m)*{d0}+m*R_c*{k})'
    z=f'((1-m)*{z0}+m*H_c*(1-{k}))'
    return (f'{d}*cos({v})',f'{d}*sin({v})',z)


number('m',0,(0,1),.01)
number('stage',0,(0,3),1,script='SetValue(m,Element({0,0.4,0.8,1},stage+1))')
text('Guide','m=0: original torus; m=1: exact finite cone surface. stage jumps through four examples.')
text('Transition','This is a new morph law: at m=1 the closed meridian collapses onto a cone generator. The endpoint has an apex and a base rim.')
number('B',.55,(-1,1),.05)
number('a',1,(.5,1.5),.05)
number('g',2.6-math.exp(.55),(.2,2),.05)
number('r_0',math.exp(math.pi),formula='a*ℯ^pi')
number('height',2,(.5,4),.05)
number('width',1.5,(.5,3),.05)
number('H_c',2*math.exp(math.pi),formula='height*r_0')
number('R_c',1.5*math.exp(math.pi),formula='width*r_0')
number('R_start',2.6*math.exp(math.pi),formula='r_0*(exp(abs(B))+g)')
text('Cone_note','At m=1: radius R_c at z=0, apex at z=H_c. height and width are measured in units r_0.')
text('Surface_note','The endpoint is the lateral surface of a finite cone; its base disk is not filled.')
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
cmd=E.SubElement(c,'command',name='Surface')
E.SubElement(cmd,'input',a0='R_c*s*cos(v)',a1='R_c*s*sin(v)',a2='H_c*(1-s)',
             a3='s',a4='0',a5='1',a6='v',a7='0',a8='2*pi')
E.SubElement(cmd,'output',a0='Cone_end')
el=base('surfacecartesian3d','Cone_end',(90,160,170),alpha=.8)
E.SubElement(el,'condition',showObject='m >= 1')
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
curve('meridian',coords('t','v_0'),(210,108,43))
curve('parallel',coords('u_0','t'),(35,140,145))
point('P',coords('U','V'),(3.6*math.exp(math.pi),0,0))
number('cone_error',0,formula='(x(P)^2+y(P)^2)/R_c^2-(1-z(P)/H_c)^2')
text('Check_note','At m=1, cone_error=0 for every A and S. At other stages it is not expected to vanish.')


def value(m,b,a,g,u,v,height=2,width=1.5):
    r0=a*math.exp(math.pi);rr=r0*(math.exp(abs(b))+g)
    rho=r0*math.exp(b*math.sin(u));k=(1-math.cos(u))/2
    d=(1-m)*(rr+rho*math.cos(u))+m*width*r0*k
    z=(1-m)*rho*math.sin(u)+m*height*r0*(1-k)
    return (d*math.cos(v),d*math.sin(v),z)


checks=0;rng=random.Random(1819)
for _ in range(180):
    b=rng.uniform(-1,1);a=rng.uniform(.5,1.5);g=rng.uniform(.2,2)
    u=rng.uniform(-8,8);v=rng.uniform(-8,8);m=rng.random()
    height=rng.uniform(.5,4);width=rng.uniform(.5,3)
    p=value(m,b,a,g,u,v,height,width)
    for q in (value(m,b,a,g,u+2*math.pi,v,height,width),value(m,b,a,g,u,v+2*math.pi,height,width)):
        assert math.dist(p,q)<1e-9;checks+=1
    q=value(1,b,a,g,u,v,height,width);r0=a*math.exp(math.pi)
    H=height*r0;R=width*r0
    assert abs((q[0]**2+q[1]**2)/R**2-(1-q[2]/H)**2)<1e-12;checks+=1
    assert -1e-10<=q[2]<=H+1e-10;checks+=1
    assert math.dist(value(1,b,a,g,0,v,height,width),(0,0,H))<1e-10;checks+=1
    assert abs(math.hypot(*value(1,b,a,g,math.pi,v,height,width)[:2])-R)<1e-10;checks+=1
    # The starting surface is exactly the original Section 17 torus.
    rho=r0*math.exp(b*math.sin(u));rr=r0*(math.exp(abs(b))+g)
    initial=((rr+rho*math.cos(u))*math.cos(v),(rr+rho*math.cos(u))*math.sin(v),rho*math.sin(u))
    assert math.dist(value(0,b,a,g,u,v,height,width),initial)<1e-10;checks+=1
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):
            out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
print(DEST)
print(f'{checks} checks passed: angular seams, original torus, cone identity, height range, apex and base rim.')
