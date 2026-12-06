"""Part 3: exact off-axis returns and the Section 17 two-angle torus.

Captioned, silent H.264 video; scientific geometry is generated from the equations.
"""
from pathlib import Path
import argparse
import math
import subprocess
import sys
import textwrap
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tmp/video-deps'))
import imageio_ffmpeg

sys.stdout.reconfigure(encoding='utf-8')
W,H,FPS=1280,720,24
TMP=ROOT/'tmp/part3';TMP.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'videos/unfolding-part-3-exact-returns-and-torus.mp4'
OUT.parent.mkdir(parents=True,exist_ok=True)
BG='#10191e';INK='#edf4f5';MUTED='#afc3cc';TEAL='#65ded0';PURPLE='#b09afb';ORANGE='#e6a15e'
PAPER='#f7faf9';DARK='#263d48';R0=math.exp(math.pi)
F={n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n) for n in (12,13,14,15,16,18,20,22,24,28,32,40,48)}
FB={n:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',n) for n in (14,16,20,24,32,40,48)}


def txt(d,xy,s,size=18,fill=INK,bold=False):
    d.text(xy,s,font=(FB if bold else F)[size],fill=fill)


def wrap(d,xy,s,width=40,size=18,fill=MUTED,maxlines=5):
    for j,line in enumerate(textwrap.wrap(s,width)[:maxlines]):
        txt(d,(xy[0],xy[1]+j*(size+7)),line,size,fill)


def smooth(t):
    t=float(np.clip(t,0,1));return t*t*(3-2*t)


def travel(t):
    return smooth((t-.08)/.76)


def phase_s(h):
    lo,hi=1.,max(2.,h*math.pi+2)
    for _ in range(45):
        m=(lo+hi)/2
        if m*math.log(m)/math.pi<h:lo=m
        else:hi=m
    return (lo+hi)/2


def base(title,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    txt(d,(30,17),'UNFOLDING LAB / PART THREE',16,TEAL)
    txt(d,(30,48),title,32,INK,True)
    wrap(d,(32,99),subtitle,115,15,maxlines=2)
    d.rounded_rectangle((28,151,815,626),8,fill=PAPER)
    d.rounded_rectangle((833,151,1252,626),8,fill='#19272e',outline='#35464d')
    return im


def bottom(im,line1,line2=''):
    d=ImageDraw.Draw(im);txt(d,(32,644),line1,18,TEAL)
    txt(d,(32,680),line2,14,MUTED)


def notes(im,heading,items):
    d=ImageDraw.Draw(im);txt(d,(854,174),heading,14,PURPLE)
    y=211
    for text in items:
        wrap(d,(854,y),text,35,20,INK,maxlines=3)
        y+=28*(len(textwrap.wrap(text,35)[:3]))+24


def plot(im,bounds,label):
    pw,ph=746,419
    panel=Image.new('RGB',(pw,ph),PAPER);d=ImageDraw.Draw(panel)
    xmin,xmax,ymin,ymax=bounds;scale=min((pw-40)/(xmax-xmin),(ph-36)/(ymax-ymin))
    cx,cy=(xmin+xmax)/2,(ymin+ymax)/2
    def mp(z):return (pw/2+(float(np.real(z))-cx)*scale,ph/2-(float(np.imag(z))-cy)*scale)
    step=1 if xmax-xmin<=12 else 2
    for n in np.arange(math.floor(xmin/step)*step,xmax+step,step):
        x,_=mp(n+0j);d.line((x,0,x,ph),fill='#e1e8e7')
    for n in np.arange(math.floor(ymin/step)*step,ymax+step,step):
        _,y=mp(1j*n);d.line((0,y,pw,y),fill='#e1e8e7')
    x0,y0=mp(0);d.line((x0,0,x0,ph),fill='#9baeb1');d.line((0,y0,pw,y0),fill='#9baeb1')
    for n in range(math.ceil(xmin),math.floor(xmax)+1):
        x,y=mp(n);txt(d,(x+3,max(0,min(ph-17,y+3))),str(n),12,'#6f858b')
    txt(d,(10,5),label,13,'#456269')
    def line(z,color,width=2):d.line([mp(q) for q in z],fill=color,width=width)
    def dot(z,color=ORANGE,rad=6,outline=DARK):
        x,y=mp(z);d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=color,outline=outline,width=2)
    def ring(z,color=ORANGE,rad=9):
        x,y=mp(z);d.ellipse((x-rad,y-rad,x+rad,y+rad),outline=color,width=2)
    def finish():im.paste(panel,(48,181))
    return panel,d,mp,line,dot,ring,finish


def torus_xyz(u,v,b=.55,major=2.6):
    rho=np.exp(b*np.sin(u))
    return np.stack(((major+rho*np.cos(u))*np.cos(v),
                     (major+rho*np.cos(u))*np.sin(v),rho*np.sin(u)),axis=-1)


def project(points,az,elev):
    x=points[...,0]*math.cos(az)-points[...,1]*math.sin(az)
    y=points[...,0]*math.sin(az)+points[...,1]*math.cos(az)
    z=points[...,2]
    return np.stack((x,z*math.cos(elev)-y*math.sin(elev),
                     y*math.cos(elev)+z*math.sin(elev)),axis=-1)


@lru_cache(maxsize=12)
def mesh(b,major,sweep=2*math.pi):
    u=np.linspace(0,2*math.pi,49);v=np.linspace(0,sweep,65)
    uu,vv=np.meshgrid(u,v,indexing='ij')
    p=torus_xyz(uu,vv,b,major)
    quads=np.stack((p[:-1,:-1],p[1:,:-1],p[1:,1:],p[:-1,1:]),axis=-2).reshape(-1,4,3)
    normal=-np.cross(quads[:,1]-quads[:,0],quads[:,3]-quads[:,0])
    normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-10)
    light=np.array([-.4,-.5,.77]);light/=np.linalg.norm(light)
    shade=.5+.45*np.maximum(normal@light,0)
    colors=np.clip(shade[:,None]*np.array([172,143,238]),0,255).astype(np.uint8)
    return quads,colors


