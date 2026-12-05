"""Part 2: the paper's planar map, its capsule envelope, and a torus cutaway."""
import sys,math,textwrap,subprocess
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tmp/video-deps'))
import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe();W,H,FPS=1280,720,24
R=10*math.e;r=math.exp(math.e)
OUT=ROOT/'videos/earlier-edits/unfolding-part-2-pages-22-33-donut-cutaway.mp4'
TMP=ROOT/'tmp/part2';TMP.mkdir(exist_ok=True,parents=True)
FONT={n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n) for n in [12,13,14,15,16,18,20,24,28,32,38,48]}
POLYGON_CACHE={}
BG='#10191e';TEAL='#65ded0';PURPLE='#b09afb';INK='#e9f2f3';MUTED='#abc0ca'
def text(d,xy,t,size=16,fill=INK):d.text(xy,t,font=FONT[size],fill=fill)
def wrap(d,xy,t,width=76,size=16,fill=MUTED,maxlines=4):
    for j,line in enumerate(textwrap.wrap(t,width)[:maxlines]):text(d,(xy[0],xy[1]+j*(size+6)),line,size,fill)
def smooth(t):t=np.clip(t,0,1);return t*t*(3-2*t)
def cmap(x,S):return -math.e*x+r*np.exp(-1j*S*x)
def projection(points,azimuth,elevation):
    a,b=azimuth,elevation
    x=points[...,0]*math.cos(a)-points[...,1]*math.sin(a)
    y=points[...,0]*math.sin(a)+points[...,1]*math.cos(a)
    z=points[...,2]
    return np.stack([x,z*math.cos(b)-y*math.sin(b),y*math.cos(b)+z*math.sin(b)],axis=-1)
