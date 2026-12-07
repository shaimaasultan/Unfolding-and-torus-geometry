"""Original periodic-radius complex formula with an explicit torus lift.
Copyright 2026 Shaimaa Said Soltan. MIT software; CC BY 4.0 model.
"""
from pathlib import Path
import math,json,zipfile,cmath,random
import xml.etree.ElementTree as E
ROOT=Path(__file__).resolve().parents[1]
GGB=ROOT if (ROOT/'geogebra_complex_line_to_torus.ggb').exists() else ROOT/'geogebra'
SOURCE=GGB/'geogebra_complex_line_to_torus.ggb'
DEST=GGB/'geogebra_original_formula_torus.ggb'
with zipfile.ZipFile(SOURCE) as src:root=E.fromstring(src.read('geogebra.xml'))
root.set('id','original-complex-formula-normal-torus');root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Original Z(A,B,S) and its torus phase trajectory',author='Shaimaa Said Soltan',date='2026-12-07')
def expr(label,formula,kind=None):
 at=dict(label=label,exp=formula)
 if kind:at['type']=kind
 E.SubElement(c,'expression',at)
def base(kind,label,color=(45,65,90),view=1,show=True,alpha=0):
 el=E.SubElement(c,'element',type=kind,label=label)
 E.SubElement(el,'show',object=str(show).lower(),label='false',ev='8' if view==1 else '5')
 E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha=str(alpha))
 E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0');E.SubElement(el,'auxiliary',val='true')
 return el
def num(label,value,formula=None,limits=None,step=.01,x=30,y=30):
 expr(label,str(value) if formula is None else formula);el=base('numeric',label,show=limits is not None)
 E.SubElement(el,'value',val=str(value))
 if limits:
  E.SubElement(el,'slider',min=str(limits[0]),max=str(limits[1]),absoluteScreenLocation='true',width='240',x=str(x),y=str(y),fixed='true',horizontal='true',showAlgebra='true')
  E.SubElement(el,'animation',step=str(step),speed='.12',type='0',playing='false');el.find('show').set('label','true');el.find('labelMode').set('val','1')
def text(label,content,x,y,dynamic=False):
 expr(label,content if dynamic else json.dumps(content),'text');el=base('text',label)
 E.SubElement(el,'isLaTeX',val='false');E.SubElement(el,'absoluteScreenLocation',x=str(x),y=str(y))
 E.SubElement(el,'font',serif='false',sizeM='1',size='-1',style='0')
def curve(label,coords,start,end,color,view=4,thickness=4):
 cmd=E.SubElement(c,'command',name='CurveCartesian');args=(*coords,'t',str(start),str(end))
 E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)});E.SubElement(cmd,'output',a0=label)
 el=base('curvecartesian3d' if len(coords)==3 else 'curvecartesian',label,color,view=view)
 E.SubElement(el,'lineStyle',thickness=str(thickness),type='0',typeHidden='1');return el
def point(label,coords,color,view=4,size=6):
 expr(label,'('+','.join(coords)+')','point3d' if len(coords)==3 else 'point');el=base('point3d' if len(coords)==3 else 'point',label,color,view=view)
 E.SubElement(el,'pointSize',val=str(size));E.SubElement(el,'pointStyle',val='0')
 E.SubElement(el,'coords',x='0',y='0',z='0' if len(coords)==3 else '1',**({'w':'1'} if len(coords)==3 else {}));return el
text('Title','ORIGINAL COMPLEX FORMULA -> TORUS TRAJECTORY',25,25)
text('Formula','Z = e(A+iB) + exp(pi+B sin(Ah)) exp(-iAh)',25,55)
text('PhaseLaw','h(S)=S ln(S)/pi; q=Ah(S). Start S=1.',25,80)
num('S',1,limits=(1,20),x=30,y=130)
num('A',1,limits=(-5,5),step=.1,x=30,y=185)
num('B',1,limits=(-2,2),step=.1,x=30,y=240)
expr('normal_torus','true');el=base('boolean','normal_torus')
E.SubElement(el,'value',val='true');E.SubElement(el,'checkbox',fixed='true');E.SubElement(el,'labelOffset',x='30',y='280')
el.find('show').set('label','true');el.find('labelMode').set('val','3');E.SubElement(el,'caption',val='Normal circular torus (off: original radius deformation)')
num('h',0,'S*ln(S)/pi');num('q',0,'A*h')
num('rho',math.exp(math.pi),'exp(pi+B*sin(q))')
num('z_real',math.e+math.exp(math.pi),'e*A+rho*cos(q)')
num('z_imag',math.e,'e*B-rho*sin(q)')
num('tube_radius',1,'If(normal_torus,1,exp(B*sin(q)))')
num('R',3,'If(normal_torus,3,exp(abs(B))+1)')
point('Z',('z_real','z_imag'),(35,100,220),view=1)
point('FrameCentre',('e*A','e*B'),(95,95,105),view=1,size=4)
point('TorusPoint',('(R+tube_radius*cos(q))*cos(h)','(R+tube_radius*cos(q))*sin(h)','-tube_radius*sin(q)'),(35,100,220))
point('TorusStart',('R+1','0','0'),(225,125,30),size=4)
# The planar path is exact for the supplied formula, not an elliptic mapping.
curve('PlanarCycle',('e*A+exp(pi+B*sin(t))*cos(t)','e*B-exp(pi+B*sin(t))*sin(t)'),0,'2*pi',(155,175,205),view=1,thickness=2)
curve('PlanarTrace',('e*A+exp(pi+B*sin(t))*cos(t)','e*B-exp(pi+B*sin(t))*sin(t)'),'Min(0,q)','Max(0,q)',(35,100,220),view=1,thickness=5)
r='If(normal_torus,1,exp(B*sin(A*t)))'
coords=(f'(R+{r}*cos(A*t))*cos(t)',f'(R+{r}*cos(A*t))*sin(t)',f'-{r}*sin(A*t)')
curve('FullTorusPath',coords,0,'2*pi',(150,175,215),thickness=2)
curve('TorusTrace',coords,0,'h',(35,100,220),thickness=6)
# Surface has the same meridian radius as the lifted point in either mode.
rr='If(normal_torus,1,exp(B*sin(u)))'
cmd=E.SubElement(c,'command',name='Surface')
args=(f'(R+{rr}*cos(u))*cos(v)',f'(R+{rr}*cos(u))*sin(v)',f'-{rr}*sin(u)','u','0','2*pi','v','0','2*pi')
E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)});E.SubElement(cmd,'output',a0='Torus')
el=base('surfacecartesian3d','Torus',(155,140,185),view=4,alpha=.25);E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
for j in range(8):
 vv=f'({j}*pi/4)';rp='If(normal_torus,1,exp(B*sin(t)))'
 curve(f'Meridian{j}',(f'(R+{rp}*cos(t))*cos({vv})',f'(R+{rp}*cos(t))*sin({vv})',f'-{rp}*sin(t)'),0,'2*pi',(155,150,165),thickness=1)
