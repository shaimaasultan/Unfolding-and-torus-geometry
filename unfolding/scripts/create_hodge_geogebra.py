"""Native GeoGebra illustration of Section 21. MIT software; CC BY 4.0 model.
Copyright (c) 2026 Shaimaa Said Soltan.
"""
from pathlib import Path
import xml.etree.ElementTree as E
import zipfile,math,json
import numpy as np
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'geogebra/geogebra_section17_torus_3D.ggb'
DEST=ROOT/'geogebra/geogebra_hodge_periods_E2.ggb'
mp.mp.dps=50
tau=mp.power(2,-mp.mpf(1)/4);nome=mp.exp(-mp.pi*tau)
t2,t3,t4=[mp.jtheta(j,0,nome)**4 for j in (2,3,4)]
e1=mp.pi**2*(t3+t4)/3;e2=mp.pi**2*(t2-t4)/3;e3=-mp.pi**2*(t2+t3)/3
g2=-4*(e1*e2+e1*e3+e2*e3);g3=4*e1*e2*e3
with zipfile.ZipFile(SOURCE) as z:root=E.fromstring(z.read('geogebra.xml'))
root.set('id','hodge-periods-elliptic-E2')
pers=root.find('gui/perspectives/perspective')
panes=pers.find('panes');panes.clear()
E.SubElement(panes,'pane',location='',divider='.24',orientation='1')
E.SubElement(panes,'pane',location='1',divider='.50',orientation='1')
for view in pers.findall('views/view'):
    vid=view.get('id');view.set('visible','true' if vid in ('1','2','512') else 'false')
    if vid=='2':view.set('location','3');view.set('size','350')
    if vid=='1':view.set('location','1,3');view.set('size','570')
    if vid=='512':view.set('location','1,1');view.set('size','570')
root.find('gui/font').set('size','14')
view=root.find('euclidianView')
view.find('size').attrib.update(width='760',height='745')
view.find('coordSystem').attrib.update(xZero='185',yZero='330',scale='145',yscale='145')
view.find('evSettings').attrib.update(axes='false',grid='false')
for ax in view.findall('axis'):ax.set('show','false')
view3=root.find('euclidianView3D')
view3.find('coordSystem').attrib.update(scale='65',xAngle='35',zAngle='-45')
view3.find('evSettings').set('axes','false')
for ax in view3.findall('axis'):ax.set('show','false')
root.find('algebraView/mode').set('val','3')
root.remove(root.find('construction'))
c=E.SubElement(root,'construction',title='Periods, wrapping and algebraic cycles on E squared',author='Shaimaa Said Soltan',date='2026-12-06')

def expr(label,formula,kind=None):
    a=dict(label=label,exp=formula)
    if kind:a['type']=kind
    E.SubElement(c,'expression',a)

def base(kind,label,color=(50,60,75),shown=True,view=1,condition=None,alpha=0,aux=True):
    el=E.SubElement(c,'element',type=kind,label=label)
    E.SubElement(el,'show',object=str(shown).lower(),label='false',ev='8' if view==1 else '5')
    E.SubElement(el,'objColor',r=str(color[0]),g=str(color[1]),b=str(color[2]),alpha=str(alpha))
    E.SubElement(el,'layer',val='0');E.SubElement(el,'labelMode',val='0')
    E.SubElement(el,'auxiliary',val=str(aux).lower())
    if condition:E.SubElement(el,'condition',showObject=condition)
    return el

def num(label,value,formula=None,limits=None,step=.01,y=30,script=None,aux=False):
    expr(label,str(value) if formula is None else formula)
    el=base('numeric',label,shown=limits is not None and label=='scene',aux=aux)
    if label=='scene':el.find('show').set('label','true')
    E.SubElement(el,'value',val=str(value))
    if limits:
        E.SubElement(el,'slider',min=str(limits[0]),max=str(limits[1]),absoluteScreenLocation='true',width='190',x='22',y=str(y),fixed='false',horizontal='true',showAlgebra='true')
        E.SubElement(el,'animation',step=str(step),speed='.4',type='0',playing='false')
        E.SubElement(el,'lineStyle',thickness='4',type='0',typeHidden='1')
    if script:E.SubElement(el,'ggbscript',onUpdate=script)