def torus_view(im,b=.55,major=2.6,az=.3,elev=.85,sweep=2*math.pi,
               meridian=None,parallel=None,point=None,path=False,cut=False):
    # Render in units r0. Camera fitting uses the full surface throughout a sweep.
    if sweep<.001:sweep=.001
    quads,colors=mesh(round(b,6),round(major,6),round(sweep,6))
    full,_=mesh(round(b,6),round(major,6))
    fullq=project(full,az,elev)
    lo=fullq[...,:2].min(axis=(0,1));hi=fullq[...,:2].max(axis=(0,1))
    scale=min(720/(hi[0]-lo[0]),395/(hi[1]-lo[1]))
    middle=(lo+hi)/2
    def screen(q):
        return np.stack((421+(q[...,0]-middle[0])*scale,
                         395-(q[...,1]-middle[1])*scale),axis=-1)
    qq=project(quads,az,elev);pixels=screen(qq)
    depth=qq[:,:,2].mean(axis=1)
    primitives=[]
    if cut:
        # Keep only one revolution half; the open boundaries are meridians.
        centers=quads.mean(axis=1)
        mask=centers[:,1]>=0
    else:mask=np.ones(len(quads),dtype=bool)
    for j in np.nonzero(mask)[0]:
        primitives.append((float(depth[j]),0,pixels[j].tolist(),tuple(map(int,colors[j]))))
    def curve(u,v,color,width=3):
        p=project(torus_xyz(u,v,b,major),az,elev)
        xy=screen(p)
        for j in range(len(p)-1):
            primitives.append((float((p[j,2]+p[j+1,2])/2)-.007,1,
                               [tuple(xy[j]),tuple(xy[j+1])],(color,width)))
    ts=np.linspace(0,2*math.pi,161)
    if meridian is not None:curve(ts,np.full_like(ts,meridian),'#d88b43',3)
    if parallel is not None:curve(np.full_like(ts,parallel),ts,'#279d9a',3)
    if sweep<2*math.pi-.01:
        curve(ts,np.zeros_like(ts),'#d88b43',3)
        curve(ts,np.full_like(ts,sweep),'#d88b43',3)
    if cut:
        curve(ts,np.zeros_like(ts),'#d88b43',4)
        curve(ts,np.full_like(ts,math.pi),'#d88b43',4)
    if path:
        t=np.linspace(0,2*math.pi,600);curve(9*t,t,'#3b77c5',2)
    if point is not None:
        p=project(torus_xyz(np.array(point[0]),np.array(point[1]),b,major),az,elev)
        xy=screen(p)
        primitives.append((float(p[2])-.04,2,tuple(xy),None))
    d=ImageDraw.Draw(im)
    for _,kind,xy,color in sorted(primitives,key=lambda z:z[0],reverse=True):
        if kind==0:d.polygon(xy,fill=color)
        elif kind==1:d.line(xy,fill=color[0],width=color[1])
        else:
            x,y=xy;d.ellipse((x-7,y-7,x+7,y+7),fill='#e4ad43',outline='white',width=2)
    txt(d,(48,166),'3D SURFACE / DISPLAY UNITS: r₀ = exp(π)',13,'#456269')


