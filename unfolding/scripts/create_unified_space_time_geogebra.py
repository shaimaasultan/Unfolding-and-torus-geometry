"""Unified torus, sphere and cone time-slice construction in native GeoGebra.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; construction: CC BY 4.0.
Kinematic histories, with explicit sphere and cone endpoint renderings.
"""
from pathlib import Path
import math
import random
import xml.etree.ElementTree as E
import zipfile
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
DEST = ROOT/'geogebra/geogebra_torus_sphere_cone_time_3D.ggb'
with zipfile.ZipFile(SOURCE) as z:
    root=E.fromstring(z.read('geogebra.xml'))
root.set('id','unified-torus-sphere-cone-time')
root.find('euclidianView3D/coordSystem').set('scale','2.6')
root.find('euclidianView3D/coordSystem').set('xAngle','35')
root.find('euclidianView3D/coordSystem').set('zAngle','-35')
root.find('euclidianView3D/evSettings').set('axes','false')
for axis in root.findall('euclidianView3D/axis'):axis.set('show','false')
root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Torus, sphere and cone - time-dependent geometric family',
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
    rhom=f'(r_0*exp((1-m)*B*sin({u})))'
    k=f'((1-cos({u}))/2)'
    ds=f'((1-m)*R_start+{rhom}*cos({u}))'
    zs=f'({rhom}*sin({u}))'
    dc=f'((1-m)*(R_start+{rho}*cos({u}))+m*R_c*{k})'
    zc=f'((1-m)*{rho}*sin({u})+m*H_c*(1-{k}))'
    d=f'((1-eta)*{ds}+eta*{dc})'
    z=f'((1-eta)*{zs}+eta*{zc})'
    return (f'{d}*cos({v})',f'{d}*sin({v})',z)


number('drive',0,(0,1),1)
number('m_0',0,(0,1),.01)
number('eta_0',0,(0,1),.01)
number('t_c',0,(0,4*math.pi),.02)
number('omega',1,(.25,2),.05)
number('m',0,formula='If(drive < 0.5,m_0,(1-cos(omega*t_c))/2)')
number('eta',0,formula='If(drive < 0.5,eta_0,(1-sin(omega*t_c/2))/2)')
number('preset',0,(0,2),1,script='SetValue(drive,0)\nSetValue(m_0,Element({0,1,1},preset+1))\nSetValue(eta_0,Element({0,0,1},preset+1))')
text('Guide','preset 0=torus, 1=sphere, 2=cone. Manual controls: m_0 progress; eta_0 selects sphere (0) to cone (1).')
text('Clock_note','drive=1 makes m and eta depend on t_c. Animate t_c to see a prescribed time history; this is not a solved motion equation.')
text('Transition','Intermediate shapes may pinch, fold or intersect. A regular torus is not identified with a sphere or cone.')
number('B',.55,(-1,1),.05)
number('a',1,(.5,1.5),.05)
number('g',2.6-math.exp(.55),(.2,2),.05)
number('r_0',math.exp(math.pi),formula='a*ℯ^pi')
number('height',2,(.5,4),.05)
number('width',1.5,(.5,3),.05)
number('H_c',2*math.exp(math.pi),formula='height*r_0')
number('R_c',1.5*math.exp(math.pi),formula='width*r_0')
number('R_start',2.6*math.exp(math.pi),formula='r_0*(exp(abs(B))+g)')
text('Cone_note','At the cone preset (m=eta=1): radius R_c at z=0, apex at z=H_c. height and width are in units r_0.')
text('Surface_note','The cone preset has an open base; the sphere preset is a complete sphere surface.')
number('u_0',math.pi/4,(0,2*math.pi),.02)
number('v_0',math.pi/6,(0,2*math.pi),.02)
number('A',9,(-10,10),.1)
number('S',1,formula='1+t_c')
number('h',0,formula='S*ln(S)/pi')
number('U',0,formula='A*h')
number('V',0,formula='h')

cmd=E.SubElement(c,'command',name='Surface')
E.SubElement(cmd,'input',**dict(zip(('a0','a1','a2','a3','a4','a5','a6','a7','a8'),
                                  (*coords('u','v'),'u','0','2*pi','v','0','2*pi'))))
E.SubElement(cmd,'output',a0='T')
el=base('surfacecartesian3d','T',(139,105,177),alpha=.8)
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
E.SubElement(el,'condition',showObject='m < 1 || (eta > 0 && eta < 1)')

point('O',('0','0','0'),(0,0,0),shown=False)
cmd=E.SubElement(c,'command',name='Surface')
E.SubElement(cmd,'input',a0='R_c*s*cos(v)',a1='R_c*s*sin(v)',a2='H_c*(1-s)',
             a3='s',a4='0',a5='1',a6='v',a7='0',a8='2*pi')
