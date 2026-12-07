"""An independently started torus trajectory, with post-hoc zero comparisons.
Copyright 2026 Shaimaa Said Soltan. MIT code; CC BY 4.0 construction.
"""
from pathlib import Path
import zipfile,subprocess,json,math,copy
import xml.etree.ElementTree as E
import mpmath as mp
ROOT=Path(__file__).resolve().parents[1]
GGB=ROOT if (ROOT/'geogebra_complex_line_to_torus.ggb').exists() else ROOT/'geogebra'
DEST=GGB/'geogebra_independent_torus_loops.ggb'
SOURCE=GGB/'geogebra_complex_line_to_torus.ggb'
mp.mp.dps=40
zeros=[mp.im(mp.zetazero(n)) for n in range(1,31)]
js=(ROOT/'scripts/linked_line_torus.js').read_text()+'\n'+(ROOT/'scripts/torus_loop_experiment.js').read_text()
js+='\nvar EX_zeros='+json.dumps([float(z) for z in zeros])+';\n'
test=js+'\nconsole.log(JSON.stringify([1,9,Math.sqrt(2)].map(function(A){return {A:A,crossings:EX_find(A,Math.PI/3,Math.PI/7,2)};})));'
cases=json.loads(subprocess.run(['node','-e',test],text=True,capture_output=True,check=True).stdout)
tau=mp.power(2,-mp.mpf(1)/4);nome=mp.exp(-mp.pi*tau)
t2,t3,t4=[mp.jtheta(n,0,nome)**4 for n in (2,3,4)]
e1=mp.pi**2*(t3+t4)/3;e2=mp.pi**2*(t2-t4)/3;e3=-mp.pi**2*(t2+t3)/3
d=mp.sqrt(e1-e3);m=(e2-e3)/(e1-e3);R=mp.sqrt(1+mp.sqrt(2));K=mp.sqrt((R+1)/(R-1))
def Y(q,A):
 u=mp.pi/3+A*q;v=mp.pi/7+q
 b=mp.atan2(mp.sin(u/2)/K,mp.cos(u/2))/mp.pi
 z=v/(2*mp.pi)+1j*tau*b
 sn=mp.ellipfun('sn',d*z,m)
 return -2*d**3*mp.ellipfun('cn',d*z,m)*mp.ellipfun('dn',d*z,m)/sn**3
reports=[]
for case in cases:
 A=mp.mpf(case['A']);rows=[]
 for p in case['crossings']:
  q=mp.findroot(lambda q:mp.re(Y(q,A))-.5,(mp.mpf(p['q'])-mp.mpf('1e-7'),mp.mpf(p['q'])+mp.mpf('1e-7')),solver='secant')
  yy=Y(q,A);assert abs(yy.real-.5)<mp.mpf('1e-28')
  assert abs(float(yy.imag)-p['im'])/(1+abs(float(yy.imag)))<1e-7
  tt=yy.imag;nearest=min(zeros,key=lambda z:abs(z-abs(tt)))
  rows.append(dict(q=float(q),height=float(tt),nearest_of_first_30=float(mp.sign(tt)*nearest),height_gap=float(abs(abs(tt)-nearest)),zeta_abs=float(abs(mp.zeta(mp.mpf('.5')+1j*tt)))))
 reports.append(dict(A=float(A),crossing_count=len(rows),crossings=rows))
for A in (1,9):assert abs(Y(mp.mpf('.2'),A)-Y(mp.mpf('.2')+2*mp.pi,A))<mp.mpf('1e-30')
initial=cases[0]['crossings'];first=reports[0]['crossings'][0]
with zipfile.ZipFile(SOURCE) as src:root=E.fromstring(src.read('geogebra.xml'))
root.set('id','independent-torus-loop-experiment');root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Independent torus loops: critical-line crossings, then zeta comparison',author='Shaimaa Said Soltan',date='2026-12-07')
def expr(label,formula,kind=None):
 at=dict(label=label,exp=formula)
 if kind:at['type']=kind
 E.SubElement(c,'expression',at)
def base(kind,label,color=(40,65,90),view=1,show=True,aux=True):
 el=E.SubElement(c,'element',type=kind,label=label)
 E.SubElement(el,'show',object=str(show).lower(),label='false',ev='8' if view==1 else '5')
 E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha='.16' if kind=='surfacecartesian3d' else '0')
 E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0');E.SubElement(el,'auxiliary',val=str(aux).lower())
 return el