CHAPTERS=[
    ('intro',6,'Exact returns and a torus'),
    ('spiral',12,'A revolution can change the radius'),
    ('periodic',16,'Make the radius repeat with the angle'),
    ('logphase',12,'The slider S is not the rotation angle'),
    ('column',12,'One column, shared angular motion'),
    ('meridian',12,'Choose a closed meridian'),
    ('revolve',18,'Add the second independent angle'),
    ('angles',16,'Two angular directions on the torus'),
    ('shape',12,'Change B: circle to deformed meridian'),
    ('orbit',18,'A closed path driven by h(S)'),
    ('cut',10,'Reveal the meridian sections'),
    ('end',7,'What has been established'),
]


def frame(kind,t):
    theta=np.linspace(0,2*math.pi,600)
    if kind=='intro':
        im=base('Exact returns and a torus','Part Three: the periodic-radius model and its explicit two-angle lift, from the companion note.')
        torus_view(im,az=.3+.25*t,meridian=-.8,parallel=1)
        notes(im,'FROM FRAME TO SURFACE',[
            'A closed cycle for B > 0',
            'Two independent angles: u and v',
            'Author: Shaimaa Said Soltan',
            'Companion note: Sections 13–17'])
        bottom(im,'ρ(u) = r₀ exp(B sin u)    |    r₀ = exp(π)','Formula-generated animation. The torus is an explicit construction, not inferred from a silhouette.')
        return im
    if kind=='spiral':
        q=4*math.pi*travel(t)
        im=base('A revolution can change the radius','Compare the original x-axis circle with an off-axis point in the growing-radius model.')
        _,d,mp,line,dot,ring,finish=plot(im,(-4.5,4.5,-4.5,4.5),'CENTERED DISPLACEMENTS / r₀')
        line(np.exp(-1j*theta),'#57aaa3',2)
        ts=np.linspace(0,q,700);z=np.exp(ts/9)*np.exp(-1j*ts)
        line(z,'#c08042',3);dot(np.exp(-1j*q),'#57aaa3');dot(z[-1]);ring(1)
        finish()
        notes(im,'ORIGINAL COMPLEX MAP',[
            'A = 9; compare B = 0 and B = 1',
            'Angle: −q, with q = 9h(S)',
            'Off-axis radius: r₀ exp(h)',
            'One full turn multiplies this radius by exp(2π/9) ≈ 2.010.'])
        bottom(im,f'q / (2π) = {q/(2*math.pi):.2f} turns    |    off-axis radius / r₀ = {math.exp(q/9):.3f}',
               'Shared angular cycles do not imply return to the same physical position.')
        return im
    if kind in ('periodic','logphase'):
        q=(4 if kind=='periodic' else 2)*math.pi*travel(t);b=1
        z=np.exp(b*np.sin(theta))*np.exp(-1j*theta)
        moving=np.exp(b*math.sin(q))*np.exp(-1j*q)
        im=base('Make the radius repeat with the angle' if kind=='periodic' else 'The slider S is not the rotation angle',
                'The revised amplitude is periodic in the same angular variable as the rotation.')
        _,d,mp,line,dot,ring,finish=plot(im,(-2.5,3.5,-3.2,2),'CENTERED DISPLACEMENT / r₀ — B = 1')
        line(z,'#b5a5d4',2)
        qs=np.linspace(0,q,700);line(np.exp(np.sin(qs))*np.exp(-1j*qs),'#a268bd',3)
        ring(1,'#b57435',10);dot(moving);line([0,moving],'#8d9a9f',1);dot(0,'#334958',3)
        finish();s=phase_s(q/9)
        if kind=='periodic':
            notes(im,'REVISED EXACT-RETURN MODEL',[
                'Radius: r₀ exp(B sin q)',
                'Rotation: exp(−iq)',
                'q increases by 2π: both factors return.',
                'The centre stays fixed.'])
        else:
            notes(im,'THE SAVED DEFINITIONS',[
                'h(S) = S ln(S) / π',
                'q = 9h(S)',
                f'S = {s:.9f}',
                'First return: S ≈ 2.448855272, where q = 2π.'])
        dist=abs(moving-1)*R0
        if t>.84:dist=0
        bottom(im,f'q / (2π) = {q/(2*math.pi):.2f}    |    radius / r₀ = {math.exp(math.sin(q)):.3f}    |    distance from start = {dist:.6f}',
               'The point returns without a scale-normalized substitute. The radial law itself has been revised.')
        return im
    if kind=='column':
        q=2*math.pi*travel(t)
        im=base('One column, shared angular motion','Fix A = 9. Different heights have their own centres and periodic radii, but the same phase.')
        _,d,mp,line,dot,ring,finish=plot(im,(-2,4.3,-3.1,2.1),'PHYSICAL POSITIONS / r₀ — FIXED A = 9')
        for b,col in [(0,'#348f91'),(.5,'#b08442'),(1,'#9662b0')]:
            c=math.e*(9+1j*b)/R0
            z=c+np.exp(b*np.sin(theta))*np.exp(-1j*theta)
            line(z,col,1);moving=c+math.exp(b*math.sin(q))*np.exp(-1j*q)
            line([c,moving],col,1);dot(moving,col,5);ring(c+1,col,7)
        finish()
        notes(im,'FIXED COLUMN A',[
            'Frame centre: e(A + iB)',
            'Same angle: −Ah(S)',
            'Shown: B = 0, 0.5 and 1',
            'After each full angular turn, every point in this column returns.'])
        bottom(im,f'q = Ah(S)    |    q / (2π) = {q/(2*math.pi):.2f}',
               'Different real A values generally have different return times; a global continuous-grid return is not implied.')
        return im
    if kind=='meridian':
        b=.55;prog=travel(t);u=2*math.pi*prog;major=2.6
        im=base('Choose a closed meridian','Reflect the clockwise planar cycle to choose the counterclockwise orientation used in Section 17.')
        _,d,mp,line,dot,ring,finish=plot(im,(-.5,5,-2.1,2.1),'MERIDIAN PLANE / r₀')
        rho=np.exp(b*np.sin(theta));z=major+rho*np.exp(1j*theta)
        line(z,'#a88ac6',2)
        v=major+math.exp(b*math.sin(u))*np.exp(1j*u)
        line([major,v],'#c48242',2);dot(v);dot(major,'#334958',3)
        x0,_=mp(0);d.line((x0,0,x0,419),fill='#4d858f',width=3)
        finish()
        notes(im,'A SIMPLE CLOSED MERIDIAN',[
            'ρ(u) = r₀ exp(B sin u)',
            'B = 0.55; Rₘ / r₀ = 2.6',
            'ρ(u) is always positive.',
            'Rₘ > r₀ exp(|B|) keeps the meridian away from the revolution axis.'])
        bottom(im,'Meridian: (Rₘ + ρ(u) cos u, ρ(u) sin u)',
               'The chosen meridian is smooth and closes with matching derivatives at u = 0 and u = 2π.')
        return im
    if kind=='revolve':
        v=2*math.pi*travel(t)
        im=base('Add the second independent angle','Revolve the entire closed meridian around the vertical axis. This constructs the surface.')
        torus_view(im,sweep=max(v,.001),az=.3,elev=.85,meridian=v)
        notes(im,'SECTION 17: TWO-ANGLE LIFT',[
            'X = (Rₘ + ρ cos u) cos v',
            'Y = (Rₘ + ρ cos u) sin v',
            'Z = ρ sin u',
            'Both u and v range over a complete turn.'])
        bottom(im,f'Revolution sweep v / (2π) = {v/(2*math.pi):.2f}',
               'One closed curve supplies the meridian. A second independent angle supplies the torus surface.')
        return im
    if kind=='angles':
        f=travel(t)
        if f<.5:u=4*math.pi*f;v=.5;motion='Move around the meridian: vary u.'
        else:u=math.pi/2;v=.5+4*math.pi*(f-.5);motion='Move around the revolution axis: vary v.'
        im=base('Two angular directions on the torus',motion)
        torus_view(im,az=-.9+.15*t,meridian=v,parallel=u,point=(u,v))
        notes(im,'INDEPENDENT ANGULAR COORDINATES',[
            'Orange: meridian at fixed v',
            'Teal: parallel at fixed u',
            'Gold point: their intersection',
            'Each angular seam joins exactly modulo 2π.'])
        bottom(im,f'u = {u:.3f} rad    |    v = {v:.3f} rad',
               'GeoGebra controls u₀ and v₀ move these two curves and their intersection independently.')
        return im
    if kind=='shape':
        b=.55*math.cos(2*math.pi*travel(t));gap=2.6-math.exp(.55)
        major=math.exp(abs(b))+gap
        im=base('Change B: circle to deformed meridian','The tube shape changes while a positive radius gap keeps the surface an embedded torus.')
        torus_view(im,b=b,major=major,az=.3+.3*t,meridian=-.8,parallel=1.1)
        notes(im,'GEOGEBRA SHAPE CONTROLS',[
            f'B = {b:+.3f}',
            'B = 0: standard circular tube',
            'B ≠ 0: periodic-radius meridian',
            'Rₘ = r₀ [exp(|B|) + g], with g > 0.'])
        bottom(im,f'Rₘ / r₀ = {major:.3f}    |    max ρ / r₀ = {math.exp(abs(b)):.3f}    |    gap / r₀ = {gap:.3f}',
               'The major radius adapts to preserve the sufficient condition Rₘ > max ρ.')
        return im
    if kind=='orbit':
        hp=2*math.pi*travel(t);s=phase_s(hp);u,v=9*hp,hp
        im=base('A closed path driven by h(S)','The blue GeoGebra point uses U = 9h(S), V = h(S), on the fixed Section 17 surface.')
        torus_view(im,az=-.6+.2*t,meridian=-.8,parallel=1.1,point=(u,v),path=True)
        pp=torus_xyz(np.array(u),np.array(v));p0=torus_xyz(np.array(0.),np.array(0.))
        dist=float(np.linalg.norm(pp-p0))*R0
        if t>.84:dist=0
        notes(im,'LINK TO THE LOGARITHMIC SLIDER',[
            f'S = {s:.9f}',
            f'h(S) / (2π) = {hp/(2*math.pi):.2f}',
            'U = 9h(S), V = h(S)',
            'At h = 2π both angles reset modulo 2π.'])
        bottom(im,f'First common return: S ≈ 8.988796730    |    distance from start = {dist:.6f}',
               'At the return, the point has completed 9 meridian turns and 1 revolution turn.')
        return im
    if kind=='cut':
        im=base('Reveal the meridian sections','Remove half of the surface to expose the two boundary meridians of the cut.')
        torus_view(im,az=.1+.45*t,elev=.65,cut=True)
        notes(im,'A TORUS WITH A SHAPED TUBE',[
            'The boundary meridians are closed curves.',
            'They are circles when B = 0.',
            'For B ≠ 0 their radius varies with u.',
            'This view cuts the surface; it is not a filled solid section.'])
        bottom(im,'Circular phase + periodic radius + independent revolution angle',
               'A cut section, a projection, and a moving trajectory are different geometric objects.')
        return im
    im=base('What has been established','Exact returns and a torus construction, with their scopes stated explicitly.')
    torus_view(im,az=.3+.25*t,meridian=-.8,parallel=1.1)
    notes(im,'RESULTS AND CREDITS',[
        'Fixed A: all heights share exact returns in the revised model.',
        'Arbitrary real A: no common nonzero phase period for the entire grid.',
        'Author: Shaimaa Said Soltan',
        'AI assistance: OpenAI ChatGPT (Codex)'])
    bottom(im,'Companion note: Unfolding and Torus Geometry, Sections 13–17',
           'GeoGebra: geogebra_exact_return_B_positive.ggb  |  geogebra_section17_torus_3D.ggb')
    return im