def text(label,message,x,y,condition=None,dynamic=False,size=0):
    expr(label,message if dynamic else json.dumps(message,ensure_ascii=False),'text')
    el=base('text',label,condition=condition)
    E.SubElement(el,'isLaTeX',val='false');E.SubElement(el,'font',serif='false',sizeM='1',size=str(size),style='0')
    E.SubElement(el,'startPoint',x=str(x),y=str(y),z='1')

def curve(label,coords,start='0',end='1',color=(80,90,110),condition=None,view=1,thickness=4):
    cmd=E.SubElement(c,'command',name='CurveCartesian')
    args=(*coords,'t',start,end)
    E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)})
    E.SubElement(cmd,'output',a0=label)
    el=base('curvecartesian3d' if len(coords)==3 else 'curvecartesian',label,color,condition=condition,view=view)
    E.SubElement(el,'lineStyle',thickness=str(thickness),type='0',typeHidden='1')

def point(label,coords,color=(30,100,200),condition=None,view=1):
    expr(label,'('+','.join(coords)+')','point3d' if len(coords)==3 else 'point')
    el=base('point3d' if len(coords)==3 else 'point',label,color,condition=condition,view=view)
    E.SubElement(el,'pointSize',val='6');E.SubElement(el,'pointStyle',val='0')
    if len(coords)==3:E.SubElement(el,'coords',x='0',y='0',z='0',w='1')
    else:E.SubElement(el,'coords',x='0',y='0',z='1')

def surface(label,shift,condition=None,scale='1'):
    cmd=E.SubElement(c,'command',name='Surface')
    args=(f'{shift}+{scale}*(R+cos(u))*cos(v)',f'{scale}*(R+cos(u))*sin(v)',f'{scale}*sin(u)','u','0','2*pi','v','0','2*pi')
    E.SubElement(cmd,'input',**{f'a{i}':v for i,v in enumerate(args)})
    E.SubElement(cmd,'output',a0=label)
    el=base('surfacecartesian3d',label,(145,115,180),view=4,condition=condition,alpha=.30)
    E.SubElement(el,'lineStyle',thickness='1',type='0',typeHidden='1')

num('scene',4,limits=(0,4),step=1,y=35)
num('a',.25,limits=(0,1),y=80)
num('b',.30,limits=(0,1),y=125)
num('n',0,limits=(-2,2),step=1,y=170)
num('k',0,limits=(-2,2),step=1,y=215)
num('cycle',3,limits=(0,3),step=1,y=260)
num('x_c',12,limits=(float(e1)+.01,32),step=.05,y=305)
num('tau_height',float(tau),formula='2^(-1/4)')
num('R',math.sqrt(1+math.sqrt(2)),formula='sqrt(1+sqrt(2))')
num('K',0,formula='sqrt((R+1)/(R-1))',aux=True)
num('u',0,formula='If(abs(b-0.5)<10^(-9),pi,If(b<0.5,2*atan(K*tan(pi*b)),2*atan(K*tan(pi*b))+2*pi))',aux=True)
num('v',0,formula='2*pi*a',aux=True)
num('a_1',.25,formula='If(cycle==1,0,a)',aux=True)
num('a_2',.25,formula='If(cycle==2,0,If(cycle==3,a,b))',aux=True)
num('Q',float(mp.exp(-2*mp.pi*tau)),formula='exp(-2*pi*tau_height)')
num('raw_radius',0,formula='exp(-2*pi*tau_height*(b+k))')
num('quotient_radius',0,formula='raw_radius/Q^k')
num('wrapping_error',0,formula='abs(quotient_radius-exp(-2*pi*tau_height*b))')
num('g_2',float(g2));num('g_3',float(g3));num('e_1',float(e1))
num('y_c',0,formula='sqrt(4*x_c^3-g_2*x_c-g_3)')
num('cubic_error',0,formula='y_c^2-(4*x_c^3-g_2*x_c-g_3)')
num('det_J',2,formula='2')
num('diagonal_error',0,formula='abs(a_1-a_2)')