E.SubElement(cmd,'output',a0='Cone_end')
el=base('surfacecartesian3d','Cone_end',(90,160,170),alpha=.8)
E.SubElement(el,'condition',showObject='m >= 1 && eta >= 1')
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
cmd=E.SubElement(c,'command',name='Sphere')
E.SubElement(cmd,'input',a0='O',a1='r_0');E.SubElement(cmd,'output',a0='Sphere_end')
el=base('quadric3d','Sphere_end',(90,160,170),alpha=.8)
E.SubElement(el,'condition',showObject='m >= 1 && eta <= 0')
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
curve('meridian',coords('t','v_0'),(210,108,43))
curve('parallel',coords('u_0','t'),(35,140,145))
point('P',coords('U','V'),(3.6*math.exp(math.pi),0,0))
number('sphere_error',0,formula='(x(P)^2+y(P)^2+z(P)^2)/r_0^2-1')
number('cone_error',0,formula='(x(P)^2+y(P)^2)/R_c^2-(1-z(P)/H_c)^2')
number('tension_floor',.25,(0,1),.05)
number('tension_ratio',1.25,formula='tension_floor+(1-m)^2')
text('Check_note','sphere_error=0 at the sphere preset; cone_error=0 at the cone preset. tension_ratio is a proposed readout, not a solved dynamics.')


def value(m,eta,b,a,g,u,v,height=2,width=1.5):
    r0=a*math.exp(math.pi);rr=r0*(math.exp(abs(b))+g)
    rho=r0*math.exp(b*math.sin(u));rhom=r0*math.exp((1-m)*b*math.sin(u));k=(1-math.cos(u))/2
    ds=(1-m)*rr+rhom*math.cos(u);zs=rhom*math.sin(u)
    dc=(1-m)*(rr+rho*math.cos(u))+m*width*r0*k
    zc=(1-m)*rho*math.sin(u)+m*height*r0*(1-k)
    d=(1-eta)*ds+eta*dc;z=(1-eta)*zs+eta*zc
    return (d*math.cos(v),d*math.sin(v),z)


checks=0;rng=random.Random(2006)
for _ in range(200):
    b=rng.uniform(-1,1);a=rng.uniform(.5,1.5);g=rng.uniform(.2,2)
    u=rng.uniform(-8,8);v=rng.uniform(-8,8);m=rng.random();eta=rng.random()
    height=rng.uniform(.5,4);width=rng.uniform(.5,3)
    p=value(m,eta,b,a,g,u,v,height,width)
    for q in (value(m,eta,b,a,g,u+2*math.pi,v,height,width),value(m,eta,b,a,g,u,v+2*math.pi,height,width)):
        assert math.dist(p,q)<1e-9;checks+=1
    r0=a*math.exp(math.pi);rr=r0*(math.exp(abs(b))+g);rho=r0*math.exp(b*math.sin(u))
    torus=((rr+rho*math.cos(u))*math.cos(v),(rr+rho*math.cos(u))*math.sin(v),rho*math.sin(u))
    assert math.dist(value(0,eta,b,a,g,u,v,height,width),torus)<1e-9;checks+=1
    sphere=value(1,0,b,a,g,u,v,height,width)
    assert abs(sum(x*x for x in sphere)-r0*r0)<1e-9;checks+=1
    cone=value(1,1,b,a,g,u,v,height,width);H=height*r0;R=width*r0
    assert abs((cone[0]**2+cone[1]**2)/R**2-(1-cone[2]/H)**2)<1e-12;checks+=1
    assert -1e-10<=cone[2]<=H+1e-10;checks+=1
    # Exact recovery of each separate morph, not just its endpoint.
    rhom=r0*math.exp((1-m)*b*math.sin(u));ds=(1-m)*rr+rhom*math.cos(u)
    assert math.dist(value(m,0,b,a,g,u,v,height,width),(ds*math.cos(v),ds*math.sin(v),rhom*math.sin(u)))<1e-9;checks+=1
    k=(1-math.cos(u))/2;dc=(1-m)*(rr+rho*math.cos(u))+m*R*k;zc=(1-m)*rho*math.sin(u)+m*H*(1-k)
    assert math.dist(value(m,1,b,a,g,u,v,height,width),(dc*math.cos(v),dc*math.sin(v),zc))<1e-9;checks+=1
# Check the induced time-history metric independently by finite differences.
for j in range(60):
    time=rng.uniform(.1,4);u=rng.uniform(.1,5.9);v=rng.uniform(-3,3);eps=1e-5
    def history(t,u,v):
        return np.array(value(.2+.1*math.sin(t),.4+.1*math.cos(.7*t),
                              .4+.1*math.sin(.2*t),1,.8,u,v))
    pos=history(time,u,v)
    tt=(history(time+eps,u,v)-history(time-eps,u,v))/(2*eps)
    tu=(history(time,u+eps,v)-history(time,u-eps,v))/(2*eps)
    tv=(history(time,u,v+eps)-history(time,u,v-eps))/(2*eps)
    radial=np.array([math.cos(v),math.sin(v),0])
    d=pos@radial;du=tu@radial;dt=tt@radial;zu=tu[2];zt=tt[2]
    E0=du*du+zu*zu;K=dt*du+zt*zu;V2=dt*dt+zt*zt;c0=2.
    J=np.column_stack((tt,tu,tv))
    metric=J.T@J;metric[0,0]-=c0*c0
    explicit=np.array([[-c0*c0+V2,K,0],[K,E0,0],[0,0,d*d]])
    assert np.allclose(metric,explicit,rtol=3e-7,atol=3e-7);checks+=1
    assert np.isclose(np.linalg.det(metric),E0*d*d*(-c0*c0+V2-K*K/E0),rtol=3e-6);checks+=1
    assert (np.linalg.eigvalsh(metric)[0]<0)==(V2-K*K/E0<c0*c0);checks+=1
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):
            out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
print(DEST)
print(f'{checks} checks passed: seams, all three presets, cone height range, exact recovery of both original morph families, and induced time-history metric.')