def check():
    for b in (0,.55,1,2):
        for q in (0,.7,2.3):
            z=math.exp(math.pi+b*math.sin(q))*np.exp(-1j*q)
            z2=math.exp(math.pi+b*math.sin(q+2*math.pi))*np.exp(-1j*(q+2*math.pi))
            assert abs(z-z2)<1e-10
    for u in (0,.4,2.8):
        for v in (0,.8,4):
            p=torus_xyz(np.array(u),np.array(v))
            assert np.max(abs(p-torus_xyz(np.array(u+2*math.pi),np.array(v))))<1e-12
            assert np.max(abs(p-torus_xyz(np.array(u),np.array(v+2*math.pi))))<1e-12
    for hp in (0,2*math.pi/9,2*math.pi):
        s=phase_s(hp);assert abs(s*math.log(s)/math.pi-hp)<1e-10
    assert 2.6>math.exp(.55)
    print('PASS: periodic-radius returns, two torus seams, phase-to-S inversion, positive radius gap.',flush=True)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--preview',action='store_true');parser.add_argument('--check',action='store_true')
    args=parser.parse_args();check()
    if args.check:return
    timeline=[];start=0
    for key,seconds,title in CHAPTERS:
        timeline.append(f'{start//60:02d}:{start%60:02d}  {title}');start+=seconds
    (OUT.parent/'part-3-chapters.txt').write_text('\n'.join(timeline)+'\n',encoding='utf-8')
    if args.preview:
        for key,_,_ in CHAPTERS:
            frame(key,.63).save(TMP/f'preview-{key}.jpg',quality=94)
        frame('intro',.4).save(OUT.parent/'part-3-exact-return-torus-preview.jpg',quality=95)
        print('Saved chapter previews.',flush=True);return
    ff=imageio_ffmpeg.get_ffmpeg_exe()
    logfile=(TMP/'encoder.log').open('w')
    proc=subprocess.Popen([ff,'-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}',
        '-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20',
        '-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE,stderr=logfile)
    total=sum(s for _,s,_ in CHAPTERS)*FPS;done=0
    try:
        for key,seconds,title in CHAPTERS:
            count=seconds*FPS
            for f in range(count):
                im=frame(key,f/(count-1));done+=1
                d=ImageDraw.Draw(im);d.rectangle((0,H-3,int(W*done/total),H),fill=TEAL)
                proc.stdin.write(im.tobytes())
            print(f'{done}/{total} frames: {title}',flush=True)
        proc.stdin.close();code=proc.wait();logfile.close()
        if code:raise RuntimeError(f'FFmpeg failed: see {TMP}/encoder.log')
    except BaseException:
        proc.kill();raise
    print(f'Saved {OUT} ({OUT.stat().st_size:,} bytes).',flush=True)


if __name__=='__main__':main()
