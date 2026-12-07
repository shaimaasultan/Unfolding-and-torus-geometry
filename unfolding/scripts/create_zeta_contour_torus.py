"""Sample Re(wp prime)=1/2 on the fixed torus and verify marker membership.
Copyright (c) 2026 Shaimaa Said Soltan. MIT script; CC BY 4.0 construction.
"""
from pathlib import Path
import itertools,json,math,zipfile
import xml.etree.ElementTree as E
import numpy as np
import mpmath as mp
import create_zeta_zero_torus as model

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'geogebra/geogebra_zeta_zeros_torus_contour.ggb'
DATA=ROOT/'data/torus_zeta_contours.json'
TMAX=1e6
heights=[float(row['zero_imag']) for row in model.records]
ts=np.unique(np.concatenate((np.linspace(0,50,401),np.geomspace(50,TMAX,401),heights)))
roots_prev=None;branches=[[] for _ in range(3)];checks=0;g2=model.g2;g3=model.g3
max_map_error=0.

def geometry(a,b):
    u=2*mp.atan(model.K*mp.tan(mp.pi*b))+(2*mp.pi if b>.5 else 0);v=2*mp.pi*a
    return [float((model.R+mp.cos(u))*mp.cos(v)),float((model.R+mp.cos(u))*mp.sin(v)),float(mp.sin(u))]

for Ti in ts:
    target=mp.mpc('.5',str(Ti))
    guesses=np.roots([4,0,-float(g2),complex(-g3-target**2)])
    if roots_prev is None:guesses=sorted(guesses,key=lambda x:x.real)
    else:guesses=min(itertools.permutations(guesses),key=lambda xs:sum(abs(xs[j]-roots_prev[j])**2 for j in range(3)))
    roots=[]
    for j,guess in enumerate(guesses):
        x=mp.mpc(complex(guess))
        for _ in range(6):x-=(4*x**3-g2*x-g3-target**2)/(12*x*x-g2)
        roots.append(complex(x))
        z=mp.ellipf(mp.asin(mp.sqrt((model.e1-model.e3)/(x-model.e3))),model.m)/model.d
        if abs(model.xy(z)[1]-target)>abs(model.xy(-z)[1]-target):z=-z
        a=z.real-mp.floor(z.real);b=z.imag/model.t-mp.floor(z.imag/model.t)
        xx,yy=model.xy(a+1j*model.t*b)
        error=float(abs(yy-target)/(1+abs(target)));max_map_error=max(max_map_error,error)
        assert error<1e-40;checks+=1
        xyz=geometry(a,b)
        branches[j].append(dict(T=float(Ti),a=float(a),b=float(b),xyz=xyz))
    roots_prev=roots

memberships=[]
for row in model.records:
    index=int(np.where(ts==float(row['zero_imag']))[0][0])
    distances=[math.dist(branch[index]['xyz'],row['cartesian']) for branch in branches]
    sheet=int(np.argmin(distances));assert distances[sheet]<1e-12;checks+=1
    memberships.append(sheet)
assert len(set(memberships))==1
highlight=memberships[0]
full_branches=[]
for branch in branches:
    negative=[dict(T=-r['T'],a=r['a'],b=(-r['b'])%1,xyz=[r['xyz'][0],r['xyz'][1],-r['xyz'][2]]) for r in reversed(branch[1:])]
    full=negative+branch
    # Conjugation gives the negative-height half; check independent samples.
    for rec in negative[::80]:
        zz=mp.mpf(rec['a'])+1j*model.t*mp.mpf(rec['b'])
        assert abs(model.xy(zz)[1]-mp.mpc('.5',str(rec['T'])))/(1+abs(rec['T']))<1e-11;checks+=1
    full_branches.append(full)

root=model.root;c=model.c
root.set('id','zeta-preimages-with-level-contour')
c.set('title','Z1-Z6 on the contour Re(wp prime)=1/2')
model.number('show_contour',1,limits=(0,1))
model.number('other_branches',0,limits=(0,1))
# Move the new controls before the existing controls, preserving dependency order.
for label in reversed(('show_contour','other_branches')):
    elements=[c.find(f"expression[@label='{label}']"),c.find(f"element[@label='{label}']")]
    for el in elements:c.remove(el)
    for el in reversed(elements):c.insert(0,el)

colors=[(125,155,185),(0,125,125),(185,150,120)]
for j,branch in enumerate(full_branches):
    label='ZeroContour' if j==highlight else f'OtherContour_{j+1}'
    # GeoGebra's XML expression parser can read lowercase scientific notation
    # as Euler's constant times a power. Fixed decimals prevent spurious spikes.
    literal='{'+','.join('('+','.join(format(v,'.17f') for v in r['xyz'])+')' for r in branch)+'}'
    command=E.SubElement(c,'command',name='PolyLine')
    E.SubElement(command,'input',a0=literal);E.SubElement(command,'output',a0=label)
    el=model.base('polyline3d',label,True,(0,115,115) if j==highlight else colors[j],aux=True)
    E.SubElement(el,'lineStyle',thickness='5' if j==highlight else '3',type='0',typeHidden='1')
    E.SubElement(el,'condition',showObject='show_contour>0.5'+('' if j==highlight else ' && other_branches>0.5'))

# The pole is deliberately not joined to either finite endpoint by a segment.
model.expression('LatticeOrigin','(R+1,0,0)','point3d')
el=model.base('point3d','LatticeOrigin',True,(90,90,95),aux=True)
el.find('show').set('label','true');E.SubElement(el,'pointSize',val='4');E.SubElement(el,'pointStyle',val='2')
E.SubElement(el,'caption',val='O (pole)');el.find('labelMode').set('val','3')
E.SubElement(el,'coords',x=str(float(model.R+1)),y='0',z='0',w='1')
model.expression('ContourGuide','"Teal: connected sampled branch through ALL six points. other_branches=1 shows the other two lifts."','text')
el=model.base('text','ContourGuide');E.SubElement(el,'isLaTeX',val='false')
model.expression('ContourScope','"Re Y=0.5 fixes the contour; zero heights select the markers. Finite arcs approach the pole; no artificial closure."','text')
el=model.base('text','ContourScope');E.SubElement(el,'isLaTeX',val='false')

with zipfile.ZipFile(model.SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
DATA.parent.mkdir(parents=True,exist_ok=True)
DATA.write_text(json.dumps(dict(description='Three numerically continued lifts of Y=0.5+iT, rendered as sampled open polygonal arcs on the fixed torus.',Tmax=TMAX,
    highlighted_branch=highlight+1,marker_branches=[j+1 for j in memberships],max_relative_mapping_error=max_map_error,
    samples_per_branch=len(full_branches[0]),checks=checks,branches=full_branches),indent=2)+'\n',encoding='utf-8')
print(DEST)
print(json.dumps(dict(checks=checks,marker_branches=[j+1 for j in memberships],samples_per_branch=len(full_branches[0]),max_relative_mapping_error=max_map_error)))