# Actual complex uniformization, evaluated by a 20-term Fourier series on a
# centered fundamental cell. Separating real/imaginary parts avoids requiring
# a browser, network request, or a special-function plugin inside GeoGebra.
num('a_wrap',.25,formula='a+n-floor(a+n+0.5)',aux=True)
num('b_wrap',.30,formula='b+k-floor(b+k+0.5)',aux=True)
num('z_im',0,formula='tau_height*b_wrap',aux=True)
num('pole_distance',0,formula='sqrt(a_wrap^2+z_im^2)',aux=True)
num('map_finite',1,formula='If(pole_distance>10^(-6),1,0)')
for label,formula in (
    ('s_r','sin(pi*a_wrap)*cosh(pi*z_im)'),
    ('s_i','cos(pi*a_wrap)*sinh(pi*z_im)'),
    ('c_r','cos(pi*a_wrap)*cosh(pi*z_im)'),
    ('c_i','-sin(pi*a_wrap)*sinh(pi*z_im)'),
    ('s_norm','s_r^2+s_i^2'),
    ('s3_r','s_r*(s_r^2-3*s_i^2)'),
    ('s3_i','s_i*(3*s_r^2-s_i^2)')):
    num(label,0,formula=formula,aux=True)
q2=mp.exp(-2*mp.pi*tau)
def fourier(kind):
    terms=[]
    for j in range(1,21):
        co=mp.mpf(j if kind.startswith('x') else j*j)*q2**j/(1-q2**j)
        co=format(float(co),'.55f')
        arg=f'(2*pi*{j}*a_wrap)';hyp=f'(2*pi*{j}*z_im)'
        fac={'xr':f'(1-cos{arg}*cosh{hyp})',
             'xi':f'sin{arg}*sinh{hyp}',
             'yr':f'sin{arg}*cosh{hyp}',
             'yi':f'cos{arg}*sinh{hyp}'}[kind]
        terms.append(f'({co}*{fac})')
    return '('+'+'.join(terms)+')'
mapping={
 'x_re':'-pi^2/3+pi^2*(s_r^2-s_i^2)/s_norm^2+8*pi^2*'+fourier('xr'),
 'x_im':'-2*pi^2*s_r*s_i/s_norm^2+8*pi^2*'+fourier('xi'),
 'y_re':'-2*pi^3*(c_r*s3_r+c_i*s3_i)/s_norm^3+16*pi^3*'+fourier('yr'),
 'y_im':'-2*pi^3*(c_i*s3_r-c_r*s3_i)/s_norm^3+16*pi^3*'+fourier('yi')}
for label,formula in mapping.items():num(label,0,formula=f'If(map_finite>0.5,{formula},0)')
num('map_x_abs',0,formula='sqrt(x_re^2+x_im^2)',aux=True)
num('map_y_abs',0,formula='sqrt(y_re^2+y_im^2)',aux=True)
num('residual_re',0,formula='y_re^2-y_im^2-4*(x_re^3-3*x_re*x_im^2)+g_2*x_re+g_3',aux=True)
num('residual_im',0,formula='2*y_re*y_im-4*(3*x_re^2*x_im-x_im^3)+g_2*x_im',aux=True)
num('map_relative_error',0,formula='sqrt(residual_re^2+residual_im^2)/(1+map_y_abs^2+4*map_x_abs^3+abs(g_2)*map_x_abs+abs(g_3))')

# A fixed exact non-CM example: tau is algebraic of degree four, not imaginary quadratic.
text('Title','SECTION 21: periods -> elliptic curve -> E^2',-.95,1.15,size=1)
text('Scenes','scene: 0 periods | 1 wrapping | 2 cycles | 3 real cubic | 4 actual map',-.95,.95,size=-1)
text('Controls','a,b: position | n,k: lift shifts | cycle: 0 free, 1 D1, 2 D2, 3 diagonal',-.95,.75,size=-1)
text('Mode0','Two periods: orange meridian, teal parallel.',-.95,.55,'scene==0')
text('Mode1','Wrapped point uses W / Q^k. Raw W may be far off screen.',-.95,.55,'scene==1',size=-1)
text('Mode2','REAL SLICE: beta1=beta2=0 of the 4D space E x E.',-.95,.55,'scene==2',size=-1)
text('Mode3','REAL LOCUS of y^2=4x^3-g2*x-g3; axes scaled separately.',-.95,.55,'scene==3',size=-1)
text('Mode4','BLUE torus point -> BLUE X=wp(zeta) and Y=wp prime(zeta).',-.95,.55,'scene==4',size=-1)
text('MapResidual','"Relative complex-cubic residual = " + map_relative_error',-.95,.35,'scene==4 && map_finite>0.5',True,size=-1)

