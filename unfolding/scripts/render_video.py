"""Render the site's 22 complex-plane maps to a standalone H.264 video."""
from pathlib import Path
import json, math, subprocess, textwrap, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding='utf-8')

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tmp/video-deps'))
import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
STEPS=json.loads((ROOT/'assets/steps.json').read_text(encoding='utf-8'))
(ROOT/'tmp/video').mkdir(parents=True,exist_ok=True)
OUT=ROOT/'videos/unfolding-transformations-01-22.mp4'
W,H,FPS=1280,720,24
font=lambda n,b=False:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf' if b else 'C:/Windows/Fonts/segoeui.ttf',n)
F={n:font(n) for n in [13,14,15,16,18,20,24,28,34,42,52]}
BG='#10191e';TEAL='#65ded0';MUTED='#b2c4cc'
def lines(d,text,xy,width=54,size=16,fill=MUTED,maxlines=6):
    y=xy[1]
    for line in textwrap.wrap(text,width)[:maxlines]:
        d.text((xy[0],y),line,font=F[size],fill=fill);y+=size+7
    return y

def transform(z,s,p):
    k=s['kind']
    if k=='rotate':return z*np.exp(1j*p['theta'])
    if k=='basis':return z.real*(math.cos(p['theta'])+1j*math.sin(p['theta']))+z.imag*(math.sin(p['theta'])+1j*math.cos(p['theta']))
    if k=='scale':return z*math.exp(p['t'])
    if k=='scaledRotate':return z*p['a']*1j
    if k=='linear':return z*math.e*p['A']
    if k=='fold':return math.e*z+np.exp(1j*z*p['S'])
    if k=='reciprocal':return z*np.exp((1-p['r'])*1j*z*math.log(p['A']))
    return p.get('c',1)*(p.get('B',0)+np.exp((p.get('h',0)+1j*p.get('k',1)*z)*(math.log(p['A'])+1j*p.get('arg',0))))

def formula(s):
    return {'rotate':'w = exp(i theta) x','basis':'w = u(cos theta + i sin theta)\n    + v(sin theta + i cos theta)','scale':'w = exp(t) x','scaledRotate':'w = a i x','linear':'w = e A x','fold':'w = e x + exp(i x S)','reciprocal':'w = x exp((1-r) i x ln A)'}.get(s['kind'],'w = c [B + exp((h + i k x) Log A)]')

def demo(s,i):
    # Show a parameter excursion, then return to the manuscript preset.
    if i==0:return 'theta',math.pi
    if i in [1,2]:return 'theta',math.pi/2
    if i==3:return 'theta',2*math.pi
    if i==4:return 't',1.8
    if i==5:return 'a',1
    if i==6:return 'A',math.pi
    if i==7:return 'r',0
    if i in [8,9,17,18]:return 'B',2
    if i==10:return 'c',1
    if i==11:return 'A',math.e
    if i==12:return 'k',1
    if i in [13,14,15]:return 'h',0
    if i==16:return 'h',1.5
    if i==19:return 'A',-1/math.e
    return 'S',1 if i==20 else 1.6