def torus(u,v):return np.stack([(R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v)],axis=-1)
def base(title,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    text(d,(30,18),'UNFOLDING LAB / PART TWO',16,TEAL)
    text(d,(30,50),title,32)
    wrap(d,(32,99),subtitle,width=123,size=15,maxlines=2)
    d.rounded_rectangle((28,152,772,626),radius=7,fill='#f7faf9')
    d.rounded_rectangle((791,152,1252,626),radius=7,fill='#19272e',outline='#35464d')
    return im

def draw_capsule(d,mapxy,fill=None,outline='#beaaf2',width=2):
    th=np.linspace(-math.pi/2,math.pi/2,100)
    z=np.concatenate([R+r*np.exp(1j*th),-R+r*np.exp(1j*(th+math.pi))])
    pts=[mapxy(q) for q in z]
    if fill:d.polygon(pts,fill=fill)
    if outline:d.line(pts+[pts[0]],fill=outline,width=width)

def planar(im,S,envelope=False):
    d=ImageDraw.Draw(im);cx,cy,scale=400,393,7.5
    mp=lambda z:(cx+float(np.real(z))*scale,cy-float(np.imag(z))*scale)
    for x in range(-45,46,5):
        X,Y=mp(x+1j*x)
        if 51<=X<=749:d.line((X,177,X,603),fill='#e4e9e6')
        if 177<=Y<=603:d.line((51,Y,749,Y),fill='#e4e9e6')
        if x%10==0:
            text(d,(X+2,397),str(x),12,'#789099')
            if -20<=x<=20:text(d,(404,Y-15),str(x),12,'#789099')
    d.line((49,cy,751,cy),fill='#8ca0a7');d.line((cx,178,cx,601),fill='#8ca0a7')
    text(d,(45,165),'FORMULA IN THE COMPLEX PLANE',13,'#456269')
    if envelope:draw_capsule(d,mp,fill='#ede7fb',outline='#b49adf')
    # All circles have radius exp(e); their centers lie on the real axis.
    if envelope:
        for c in [-R,R]:
            a,b=mp(c+r+1j*r),mp(c-r-1j*r);d.ellipse((b[0],a[1],a[0],b[1]),outline='#aa91d3',width=2)
    xs=np.linspace(-10,10,6000);qs=cmap(xs,S)
    d.line([mp(z) for z in qs],fill='#7763aa' if envelope else '#318d95',width=1)
    ns=np.arange(-10,11);qs=cmap(ns,S)
    for j,q in enumerate(qs):
        X,Y=mp(q);col=('#429f94','#c6814d','#a85f99','#5a81c4')[j%4]
        d.ellipse((X-3,Y-3,X+3,Y+3),fill=col,outline='white')
    # Moving point and its generating circle.
    return mp

def draw_torus(im,az=0,elev=.5,cut=0,section=False,phase=0,rect=(808,207,1238,575),bend=1):
    d=ImageDraw.Draw(im);x0,y0,x1,y1=rect;cx=(x0+x1)/2;cy=(y0+y1)/2;scale=min((x1-x0)/(2*(R+r)+8),(y1-y0)/(2*(R+r)+8))
    def pp(q):return [(cx+float(v[0])*scale,cy-float(v[1])*scale) for v in q]
    # Remove the front half for a true central cutaway, not just an overlay.
    us=np.linspace(0,2*math.pi,57);vs=np.linspace(0,2*math.pi,23)
    cachekey=(az,elev,cut,section,rect,bend)
    reusable=(az==.25 and elev==.45 and not cut and not section and bend==1)
    if reusable and cachekey in POLYGON_CACHE:
        polys=POLYGON_CACHE[cachekey]
    else:
        polys=[]
        for i in range(len(us)-1):
            u=(us[i]+us[i+1])/2
            if cut and math.sin(u)<-math.cos(cut*math.pi/2):continue
            for j in range(len(vs)-1):
                U=np.array([us[i],us[i+1],us[i+1],us[i]]);V=np.array([vs[j],vs[j],vs[j+1],vs[j+1]])
                P=torus(U,V)
                if bend<1:
                    # Bend a straight circular tube into a ring. At b=0 use the
                    # analytic straight-tube limit to avoid division by zero.
                    t=U-math.pi
                    b=max(bend,1e-5)
                    P=np.stack([(R/b+r*np.cos(V))*np.sin(b*t),R/b-(R/b+r*np.cos(V))*np.cos(b*t),r*np.sin(V)],axis=-1)
                Q=projection(P,az,elev);shade=.62+.18*math.cos((vs[j]+vs[j+1])/2-.7)+.15*math.sin(u)
                col=tuple(int(np.clip(v*shade,0,255)) for v in (153,123,227))
                polys.append((float(Q[:,2].mean()),pp(Q),col))
        if reusable:POLYGON_CACHE[cachekey]=polys
    for _,pts,col in sorted(polys,key=lambda p:p[0],reverse=True):d.polygon(pts,fill=col,outline=tuple(max(0,v-16) for v in col))
    if section:
        # y=0 intersects the solid torus in two radius-r disks, centers +/-R.
        for c in [-R,R]:
            v=np.linspace(0,2*math.pi,120);P=np.stack([c+r*np.cos(v),np.zeros_like(v),r*np.sin(v)],axis=-1)
            pts=pp(projection(P,az,elev));d.polygon(pts,fill='#c5b3e8');d.line(pts+[pts[0]],fill='#eee2ff',width=2)
    # Highlight one meridian ring and a point on it as a visual guide.
    if bend>=1 and not section:
        v=np.linspace(0,2*math.pi,100);u=np.full_like(v,phase);Q=projection(torus(u,v),az,elev);d.line(pp(Q),fill='#85ead4',width=2)

SCENES=[
 (22,'The first fold',.1,.5,8,'Increase S from 0.1 to 0.5. The circular term begins to turn around a moving center.'),
 (23,'Return to a shallow deformation',.5,.1,6,'Compare the same map at S = 0.1. The radius stays fixed; S controls the phase.'),
 (24,'Approach the first phase alignment',.1,6,9,'The real-input curve makes more turns. Colored dots mark integer inputs from -10 to 10.'),
 (25,'Near one complete turn per integer',6,6.285,8,'At S = 2 pi, integer inputs have the same exponential phase. The paper uses the nearby value 6.285.'),
 (26,'Beyond the first alignment',6.285,6.5,7,'Moving past 2 pi changes the sign of the small imaginary displacement of each fixed integer sample.'),
 (27,'The next reported comparison',6.5,12.285,8,'The manuscript labels S = 12.285. Exact integer phase repetition occurs at 4 pi, about 12.566.'),
 (27,'Toward the later reported flip',12.285,25.1,8,'Follow the paper to S = 25.1. The centers remain on the real axis while the circular phase advances.'),
 (28,'A dense folded band',25.1,25.3,8,'The curve increasingly occupies the capsule-shaped envelope visible in the manuscript.'),
 (29,'Seed 12.5: divide by six',25.3,12.5/6,6,'First seed example: S = 12.5 / 6 = 2.083333. This is a selected parameter, not an exact period.'),
 (29,'Seed 12.5: divide by two',12.5/6,12.5/2,6,'Second example: S = 12.5 / 2 = 6.25. Compare this near-alignment with 2 pi.'),
 (30,'Seed examples: thirds and quarters',12.5/3,12.5/4,8,'Move between S = 12.5 / 3 = 4.166667 and S = 12.5 / 4 = 3.125.'),
 (31,'Seed examples: fifths and eighths',12.5/5,12.5/8,8,'Move between S = 2.5 and S = 1.5625. The dots reorganize as their phases change.'),
 (32,'Seed examples: tenths and twelfths',12.5/10,12.5/12,8,'Move between S = 1.25 and S = 1.041667, preserving the same generating-circle radius.'),
 (33,'The capsule silhouette',12.5/12,87.5,12,'Reach the S = 87.5 example in your reference. Compare its envelope with a donut viewed edge-on.')
]

def check():
    assert abs(r-15.1542622415)<1e-8
    ns=np.arange(-10,11)
    assert np.max(np.abs(cmap(ns,2*math.pi).imag))<1e-11
    assert np.max(np.abs(np.abs(cmap(ns,6.5)+math.e*ns)-r))<1e-10
    # Torus section circles satisfy the standard implicit torus equation.
    v=np.linspace(0,2*math.pi,100)
    for c in [-R,R]:
        x=c+r*np.cos(v);z=r*np.sin(v)
        assert np.max(np.abs((np.abs(x)-R)**2+z*z-r*r))<1e-10
    print('PASS: generating circle, integer phase period, and torus central section.',flush=True)

def main():
    check()
    import fitz
    manuscript=fitz.open(ROOT/'papers/Unfolding_Technique_Manuscript.pdf')
    for page in range(22,34):
        path=TMP/f'page-{page:02}.png'
        if not path.exists():manuscript[page-1].get_pixmap(matrix=fitz.Matrix(1.8,1.8)).save(str(path))
    proc=subprocess.Popen([FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE,stderr=(TMP/'encoder.log').open('w'))
    def emit(im):proc.stdin.write(im.tobytes())
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    text(d,(70,100),'UNFOLDING LAB / PART TWO',20,TEAL)
    text(d,(70,220),'From a folded plane',48);text(d,(70,285),'to a donut cut section',48)
    wrap(d,(73,380),'Pages 22-33: the formula-driven curve, its circular envelope, and a three-dimensional geometric interpretation.',width=85,size=20)
    text(d,(73,620),'Based on the manuscript by Shaimaa Said Soltan',16,MUTED)
    for _ in range(4*FPS):emit(im)
    # Explain the moving-circle construction before the page sequence.
    for f in range(8*FPS):
        t=f/(8*FPS);S=.5;im=base('A circle carried along a line','w(x, S) = -e x + exp(e - i x S), with real x in [-10, 10].')
        mp=planar(im,S,True);d=ImageDraw.Draw(im);x=-10+20*t;c=-math.e*x;q=cmap(x,S)
        cc=mp(c);qq=mp(q);d.line((cc,qq),fill='#d29244',width=3);d.ellipse((cc[0]-4,cc[1]-4,cc[0]+4,cc[1]+4),fill='#263e53');d.ellipse((qq[0]-5,qq[1]-5,qq[0]+5,qq[1]+5),fill='#e5a74d')
        wrap(d,(815,180),'Center: -e x\nRadius: exp(e) = 15.154\nPhase: -S x',width=40,size=20,maxlines=6)
        wrap(d,(815,345),'S changes the phase. It does not change the radius of the generating circle.',width=41,size=18)
        wrap(d,(815,490),'The shaded envelope includes all phases and all centers on the finite interval.',width=43,size=16)
        text(d,(32,652),f'x = {x:.2f}    |    center = {c:.2f}    |    S = {S:.3f}',18,TEAL);emit(im)
    previews=[]
    for j,(page,title,a,b,seconds,caption) in enumerate(SCENES):
        ref=Image.open(TMP/f'page-{page:02}.png').convert('RGB');ref.thumbnail((178,145))
        for f in range(seconds*FPS):
            t=f/(seconds*FPS-1);S=a+(b-a)*smooth(min(t/.72,1));im=base(title,caption);mp=planar(im,S,j>=7)
            d=ImageDraw.Draw(im);text(d,(812,170),'DONUT / GEOMETRIC INTERPRETATION',13,PURPLE)
            elev=.45*(1-t) if page==33 else .45
            draw_torus(im,az=.25,elev=elev,phase=S% (2*math.pi),rect=(813,210,1234,437))
            text(d,(815,437),'Same outer silhouette when viewed edge-on',13,MUTED)
            im.paste(ref,(821,467));wrap(d,(1020,475),f'PDF page {page}. The 3D torus illustrates the envelope; it is not uniquely derived from the planar map.',width=24,size=14,maxlines=7)
            text(d,(32,649),'w = -e x + exp(e - i x S)',20);text(d,(550,649),f'S = {S:.6f}',20,TEAL)
            text(d,(32,682),'Colored dots: integer inputs.  Teal/purple curve: continuous real input.  Donut: illustrative geometry.',13,MUTED)
            d.rectangle((0,716,int(W*(j+t)/len(SCENES)),720),fill=TEAL)
            if f==int(seconds*FPS*.85):
                im.save(TMP/f'scene-{j+1:02}.jpg',quality=90);previews.append(im.copy())
            emit(im)
        print(f'Rendered PDF {page}: {title}',flush=True)
    # Turn the edge-on silhouette toward the viewer, then cut the torus.
    for f in range(18*FPS):
        t=f/(18*FPS-1);im=base('Reveal the donut and its central cut','The full projection makes the capsule silhouette. A central plane intersects the solid torus in two circular disks.')
        planar(im,87.5,True)
        if t<.42:elev=float(smooth(t/.42))*.72;cut=0;section=False
        else:elev=.72;cut=float(smooth((t-.42)/.3));section=t>.72
        draw_torus(im,az=0,elev=elev,cut=cut,section=section,rect=(806,177,1240,555))
        d=ImageDraw.Draw(im);text(d,(815,170),'3D TORUS: ROTATE, THEN CUT',13,PURPLE)
        wrap(d,(815,558),'Highlighted disks: the central cut section. The removed half reveals the interior.',width=46,size=14,maxlines=3)
        text(d,(32,650),'Major radius R = 10e = 27.183    |    Tube radius r = exp(e) = 15.154',18,TEAL)
        text(d,(32,683),'A shared projection envelope explains the visual comparison; it does not identify the plane curve with a torus surface.',13,MUTED)
        if f==17*FPS:im.save(TMP/'cutaway.jpg',quality=94);previews.append(im.copy())
        emit(im)
    # End on the supplied reference image beside the cutaway.
    user=Image.open(ROOT/'assets/donut-reference.png').convert('RGB');user.thumbnail((720,440))
    im=base('Your reference: the edge-on envelope','From the manuscript’s folded band to a geometric view of a donut and its cut section.')
    im.paste(user,(40+(720-user.width)//2,170+(440-user.height)//2));draw_torus(im,az=0,elev=.7,cut=1,section=True,rect=(810,180,1235,580));d=ImageDraw.Draw(im)
    text(d,(813,171),'DONUT CUTAWAY',14,PURPLE);text(d,(32,653),'S = 12.5 x 7 = 87.5',20,TEAL)
    text(d,(32,686),'The source caption is retained in the image. Numerically, 87.5 is an integer plus 0.5.',13,MUTED)
    for _ in range(6*FPS):emit(im)
    im.save(ROOT/'assets/part-2-donut-cutaway-preview.jpg',quality=94)
    proc.stdin.close();rc=proc.wait()
    if rc:raise RuntimeError(f'FFmpeg failed ({rc}); see {TMP / "encoder.log"}')
    print(f'Saved {OUT} ({OUT.stat().st_size:,} bytes)',flush=True)
if __name__=='__main__':
    if '--check' in sys.argv:check()
    else:main()