# Panel geometry lies below the control header, translated down in the 2D view.
for j in range(-2,4):
    curve(f'GridV{j+2}',(str(j),'tau_height*t-1.7'),'-2','3',color=(210,210,220),condition='scene==0',thickness=1)
    curve(f'GridH{j+2}',('t',f'{j}*tau_height-1.7'),'-2','3',color=(210,210,220),condition='scene==0',thickness=1)
for j,(xx,yy,col) in enumerate([('t','-1.7',(35,140,145)),('1','tau_height*t-1.7',(210,108,43)),('1-t','tau_height-1.7',(35,140,145)),('0','tau_height*(1-t)-1.7',(210,108,43))]):
    curve(f'Cell{j}',(xx,yy),color=col,condition='scene==0')
point('Lift',('a+n','tau_height*(b+k)-1.7'),(170,75,160),'scene==0')
point('Reduced',('a','tau_height*b-1.7'),(25,100,205),'scene==0')
text('LatticeLabel','Blue: reduced lift; purple: lift + n + k*tau',-.95,-2.1,'scene==0',size=-1)
text('LatticeValues','"tau = i " + tau_height + ";  R = " + R',-.95,-2.35,'scene==0',True)
curve('UnitCircle',('cos(t)','sin(t)-.85'),'0','2*pi',(200,200,210),'scene==1',thickness=2)
curve('InnerCircle',('Q*cos(t)','Q*sin(t)-.85'),'0','2*pi',(100,160,170),'scene==1',thickness=2)
point('W_reduced',('quotient_radius*cos(2*pi*(a+n))','quotient_radius*sin(2*pi*(a+n))-.85'),(25,100,205),'scene==1')
point('AngularPhase',('cos(2*pi*a)','sin(2*pi*a)-.85'),(210,108,43),'scene==1')
text('WrapValues','"Q = " + Q + "; quotient error = " + wrapping_error',-.95,-2.1,'scene==1',True)
text('WrapNote','n changes the argument by 2pi*n; k multiplies raw W by Q^k.',-.95,-2.35,'scene==1',size=-1)

# Real one-angle slice of E^2, explicitly not a rendering of the full four-real-dimensional variety.
curve('SquareBottom',('t','-1.7'),color=(200,200,210),condition='scene==2',thickness=1)
curve('SquareTop',('t','-.7'),color=(200,200,210),condition='scene==2',thickness=1)
curve('D1_slice',('0','t-1.7'),color=(210,108,43),condition='scene==2')
curve('D2_slice',('t','-1.7'),color=(35,140,145),condition='scene==2')
curve('Diagonal_slice',('t','t-1.7'),color=(170,75,160),condition='scene==2')
point('Pair',('a_1','a_2-1.7'),(25,100,205),'scene==2')
text('CycleLabels','Orange D1: P1=O | Teal D2: P2=O | Purple: P1=P2',-.95,.25,'scene==2',size=-1)
text('ClassProof','Intersection matrix: ((0,1,1),(1,0,1),(1,1,0)); det=2.',-.95,-2.1,'scene==2',size=-1)
text('SpanProof','Non-CM: dim Hdg^1(E^2)=3, so these classes form a basis.',-.95,-2.35,'scene==2',size=-1)
text('PairNote','Left and right 3D tori are the two factors, not E^2 embedded in 3D.',-.95,-2.6,'scene==2',size=-1)

# Display both real components of the cubic, including its bounded oval.
num('e_2',float(e2),aux=True);num('e_3',float(e3),aux=True)
for sign in ('1','-1'):
    curve('CubicOpen'+('P' if sign=='1' else 'M'),('t/16',f'{sign}*sqrt(4*t^3-g_2*t-g_3)/280-1.0'),'e_1','32',(35,140,145),'scene==3')
    curve('CubicOval'+('P' if sign=='1' else 'M'),('t/16',f'{sign}*sqrt(4*t^3-g_2*t-g_3)/280-1.0'),'e_3','e_2',(170,75,160),'scene==3')
