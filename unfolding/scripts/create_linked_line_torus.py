"""Two native GeoGebra views with a live complex-line inverse contour.
Copyright (c) 2026 Shaimaa Said Soltan. MIT code; CC BY 4.0 construction.
"""
from pathlib import Path
import json,subprocess,zipfile,math
import xml.etree.ElementTree as E
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
GGB=ROOT if (ROOT/'geogebra_hodge_periods_E2.ggb').exists() else ROOT/'geogebra'
DATA=ROOT/'output/data' if (ROOT/'output').is_dir() else ROOT/'data'
SOURCE=GGB/'geogebra_hodge_periods_E2.ggb'
DEST=GGB/'geogebra_complex_line_to_torus.ggb'
js=(ROOT/'scripts/linked_line_torus.js').read_text(encoding='utf-8')
test=js+"\nconsole.log(JSON.stringify([.5,1,-1,0,5].map(function(x){return {x:x,paths:LT_build(x)};})));"
results=json.loads(subprocess.run(['node','-e',test],capture_output=True,text=True,check=True).stdout)
mp.mp.dps=40
t=mp.power(2,-mp.mpf(1)/4);q=mp.exp(-mp.pi*t)
t2,t3,t4=[mp.jtheta(n,0,q)**4 for n in (2,3,4)]
e1=mp.pi**2*(t3+t4)/3;e2=mp.pi**2*(t2-t4)/3;e3=-mp.pi**2*(t2+t3)/3
d=mp.sqrt(e1-e3);m=(e2-e3)/(e1-e3)
checks=0;maxerr=0
for result in results:
 assert 0<len(result['paths'])<=24
 for path in result['paths']:
  for p in path[::max(1,len(path)//12)]:
   z=mp.mpf(p['a'])+1j*t*mp.mpf(p['b'])
   sn=mp.ellipfun('sn',d*z,m)
   Y=-2*d**3*mp.ellipfun('cn',d*z,m)*mp.ellipfun('dn',d*z,m)/sn**3
   err=abs(float(Y.real)-result['x']);maxerr=max(maxerr,err)
   assert err<.0001,(result['x'],err)
   assert abs(float(Y.imag)-p['Y'][1])/(1+abs(float(Y.imag)))<1e-9
   checks+=1
with zipfile.ZipFile(SOURCE) as src:root=E.fromstring(src.read('geogebra.xml'))
root.set('id','linked-complex-line-torus')
pers=root.find('gui/perspectives/perspective');panes=pers.find('panes');panes.clear()
E.SubElement(panes,'pane',location='',divider='.50',orientation='1')
for view in pers.findall('views/view'):
 vid=view.get('id');view.set('visible','true' if vid in ('1','512') else 'false')
 if vid=='1':view.set('location','3');view.set('size','740')
 if vid=='512':view.set('location','1');view.set('size','740')
view=root.find('euclidianView');view.find('coordSystem').attrib.update(xZero='330',yZero='430',scale='24',yscale='6')
view.find('evSettings').attrib.update(axes='true',grid='true')
for ax in view.findall('axis'):
 ax.set('show','true');ax.set('label','Re Y' if ax.get('id')=='0' else 'Im Y')
root.find('euclidianView3D/coordSystem').attrib.update(scale='105',xAngle='35',zAngle='-125')
root.remove(root.find('construction'));c=E.SubElement(root,'construction',title='Complex vertical line and its elliptic torus preimage',author='Shaimaa Said Soltan',date='2026-12-07')
def expr(label,formula,kind=None):
 a=dict(label=label,exp=formula)
 if kind:a['type']=kind
 E.SubElement(c,'expression',a)
def base(kind,label,color=(0,125,135),show=True,view=1,aux=True):
 el=E.SubElement(c,'element',type=kind,label=label)
 E.SubElement(el,'show',object=str(show).lower(),label='false',ev='8' if view==1 else '5')
 E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha='.20' if kind=='surfacecartesian3d' else '0')
 E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0');E.SubElement(el,'auxiliary',val=str(aux).lower())
 return el
expr('x_line','.5');el=base('numeric','x_line',aux=False)
E.SubElement(el,'value',val='.5');E.SubElement(el,'slider',min='-5',max='5',absoluteScreenLocation='true',width='300',x='35',y='150',fixed='false',horizontal='true',showAlgebra='true')
E.SubElement(el,'animation',step='.05',speed='.1',type='0',playing='false');el.find('show').set('label','true');el.find('labelMode').set('val','1')
expr('SelectedLine','x=x_line');el=base('line','SelectedLine');E.SubElement(el,'coords',x='1',y='0',z='-.5');E.SubElement(el,'lineStyle',thickness='5',type='0',typeHidden='1')
def text(label,string,x,y):
 expr(label,json.dumps(string),'text');el=base('text',label,(45,55,75));E.SubElement(el,'isLaTeX',val='false');E.SubElement(el,'startPoint',x=str(x),y=str(y),z='1');E.SubElement(el,'font',serif='false',sizeM='1',size='-1',style='0')
text('Title','COMPLEX Y PLANE  |  Re Y = x_line',-12,61)
text('Guide','Move x_line: 0.5 is the critical-line target; try 1.',-12,54)
text('MapGuide',"RIGHT: all sampled preimages under Y = wp prime(zeta)",-12,48)
text('Scope','Numerical contours; tiny pole neighborhood omitted.',-12,-59)
text('Scope2','This mapping does not predict Riemann-zeta zeros.',-12,-65)
cmd=E.SubElement(c,'command',name='Surface')
R=math.sqrt(1+math.sqrt(2));args=(f'({R}+cos(u))*cos(v)',f'({R}+cos(u))*sin(v)','sin(u)','u','0','2*pi','v','0','2*pi')
E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)});E.SubElement(cmd,'output',a0='Torus')
el=base('surfacecartesian3d','Torus',(150,140,175),view=4);E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
for k,path in enumerate(results[0]['paths']):
 name=f'Trace{k+1}';literal='{'+','.join('('+','.join(f'{v:.12f}' for v in p['xyz'])+')' for p in path)+'}'
 cmd=E.SubElement(c,'command',name='PolyLine');E.SubElement(cmd,'input',a0=literal);E.SubElement(cmd,'output',a0=name)
 el=base('polyline3d',name,view=4);E.SubElement(el,'lineStyle',thickness='5',type='0',typeHidden='1')
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
 for item in src.infolist():
  if item.filename not in ('geogebra.xml','geogebra_javascript.js','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
 out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True));out.writestr('geogebra_javascript.js',js)
report=dict(checks=checks,max_real_part_residual=maxerr,cases=[dict(x=r['x'],arcs=len(r['paths']),nodes=sum(map(len,r['paths']))) for r in results])
(DATA/'linked_line_torus_verification.json').write_text(json.dumps(report,indent=2))
print(DEST);print(json.dumps(report))