def still(title,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.text((76,70),'UNFOLDING LAB',font=F[20],fill=TEAL)
    y=220
    for line in title.split('\n'):d.text((76,y),line,font=F[52],fill='#f0f5f5');y+=68
    lines(d,subtitle,(80,y+30),width=78,size=20,maxlines=4)
    d.line((80,620,1200,620),fill='#365057',width=1)
    d.text((80,646),'Shaimaa Said Soltan  |  Transformations 1-22',font=F[16],fill=MUTED)
    return im

samples=np.linspace(-3,3,300)
grid=[(samples+1j*j,'#258c8d') for j in range(-3,4)]+[(j+1j*samples,'#c57557') for j in range(-3,4)]
cards=[]
for i,s in enumerate(STEPS):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.text((32,20),'UNFOLDING LAB',font=F[18],fill=TEAL)
    d.text((1010,22),f'TRANSFORMATION {i+1:02d} / 22',font=F[15],fill=MUTED)
    d.text((32,59),s['title'],font=F[34],fill='#f0f5f5')
    lines(d,s['desc'],(34,109),width=100,size=16,maxlines=2)
    d.rounded_rectangle((896,166,1250,673),radius=8,fill='#19282e',outline='#35464e')
    d.text((918,183),'IMPLEMENTED FORMULA',font=F[13],fill=TEAL)
    y=215
    for f in formula(s).split('\n'):
        y=lines(d,f,(918,y),width=36,size=16,fill='#f0f5f5',maxlines=3)+5
    d.text((918,y+8),'x = u + iv',font=F[14],fill=MUTED)
    d.text((918,378),'PAPER REFERENCE',font=F[13],fill=TEAL)
    ref=Image.open(ROOT/f"html/assets/page-{s['pages'][0]:02d}.png").convert('RGB');ref.thumbnail((310,188))
    im.paste(ref,(918+(310-ref.width)//2,405))
    d.text((918,603),'PDF '+', '.join(str(p) for p in s['pages']),font=F[13],fill=MUTED)
    lines(d,'Interpretation note in site' if s.get('note') else 'Original manuscript construction',(918,630),width=42,size=13,maxlines=2)
    d.text((34,686),'Teal: real-direction grid   |   Coral: imaginary-direction grid   |   Dot: image of x = 1',font=F[13],fill=MUTED)
    cards.append(im)

proc=subprocess.Popen([FF,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT)],stdin=subprocess.PIPE,stderr=(ROOT/'tmp/video/encoder.log').open('w'))
def write(im):proc.stdin.write(im.tobytes())
for _ in range(FPS*4):write(still('Unfolding in the\ncomplex plane','An animated exploration of steps 1-22. First the grid transforms; then a parameter changes. Maps follow the interpretations stated in the companion site.'))
preview=[]
for i,s in enumerate(STEPS):
    p0={p['key']:p['value'] for p in s['params']};key,target=demo(s,i)
    radius=15 if i in [14,15] else 10 if i>=20 else 5
    unit=470/(2*radius)
    for frame in range(FPS*8):
        seconds=frame/FPS;p=dict(p0)
        if seconds<3:
            t=seconds/3;blend=t*t*(3-2*t);stage='BUILD THE TRANSFORMATION'
        else:
            blend=1;t=min(1,(seconds-3)/5);p[key]=p0[key]+(target-p0[key])*math.sin(math.pi*t)**2;stage=f'CHANGE PARAMETER: {key}'
        im=cards[i].copy();d=ImageDraw.Draw(im)
        plot=Image.new('RGB',(830,505),'#f7faf9');pd=ImageDraw.Draw(plot)
        def pixel(z):return (415+z.real*unit,252-z.imag*unit)
        for j in range(-40,41):
            col='#8ca2a2' if j==0 else '#e0e7e5';X,Y=pixel(complex(j,j));pd.line((X,0,X,505),fill=col);pd.line((0,Y,830,Y),fill=col)
            if j and j% (2 if radius>=10 else 1)==0:
                if 10<X<805:pd.text((X+2,255),str(j),font=F[13],fill='#7a9094')
                if 10<Y<480:pd.text((420,Y-16),str(j),font=F[13],fill='#7a9094')
        for z,color in grid:
            q=z+(transform(z,s,p)-z)*blend
            pts=np.column_stack((415+q.real*unit,252-q.imag*unit))
            chain=[]
            for X,Y in pts:
                valid=math.isfinite(X+Y) and abs(X)<20000 and abs(Y)<20000
                if valid and (not chain or math.hypot(X-chain[-1][0],Y-chain[-1][1])<800):chain.append((float(X),float(Y)))
                else:
                    if len(chain)>1:pd.line(chain,fill=color,width=2)
                    chain=[(float(X),float(Y))] if valid else []
            if len(chain)>1:pd.line(chain,fill=color,width=2)
        q=1+(transform(np.array(1+0j),s,p)-1)*blend;X,Y=pixel(q)
        if abs(X)<10000 and abs(Y)<10000:pd.ellipse((X-5,Y-5,X+5,Y+5),fill='#192e47',outline='white',width=2)
        pd.text((12,10),'Im(w)',font=F[14],fill='#47616a');pd.text((775,475),'Re(w)',font=F[14],fill='#47616a')
        im.paste(plot,(34,166));d=ImageDraw.Draw(im)
        d.rectangle((34,648,864,671),fill='#18343b');d.text((45,650),stage,font=F[13],fill=TEAL)
        label='   '.join(f'{k} = {v:.3f}' for k,v in p.items())
        lines(d,label,(918,305),width=34,size=14,fill=TEAL,maxlines=3)
        d.rectangle((0,H-4,int(W*((i+frame/(FPS*8))/22)),H),fill=TEAL)
        if frame==FPS*5:
            path=ROOT/f'tmp/video/step-{i+1:02d}.jpg';im.save(path,quality=92);preview.append(im.copy())
        write(im)
    print(f'Rendered step {i+1}/22: {s["title"]}',flush=True)
for _ in range(FPS*3):write(still('Continue exploring.','Change every parameter in the companion HTML site. The source and interpretation notes explain formula differences. This video illustrates the implemented maps and does not validate the manuscript’s mathematical conclusions.'))
proc.stdin.close();code=proc.wait()
if code:raise SystemExit(f'Encoder failed: {code}; see tmp/video/encoder.log')
sheet=Image.new('RGB',(640*3,360*2),BG)
for j,k in enumerate([0,2,6,12,19,21]):
    t=preview[k];t.thumbnail((640,360));sheet.paste(t,((j%3)*640,(j//3)*360))
sheet.save(ROOT/'assets/video-preview.jpg',quality=90)
print(f'Saved {OUT} ({OUT.stat().st_size:,} bytes)',flush=True)