point('CubicPoint',('x_c/16','y_c/280-1'),(210,108,43),'scene==3')
point('MappedRealPoint',('x_re/16','y_re/280-1'),(25,100,205),'scene==3 && map_finite>0.5 && abs(x_im)<10^(-7) && abs(y_im)<10^(-7)')
text('RealMapNote','Orange: independent x_c. Blue: actual map when X,Y are real; set b=0.',-.95,.35,'scene==3',size=-1)
text('CubicLabel','"g2 = " + g_2 + "; g3 = " + g_3',-.95,-2.1,'scene==3',True)
text('CubicCheck','"Cubic residual = " + cubic_error',-.95,-2.35,'scene==3',True)
text('CubicNote','Complex curve has real dimension 2; these real points show only a slice.',-.95,-2.6,'scene==3',size=-1)

# Four real coordinates of the mapped point require two complex-coordinate
# panels. A radial display compression keeps finite points visible near poles.
for label,center in [('X',0),('Y',2)]:
    curve('MapFrame'+label,(f'{center}+.72*cos(t)','.72*sin(t)-.85'),'0','2*pi',(210,210,220),'scene==4',thickness=1)
    curve('MapH'+label,(f'{center}+.72*t','-.85'),'-1','1',(225,225,230),'scene==4',thickness=1)
    curve('MapV'+label,(str(center),'.72*t-.85'),'-1','1',(225,225,230),'scene==4',thickness=1)
text('XPanel','X = wp(zeta), complex plane',-.72,.05,'scene==4',size=-1)
text('YPanel','Y = wp prime(zeta), complex plane',1.28,.05,'scene==4',size=-1)
point('MappedX',('.7*x_re/(16+map_x_abs)','.7*x_im/(16+map_x_abs)-.85'),(25,100,205),'scene==4 && map_finite>0.5')
point('MappedY',('2+.7*y_re/(180+map_y_abs)','.7*y_im/(180+map_y_abs)-.85'),(25,100,205),'scene==4 && map_finite>0.5')
text('MapXRe','"Re X = " + x_re',-.95,-1.85,'scene==4 && map_finite>0.5',True,size=-1)
text('MapXIm','"Im X = " + x_im',-.95,-2.05,'scene==4 && map_finite>0.5',True,size=-1)
text('MapYRe','"Re Y = " + y_re',1.05,-1.85,'scene==4 && map_finite>0.5',True,size=-1)
text('MapYIm','"Im Y = " + y_im',1.05,-2.05,'scene==4 && map_finite>0.5',True,size=-1)
text('CompressionNote','Panels use radial compression. Move a,b: ALL BLUE points are linked.',-.95,-2.35,'scene==4 && map_finite>0.5',size=-1)
text('PoleNote','Lattice origin: elliptic-curve point at infinity; affine X,Y are not finite.',-.95,-2.1,'scene==4 && map_finite<0.5',size=-1)

surface('Torus',0,'scene!=2')
curve('Meridian',('(R+cos(t))*cos(v)','(R+cos(t))*sin(v)','sin(t)'),'0','2*pi',(210,108,43),'scene!=2',4)
curve('Parallel',('(R+cos(u))*cos(t)','(R+cos(u))*sin(t)','sin(u)'),'0','2*pi',(35,140,145),'scene!=2',4)
point('P',('(R+cos(u))*cos(v)','(R+cos(u))*sin(v)','sin(u)'),(25,100,205),'scene!=2',4)
surface('FactorOne','-1.5','scene==2','.45');surface('FactorTwo','1.5','scene==2','.45')
point('P1',('-1.5+.45*(R+1)*cos(2*pi*a_1)','.45*(R+1)*sin(2*pi*a_1)','0'),(210,108,43),'scene==2',4)
point('P2',('1.5+.45*(R+1)*cos(2*pi*a_2)','.45*(R+1)*sin(2*pi*a_2)','0'),(35,140,145),'scene==2',4)

# Independent mathematical checks, including exact non-CM choice and elliptic coefficients.
checks=0
assert mp.almosteq(tau**4,mp.mpf('.5'));checks+=1
assert abs(float(g2**3-27*g3**2))>1;checks+=1
mparam=(e2-e3)/(e1-e3)
for z in [.12,.2,.32,.43]:
    zz=mp.mpf(z);s=mp.ellipfun('sn',mp.sqrt(e1-e3)*zz,mparam)
    cn=mp.ellipfun('cn',mp.sqrt(e1-e3)*zz,mparam);dn=mp.ellipfun('dn',mp.sqrt(e1-e3)*zz,mparam)
    x=e3+(e1-e3)/s**2;y=-2*(e1-e3)**mp.mpf('1.5')*cn*dn/s**3
    assert abs(y*y-(4*x**3-g2*x-g3))<mp.mpf('1e-35');checks+=1
