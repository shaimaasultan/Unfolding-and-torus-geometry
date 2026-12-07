"""Color the actual Y-plane quadrants and their elliptic torus preimages.
Copyright 2026 Shaimaa Said Soltan. MIT code; CC BY 4.0 construction.
"""
from pathlib import Path
import json,math,zipfile,subprocess
import xml.etree.ElementTree as E
import numpy as np
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
GGB=ROOT if (ROOT/'geogebra_complex_line_to_torus.ggb').exists() else ROOT/'geogebra'
DATA=ROOT/'output/data' if (ROOT/'output').is_dir() else ROOT/'data'
DEST=GGB/'geogebra_quadrants_to_torus.ggb'
SOURCE=GGB/'geogebra_complex_line_to_torus.ggb'
colors=[(225,100,35),(45,115,205),(150,65,170),(25,155,110)]
with zipfile.ZipFile(SOURCE) as src:
 root=E.fromstring(src.read('geogebra.xml'))
 js=src.read('geogebra_javascript.js').decode('utf-8')
root.set('id','quadrant-preimage-verification')
c=root.find('construction');c.set('title','Four Y-plane quadrants and their torus preimages')
for tag in ('expression','element'):
 el=c.find(f"{tag}[@label='x_line']")
 if tag=='expression':el.set('exp','0')
 else:el.find('value').set('val','0')
for el in list(c):
 if el.get('label','').startswith('Trace'):c.remove(el)
 if el.tag=='command' and el.find('output') is not None and el.find('output').get('a0','').startswith('Trace'):c.remove(el)
# Build the stored initial zero-level arcs with the same live contour algorithm.
initial=json.loads(subprocess.run(['node','-e',js+'\nconsole.log(JSON.stringify(LT_build(0)));'],text=True,capture_output=True,check=True).stdout)
def expr(label,formula,kind=None):
 at=dict(label=label,exp=formula)
 if kind:at['type']=kind
 E.SubElement(c,'expression',at)
def base(kind,label,color,view=4,alpha=0):
 el=E.SubElement(c,'element',type=kind,label=label)
 E.SubElement(el,'show',object='true',label='false',ev='8' if view==1 else '5')
 E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha=str(alpha))
 E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0');E.SubElement(el,'auxiliary',val='true')
 return el
def text(label,content,x,y,color=(45,55,75)):
 expr(label,json.dumps(content),'text');el=base('text',label,color,view=1)
 E.SubElement(el,'isLaTeX',val='false');E.SubElement(el,'startPoint',x=str(x),y=str(y),z='1')
 E.SubElement(el,'font',serif='false',sizeM='1',size='-1',style='0')
def points(label,pts,color,size=2):
 literal='{'+','.join('('+','.join(f'{v:.12f}' for v in p)+')' for p in pts)+'}'
 expr(label,literal);el=base('list',label,color)
 E.SubElement(el,'pointSize',val=str(size));E.SubElement(el,'pointStyle',val='0');E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
 return el
for name in ('Title','Guide','MapGuide','Scope','Scope2'):
 for el in list(c):
  if el.get('label')==name:c.remove(el)
text('Title','FOUR QUADRANTS OF THE COMPLEX Y PLANE',-12,61)
text('Guide','Same color = same signs of Re Y and Im Y.',-12,55)
text('MapGuide','Torus colors use Y = wp prime(a+b*tau).',-12,49)
# Move slider down and keep legends clear of it.
c.find("element[@label='x_line']/slider").set('y','170')
legends=['I: Re Y > 0, Im Y > 0','II: Re Y < 0, Im Y > 0','III: Re Y < 0, Im Y < 0','IV: Re Y > 0, Im Y < 0']
for k in range(4):
 name=f'ShowQ{k+1}'
 expr(name,'true');el=base('boolean',name,colors[k],view=1)
 E.SubElement(el,'value',val='true');E.SubElement(el,'checkbox',fixed='true')
 E.SubElement(el,'labelOffset',x='35',y=str(225+28*k));el.find('show').set('label','true');el.find('labelMode').set('val','3');E.SubElement(el,'caption',val=legends[k])
 # Finite visible rectangles stand for the corresponding unbounded quadrant.
 sx=1 if k in (0,3) else -1;sy=1 if k in (0,1) else -1
 cmd=E.SubElement(c,'command',name='Polygon');E.SubElement(cmd,'input',a0=f'{{(0,0),({18*sx},0),({18*sx},{80*sy}),(0,{80*sy})}}');E.SubElement(cmd,'output',a0=f'PlaneQ{k+1}')
 el=base('polygon',f'PlaneQ{k+1}',colors[k],view=1,alpha=.13);E.SubElement(el,'lineStyle',thickness='0',type='0',typeHidden='1');E.SubElement(el,'condition',showObject=name)
text('Scope','Dots: numerical quadrant samples, not exact filled regions.',-12,-52)
text('Scope2','Teal line: Re Y = x_line. At 0 it separates left/right.',-12,-58)
text('Scope3','Large dots: 3 preimages of each target (+/-10 +/-10i).',-12,-64)

