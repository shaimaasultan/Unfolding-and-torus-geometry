"""Plot six fitted Weierstrass preimages on the fixed Section 21 torus.
Copyright (c) 2026 Shaimaa Said Soltan. MIT script; CC BY 4.0 construction.
"""
from pathlib import Path
import zipfile,json,math
import xml.etree.ElementTree as E
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
DEST=ROOT/'geogebra/geogebra_zeta_zeros_torus_Z1_Z6.ggb'
DATA=ROOT/'data/torus_zeta_zero_preimages.json'
mp.mp.dps=55
t=mp.power(2,-mp.mpf(1)/4);R=mp.sqrt(1+mp.sqrt(2));K=mp.sqrt((R+1)/(R-1))
q=mp.exp(-mp.pi*t);th2,th3,th4=[mp.jtheta(j,0,q)**4 for j in (2,3,4)]
e1=mp.pi**2*(th3+th4)/3;e2=mp.pi**2*(th2-th4)/3;e3=-mp.pi**2*(th2+th3)/3
g2=-4*(e1*e2+e1*e3+e2*e3);g3=4*e1*e2*e3
d=mp.sqrt(e1-e3);m=(e2-e3)/(e1-e3)

def xy(z):
    s=mp.ellipfun('sn',d*z,m);c=mp.ellipfun('cn',d*z,m);n=mp.ellipfun('dn',d*z,m)
    return e3+(e1-e3)/s**2,-2*d**3*c*n/s**3

records=[];previous=(mp.mpf('.4947523891518681'),mp.mpf('.3526111035101562'));checks=0
for idx in range(1,7):
    target=mp.zetazero(idx);candidates=[]
    for x in mp.polyroots([4,0,-g2,-g3-target**2],maxsteps=300):
        z=mp.ellipf(mp.asin(mp.sqrt((e1-e3)/(x-e3))),m)/d
        if abs(xy(z)[1]-target)>abs(xy(-z)[1]-target):z=-z
        a=z.real-mp.floor(z.real);b=z.imag/t-mp.floor(z.imag/t)
        assert abs(xy(a+1j*t*b)[1]-target)<mp.mpf('1e-45');checks+=1
        candidates.append((a,b))
    def distance(pair):return sum(min(abs(pair[j]-previous[j]),1-abs(pair[j]-previous[j]))**2 for j in (0,1))
    a,b=min(candidates,key=distance);previous=(a,b)
    u=2*mp.atan(K*mp.tan(mp.pi*b))+(2*mp.pi if b>.5 else 0);v=2*mp.pi*a
    x,y=xy(a+1j*t*b)
    coords=((R+mp.cos(u))*mp.cos(v),(R+mp.cos(u))*mp.sin(v),mp.sin(u))
    assert abs((mp.sqrt(coords[0]**2+coords[1]**2)-R)**2+coords[2]**2-1)<mp.mpf('1e-45');checks+=1
    assert abs(y*y-4*x**3+g2*x+g3)<mp.mpf('1e-43');checks+=1
    records.append(dict(index=idx,a=mp.nstr(a,50),b=mp.nstr(b,50),u=mp.nstr(u,50),v=mp.nstr(v,50),
        u_degrees=mp.nstr(mp.degrees(u),35),v_degrees=mp.nstr(mp.degrees(v),35),
        zero_real=mp.nstr(target.real,50),zero_imag=mp.nstr(target.imag,50),
        cartesian=[float(c) for c in coords],mapping_error=mp.nstr(abs(y-target),10)))

with zipfile.ZipFile(SOURCE) as src:root=E.fromstring(src.read('geogebra.xml'))
root.set('id','six-fitted-zeta-zero-preimages')
pers=root.find('gui/perspectives/perspective');panes=pers.find('panes');panes.clear()
E.SubElement(panes,'pane',location='',divider='.29',orientation='1')
for view in pers.findall('views/view'):
    vid=view.get('id');view.set('visible','true' if vid in ('2','512') else 'false')
    if vid=='2':view.set('location','3');view.set('size','400')
    if vid=='512':view.set('location','1');view.set('size','1100')
root.find('euclidianView3D/coordSystem').attrib.update(scale='125',xAngle='35',zAngle='-125')
root.find('euclidianView3D/evSettings').set('axes','false')
for axis in root.findall('euclidianView3D/axis'):axis.set('show','false')
root.find('algebraView/mode').set('val','3')
root.find('kernel/algebraStyle').set('val','0')
root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Z1 to Z6: fitted zeta-zero preimages on the torus',author='Shaimaa Said Soltan',date='2026-12-06')