def num(label,value,formula=None,limits=None,step=.01,x=30,y=30):
 expr(label,str(value) if formula is None else formula);el=base('numeric',label,show=limits is not None,aux=limits is None)
 E.SubElement(el,'value',val=str(value))
 if limits:
  E.SubElement(el,'slider',min=str(limits[0]),max=str(limits[1]),absoluteScreenLocation='true',width='200',x=str(x),y=str(y),fixed='true',horizontal='true',showAlgebra='true')
  E.SubElement(el,'animation',step=str(step),speed='.15',type='0',playing='false');el.find('show').set('label','true');el.find('labelMode').set('val','1')
def text(label,content,x,y,dynamic=False):
 expr(label,content if dynamic else json.dumps(content),'text');el=base('text',label)
 E.SubElement(el,'isLaTeX',val='false');E.SubElement(el,'absoluteScreenLocation',x='25',y=str({'Title':25,'Law':55,'ReadY':330,'Count':360,'CrossRead':390,'NearRead':420,'GapRead':450,'Period':555,'Reference':585,'Reference2':615}[label]));E.SubElement(el,'font',serif='false',sizeM='1',size='-1',style='0')
def curve(label,coords,parameter,start,end,color,view=4,thickness=4):
 cmd=E.SubElement(c,'command',name='CurveCartesian');args=(*coords,parameter,str(start),str(end));E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)});E.SubElement(cmd,'output',a0=label)
 el=base('curvecartesian3d' if len(coords)==3 else 'curvecartesian',label,color,view=view);E.SubElement(el,'lineStyle',thickness=str(thickness),type='0',typeHidden='1')
def point(label,coords,color,view=4):
 expr(label,'('+','.join(coords)+')','point3d' if len(coords)==3 else 'point');el=base('point3d' if len(coords)==3 else 'point',label,color,view=view)
 E.SubElement(el,'pointSize',val='6');E.SubElement(el,'pointStyle',val='0');E.SubElement(el,'coords',x='0',y='0',z='0' if len(coords)==3 else '1',**({'w':'1'} if len(coords)==3 else {}));return el
num('turns',2,limits=(1,8),step=1,x=270,y=200)
num('q',0,limits=(0,'2*pi*turns'),step=.01,x=30,y=90)
num('A',1,limits=(0,10),step=.1,x=270,y=90)
num('u_start',math.pi/3,limits=(0,'2*pi'),step=.01,x=30,y=145)
num('v_start',math.pi/7,limits=(0,'2*pi'),step=.01,x=270,y=145)
num('cross_index',1,limits=(1,100),step=1,x=30,y=200)
for label,val in [('cross_count',len(initial)),('cross_valid',1),('cross_q',first['q']),('cross_t',first['height']),('near_zero',first['nearest_of_first_30']),('height_gap',first['height_gap'])]:num(label,val)
num('comparison_valid',1)
num('R',float(R),'sqrt(1+sqrt(2))');num('K',float(K),'sqrt((R+1)/(R-1))')
num('u',math.pi/3,'u_start+A*q');num('v',math.pi/7,'v_start+q')
num('u_mod',math.pi/3,'u-2*pi*floor(u/(2*pi))')
num('a',1/14,'v/(2*pi)-floor(v/(2*pi))')
num('b',.1,'atan2(sin(u_mod/2)/K,cos(u_mod/2))/pi')
with zipfile.ZipFile(GGB/'geogebra_hodge_periods_E2.ggb') as source:hc=E.fromstring(source.read('geogebra.xml')).find('construction')
names=['tau_height','a_wrap','b_wrap','z_im','pole_distance','map_finite','s_r','s_i','c_r','c_i','s_norm','s3_r','s3_i','y_re','y_im']
for name in names:
 for kind in ('expression','element'):
  el=copy.deepcopy(hc.find(f"{kind}[@label='{name}']"))
  if kind=='expression' and name=='a_wrap':el.set('exp','a-floor(a+0.5)')
  if kind=='expression' and name=='b_wrap':el.set('exp','b-floor(b+0.5)')
  if kind=='element':el.find('show').set('object','false')
  c.append(el)