for j in range(6):
 uu=f'({j}*pi/3)';rp=f'If(normal_torus,1,exp(B*sin({uu})))'
 curve(f'Parallel{j}',(f'(R+{rp}*cos({uu}))*cos(t)',f'(R+{rp}*cos({uu}))*sin(t)',f'-{rp}*sin({uu})'),0,'2*pi',(155,150,165),thickness=1)
text('ReadPhase','"h = " + h + "; q = Ah = " + q',25,380,True)
text('ReadRadius','"Original radius rho = " + rho',25,410,True)
text('ReadZ','"Z = " + z_real + " + i (" + z_imag + ")"',25,440,True)
text('ModeRead','If(normal_torus,"Torus: normalized phase display; tube radius = 1","Torus: original radius divided by exp(pi)")',25,480,True)
text('LiftChoice','Lift choice: meridian q, revolution h; vertical sign matches -iq.',25,510)
text('ShiftGuide','The planar centre e(A+iB) is shown on the left.',25,540)
text('NoOtherMap','This file uses your Z formula directly; no wp mapping or zeros.',25,570)
for label,caption,script,x in [('Play','Play S','StartAnimation(S,true)',30),('Pause','Pause','StartAnimation(S,false)',135),('Restart','Restart','StartAnimation(S,false)\nSetValue(S,1)',235)]:
 expr(label,json.dumps(caption),'button');el=base('button',label);E.SubElement(el,'caption',val=caption);E.SubElement(el,'absoluteScreenLocation',x=str(x),y='330');E.SubElement(el,'ggbscript',onClick=script)
view=root.find('euclidianView');view.find('coordSystem').attrib.update(xZero='320',yZero='470',scale='4.5',yscale='4.5')
for ax in view.findall('axis'):ax.set('label','Re Z' if ax.get('id')=='0' else 'Im Z')
root.find('euclidianView3D/coordSystem').attrib.update(scale='65',xAngle='30',zAngle='-45')
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
 for item in src.infolist():
  if item.filename not in ('geogebra.xml','geogebra_javascript.js','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
 out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True));out.writestr('geogebra_javascript.js','function ggbOnInit() {}')
# Verify point-on-surface identities and return conditions independently.
rng=random.Random(17);checks=0
for _ in range(80):
 A=rng.uniform(-5,5);B=rng.uniform(-2,2);S=rng.uniform(1,20);h=S*math.log(S)/math.pi;q=A*h
 rho=math.exp(math.pi+B*math.sin(q));z=math.e*complex(A,B)+rho*cmath.exp(-1j*q)
 assert abs(z.real-(math.e*A+rho*math.cos(q)))<1e-11
 assert abs(z.imag-(math.e*B-rho*math.sin(q)))<1e-11;checks+=2
 for normal in (True,False):
  r=1 if normal else math.exp(B*math.sin(q));R=3 if normal else math.exp(abs(B))+1
  X=(R+r*math.cos(q))*math.cos(h);Y=(R+r*math.cos(q))*math.sin(h);Z=-r*math.sin(q)
  assert abs((math.hypot(X,Y)-R)**2+Z*Z-r*r)<1e-10;checks+=1
for A in (1,2,9,-3):
 for B in (-1,0,1):
  h=.37;q=A*h
  f=lambda q:math.e*complex(A,B)+cmath.exp(math.pi+B*math.sin(q))*cmath.exp(-1j*q)
  assert abs(f(q)-f(q+2*math.pi))<1e-11;checks+=1
  for normal in (True,False):
   def point_at(h):
    q=A*h;r=1 if normal else math.exp(B*math.sin(q));R=3 if normal else math.exp(abs(B))+1
    return ((R+r*math.cos(q))*math.cos(h),(R+r*math.cos(q))*math.sin(h),-r*math.sin(q))
   assert math.dist(point_at(h),point_at(h+2*math.pi))<1e-10;checks+=1
data=ROOT/'output/data' if (ROOT/'output').is_dir() else ROOT/'data';data.mkdir(parents=True,exist_ok=True)
(data/'original_formula_torus_verification.json').write_text(json.dumps(dict(checks=checks,formula='e(A+iB)+exp(pi+B sin(Ah))*exp(-iAh)',h='S ln(S)/pi',normal_mode='unit circular tube; only phase retained in torus position',deformed_mode='rho/exp(pi)',lift='u=Ah, v=h, vertical coordinate -r sin(u)',default=dict(A=1,B=1,S=1)),indent=2))
print(DEST);print('Independent checks:',checks)