def expression(label,formula,kind=None):
    at=dict(label=label,exp=formula)
    if kind:at['type']=kind
    E.SubElement(c,'expression',at)

def base(kind,label,shown=False,color=(40,65,95),alpha=0,aux=False):
    el=E.SubElement(c,'element',type=kind,label=label)
    E.SubElement(el,'show',object=str(shown).lower(),label='false',ev='5')
    E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha=str(alpha))
    E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0')
    E.SubElement(el,'auxiliary',val=str(aux).lower())
    return el

def number(label,value,formula=None,limits=None,aux=False):
    expression(label,str(value) if formula is None else formula)
    el=base('numeric',label,aux=aux);E.SubElement(el,'value',val=str(value))
    if limits:
        E.SubElement(el,'slider',min=str(limits[0]),max=str(limits[1]),absoluteScreenLocation='true',width='210',x='25',y='45',fixed='false',horizontal='true',showAlgebra='true')
        E.SubElement(el,'animation',step='1',speed='.5',type='0',playing='false')
    return el

def selected(field):
    formula=records[-1][field]
    for row in reversed(records[:-1]):formula=f"If(zero_focus<={row['index']},{row[field]},{formula})"
    return formula

number('zero_focus',0,limits=(0,6))
number('show_points',1,limits=(0,1))
expression('Guide','"zero_focus: 0 shows ALL; 1..6 isolates a point. Readouts use Z1 when 0."','text')
el=base('text','Guide');E.SubElement(el,'isLaTeX',val='false')
number('zero_height',float(records[0]['zero_imag']),selected('zero_imag'))
number('meridian_degrees',float(records[0]['u_degrees']),selected('u_degrees'))
number('revolution_degrees',float(records[0]['v_degrees']),selected('v_degrees'))
number('a_selected',float(records[0]['a']),selected('a'))
number('b_selected',float(records[0]['b']),selected('b'))
number('R',float(R),'sqrt(1+sqrt(2))',aux=True)
cmd=E.SubElement(c,'command',name='Surface')
args=('(R+cos(u))*cos(v)','(R+cos(u))*sin(v)','sin(u)','u','0','2*pi','v','0','2*pi')
E.SubElement(cmd,'input',**{f'a{i}':arg for i,arg in enumerate(args)})
E.SubElement(cmd,'output',a0='Torus')
el=base('surfacecartesian3d','Torus',True,(155,140,180),.20,True)
E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')
colors=[(205,55,55),(225,125,20),(170,145,0),(30,150,95),(30,110,210),(135,55,165)]
for row,col in zip(records,colors):
    idx=row['index'];u=row['u'];v=row['v'];label=f'Z_{idx}'
    formula=f'((R+cos({u}))*cos({v}),(R+cos({u}))*sin({v}),sin({u}))'
    expression(label,formula,'point3d');el=base('point3d',label,True,col)
    el.find('show').set('label','true');el.find('labelMode').set('val','3')
    E.SubElement(el,'caption',val=f'Z{idx}')
    E.SubElement(el,'pointSize',val='5');E.SubElement(el,'pointStyle',val='0')
    E.SubElement(el,'coords',x=str(row['cartesian'][0]),y=str(row['cartesian'][1]),z=str(row['cartesian'][2]),w='1')
    E.SubElement(el,'condition',showObject=f'show_points>0.5 && (zero_focus==0 || zero_focus=={idx})')
    label_offsets=[(20,-20),(35,25),(65,40),(80,5),(65,-30),(25,-65)]
    ox,oy=label_offsets[idx-1]
    E.SubElement(el,'labelOffset',x=str(ox),y=str(oy))
expression('Interpretation','"Fitted preimages of KNOWN zeros under Y=wp prime; not a prediction of zeta zeros."','text')
el=base('text','Interpretation');E.SubElement(el,'isLaTeX',val='false')

with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
DATA.parent.mkdir(parents=True,exist_ok=True)
DATA.write_text(json.dumps(dict(description='Fitted preimages of the first six known zeta zeros, using the nearest previous branch at each step; not a derived zero law.',tau_imag=mp.nstr(t,50),records=records),indent=2)+'\n',encoding='utf-8')
print(DEST);print(f'{checks} high-precision checks passed; data: {DATA}')