expr('CriticalLine','x=0.5');el=base('line','CriticalLine',(0,120,125));E.SubElement(el,'coords',x='1',y='0',z='-.5');E.SubElement(el,'lineStyle',thickness='4',type='0',typeHidden='1')
el=point('MovingY',('If(map_finite>0.5,y_re)','If(map_finite>0.5,y_im)'),(35,95,215),view=1)
E.SubElement(el,'trace',val='true')
point('MovingTorus',('(R+cos(u))*cos(v)','(R+cos(u))*sin(v)','sin(u)'),(35,95,215))
coords=('(R+cos(u_start+A*w))*cos(v_start+w)','(R+cos(u_start+A*w))*sin(v_start+w)','sin(u_start+A*w)')
curve('WholeOrbit',coords,'w',0,'2*pi*turns',(150,175,220),thickness=2)
curve('TracedOrbit',coords,'w',0,'q',(35,95,215),thickness=6)
# Context contour and torus are stored independently of the moving orbit.
with zipfile.ZipFile(SOURCE) as src:old=E.fromstring(src.read('geogebra.xml')).find('construction')
for el in old:
 name=el.get('label','');out=el.find('output');outname=out.get('a0','') if out is not None else ''
 if name=='Torus' or name.startswith('Trace') or outname=='Torus' or outname.startswith('Trace'):c.append(copy.deepcopy(el))
for name,pts,view in [('Crossings3D',[p['xyz'] for p in initial],4),('Crossings2D',[[.5,p['im']] for p in initial],1)]:
 expr(name,'{'+','.join('('+','.join(f'{v:.12f}' for v in row)+')' for row in pts)+'}')
 el=base('list',name,(225,110,20),view=view);E.SubElement(el,'pointSize',val='4');E.SubElement(el,'pointStyle',val='0')
el=point('SelectedCrossing',('(R+cos(u_start+A*cross_q))*cos(v_start+cross_q)','(R+cos(u_start+A*cross_q))*sin(v_start+cross_q)','sin(u_start+A*cross_q)'),(230,70,35))
E.SubElement(el,'condition',showObject='cross_valid>0.5')
text('Title','INDEPENDENT TORUS LOOP -> COMPLEX PLANE',-12,63)
text('Law','u = u_start + A*q; v = v_start + q. No zero height seeds.',-12,57)
text('ReadY','"Moving Y = " + y_re + " + i (" + y_im + ")"',-12,20,True)
text('Count','"Crossings found in chosen q range: " + cross_count',-12,14,True)
text('CrossRead','"Selected crossing q=" + cross_q + "; t=" + cross_t',-12,8,True)
text('NearRead','If(comparison_valid>0.5,"Nearest reference zero height: " + near_zero,"Outside the first-30-zero reference range")',-12,2,True)
text('GapRead','If(comparison_valid>0.5,"Height gap (not a zero test) = " + height_gap,"Large height: evaluate the zeta function separately")',-12,-4,True)
text('Period','Integer A: +2pi repeats the same orbit and mapped values.',-12,-48)
text('Reference','Orange marks: computed crossings, not assumed zeros.',-12,-54)
text('Reference2','cross_index beyond count: no selected crossing.',-12,-60)
for label,caption,script,x,y in [('NextPi','+ pi','SetValue(q,Min(q+pi,2*pi*turns))',30,245),('NextTwoPi','+ 2pi','SetValue(q,Min(q+2*pi,2*pi*turns))',130,245),('Reset','Restart','SetValue(q,0)',245,245),('GoCross','Go to crossing','SetValue(q,cross_q)',340,245)]:
 expr(label,json.dumps(caption),'button');el=base('button',label,aux=False);E.SubElement(el,'caption',val=caption);E.SubElement(el,'absoluteScreenLocation',x=str(x),y=str(y));E.SubElement(el,'ggbscript',onClick=script)
view=root.find('euclidianView');view.find('coordSystem').attrib.update(xZero='315',yZero='470',scale='24',yscale='6')
root.find('euclidianView3D/coordSystem').attrib.update(scale='90',xAngle='35',zAngle='-125')
with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
 for item in src.infolist():
  if item.filename not in ('geogebra.xml','geogebra_javascript.js','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
 out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True));out.writestr('geogebra_javascript.js',js)
((ROOT/'output/data' if (ROOT/'output').is_dir() else ROOT/'data')/'independent_torus_loop_results.json').write_text(json.dumps(dict(start_angles=['pi/3','pi/7'],q_range='0..4pi',reference_scope='First 30 positive zero heights, reflected for negative t; used only after crossing computation.',cases=reports),indent=2))
print(DEST)
for r in reports:
 print('A=',r['A'],'crossings=',r['crossing_count'],'first=',r['crossings'][:2])