tau=2**(-.25);R=math.sqrt(1+math.sqrt(2));K=math.sqrt((R+1)/(R-1))
u,v=np.meshgrid((np.arange(112)+.5)*2*np.pi/112,(np.arange(168)+.5)*2*np.pi/168,indexing='ij')
a=v.ravel()/(2*np.pi);b=np.arctan2(np.sin(u.ravel()/2)/K,np.cos(u.ravel()/2))/np.pi
z=(a-np.floor(a+.5))+1j*tau*(b-np.floor(b+.5))
Y=-2*np.pi**3*np.cos(np.pi*z)/np.sin(np.pi*z)**3
Q=np.exp(-2*np.pi*tau)
for n in range(1,21):Y+=16*np.pi**3*n*n*Q**n/(1-Q**n)*np.sin(2*np.pi*n*z)
xyz=np.stack(((R+np.cos(u.ravel()))*np.cos(v.ravel()),(R+np.cos(u.ravel()))*np.sin(v.ravel()),np.sin(u.ravel())),axis=1)
quad=np.where(Y.real>0,np.where(Y.imag>0,0,3),np.where(Y.imag>0,1,2))
for k in range(4):
 el=points(f'TorusQ{k+1}',xyz[quad==k].tolist(),colors[k]);E.SubElement(el,'condition',showObject=f'ShowQ{k+1}')
c.find("element[@label='Torus']/objColor").set('alpha','.08')
for k,path in enumerate(initial):
 cmd=E.SubElement(c,'command',name='PolyLine');literal='{'+','.join('('+','.join(f'{v:.12f}' for v in p['xyz'])+')' for p in path)+'}'
 E.SubElement(cmd,'input',a0=literal);E.SubElement(cmd,'output',a0=f'Trace{k+1}')
 el=base('polyline3d',f'Trace{k+1}',(0,90,95));E.SubElement(el,'lineStyle',thickness='4',type='0',typeHidden='1')
# Independently verify sign classification using Jacobi uniformization.
mp.mp.dps=45;tt=mp.power(2,-mp.mpf(1)/4);q=mp.exp(-mp.pi*tt)
t2,t3,t4=[mp.jtheta(n,0,q)**4 for n in (2,3,4)]
e1=mp.pi**2*(t3+t4)/3;e2=mp.pi**2*(t2-t4)/3;e3=-mp.pi**2*(t2+t3)/3
g2=-4*(e1*e2+e1*e3+e2*e3);g3=4*e1*e2*e3;d=mp.sqrt(e1-e3);m=(e2-e3)/(e1-e3)
def yy(z):
 sn=mp.ellipfun('sn',d*z,m)
 return -2*d**3*mp.ellipfun('cn',d*z,m)*mp.ellipfun('dn',d*z,m)/sn**3
checks=0
for i in range(0,len(a),131):
 val=yy(mp.mpf(a[i])+1j*tt*mp.mpf(b[i]));assert (val.real>0)==(Y[i].real>0) and (val.imag>0)==(Y[i].imag>0)
 assert abs(complex(val)-Y[i])/(1+abs(complex(val)))<1e-10;checks+=1
targets=[]
for k in range(4):
 sx=1 if k in (0,3) else -1;sy=1 if k in (0,1) else -1;target=mp.mpc(10*sx,10*sy);pts=[]
 for X in mp.polyroots([4,0,-g2,-g3-target**2],maxsteps=300):
  zz=mp.ellipf(mp.asin(mp.sqrt((e1-e3)/(X-e3))),m)/d
  if abs(yy(zz)-target)>abs(yy(-zz)-target):zz=-zz
  aa=zz.real%1;bb=(zz.imag/tt)%1
  assert abs(yy(aa+1j*tt*bb)-target)<mp.mpf('1e-35');checks+=1
  uu=2*mp.atan2(mp.mpf(K)*mp.sin(mp.pi*bb),mp.cos(mp.pi*bb));vv=2*mp.pi*aa
  pts.append([float((R+mp.cos(uu))*mp.cos(vv)),float((R+mp.cos(uu))*mp.sin(vv)),float(mp.sin(uu))])
 points(f'TargetPreimages{k+1}',pts,colors[k],size=5)
 expr(f'PlaneTarget{k+1}',f'({10*sx},{10*sy})','point');el=base('point',f'PlaneTarget{k+1}',colors[k],view=1);E.SubElement(el,'coords',x=str(10*sx),y=str(10*sy),z='1');E.SubElement(el,'pointSize',val='5');E.SubElement(el,'pointStyle',val='0')
 targets.append(dict(Y=[10*sx,10*sy],preimages=pts))
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
 for item in src.infolist():
  if item.filename not in ('geogebra.xml','geogebra_javascript.js','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
 out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True));out.writestr('geogebra_javascript.js',js)
report=dict(quadrant_counts=[int(sum(quad==k)) for k in range(4)],independent_checks=checks,targets=targets,note='Colors classify signs of the mapped Y, not the period-coordinate zeta. No one-loop-per-quadrant conclusion follows.')
(DATA/'quadrant_torus_verification.json').write_text(json.dumps(report,indent=2))
print(DEST);print('samples',len(a),'checks',checks,'quadrant counts',report['quadrant_counts'])