RR=math.sqrt(1+math.sqrt(2));tt=float(tau);KK=math.sqrt((RR+1)/(RR-1))
for bb in np.linspace(.001,.999,100):
    uu=2*math.atan(KK*math.tan(math.pi*bb))+(2*math.pi if bb>.5 else 0)
    # dxi/du=1/(R+cos u); xi=2pi*tau*b.
    eps=1e-6
    def inv(v):return 2*math.atan(KK*math.tan(math.pi*v))+(2*math.pi if v>.5 else 0)
    derivative=(inv(bb+eps)-inv(bb-eps))/(2*eps)
    assert abs(derivative/(RR+math.cos(uu))-2*math.pi*tt)<1e-6;checks+=1
    for kk in (-2,0,2):
        assert math.isclose(math.exp(-2*math.pi*tt*(bb+kk))/float(mp.exp(-2*mp.pi*tau))**kk,math.exp(-2*math.pi*tt*bb),rel_tol=1e-12);checks+=1
assert round(np.linalg.det([[0,1,1],[1,0,1],[1,1,0]]))==2;checks+=1

# Evaluate the very expressions serialized into the GeoGebra file, not merely
# a separate implementation of the same intended map.
for aa,bb in np.random.default_rng(2106).uniform(.01,.99,(150,2)):
    ar=aa-math.floor(aa+.5);bi=float(tau)*(bb-math.floor(bb+.5))
    sr=math.sin(math.pi*ar)*math.cosh(math.pi*bi);si=math.cos(math.pi*ar)*math.sinh(math.pi*bi)
    env=dict(pi=math.pi,s_r=sr,s_i=si,s_norm=sr*sr+si*si,
             s3_r=sr*(sr*sr-3*si*si),s3_i=si*(3*sr*sr-si*si),
             c_r=math.cos(math.pi*ar)*math.cosh(math.pi*bi),
             c_i=-math.sin(math.pi*ar)*math.sinh(math.pi*bi),
             a_wrap=ar,z_im=bi,sin=math.sin,cos=math.cos,sinh=math.sinh,cosh=math.cosh)
    vals={key:eval(formula.replace('^','**'),{'__builtins__':{}},env) for key,formula in mapping.items()}
    xx=complex(vals['x_re'],vals['x_im']);yy=complex(vals['y_re'],vals['y_im'])
    zz=mp.mpc(ar,bi);ss=mp.ellipfun('sn',mp.sqrt(e1-e3)*zz,mparam)
    cc=mp.ellipfun('cn',mp.sqrt(e1-e3)*zz,mparam);dd=mp.ellipfun('dn',mp.sqrt(e1-e3)*zz,mparam)
    xtrue=complex(e3+(e1-e3)/ss**2)
    ytrue=complex(-2*(e1-e3)**mp.mpf('1.5')*cc*dd/ss**3)
    assert abs(xx-xtrue)/(1+abs(xtrue))<1e-12;checks+=1
    assert abs(yy-ytrue)/(1+abs(ytrue))<1e-12;checks+=1
    denom=1+abs(yy)**2+4*abs(xx)**3+abs(float(g2)*xx)+abs(float(g3))
    assert abs(yy*yy-4*xx**3+float(g2)*xx+float(g3))/denom<1e-12;checks+=1
    for nn,kk in ((-2,2),(1,-1)):
        assert abs((aa+nn-math.floor(aa+nn+.5))-ar)<1e-14
        assert abs((bb+kk-math.floor(bb+kk+.5))-(bb-math.floor(bb+.5)))<1e-14
        checks+=1

with zipfile.ZipFile(SOURCE) as src,zipfile.ZipFile(DEST,'w',zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        if item.filename not in ('geogebra.xml','geogebra_thumbnail.png'):out.writestr(item,src.read(item.filename))
    out.writestr('geogebra.xml',E.tostring(root,encoding='utf-8',xml_declaration=True))
print(DEST);print(checks,'checks passed')
