"""Add full-page views and readable overlapping details to the Part 2 video."""
from pathlib import Path
import subprocess,sys
import fitz
from PIL import Image,ImageDraw,ImageFont
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tmp/video-deps'))
import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
TMP=ROOT/'tmp/paper-appendix';TMP.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'videos'
W,H=1920,1080
F=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
def run(args):
    p=subprocess.run([FF,'-hide_banner','-loglevel','error','-y',*map(str,args)],capture_output=True,text=True)
    if p.returncode:raise RuntimeError(p.stderr)
doc=fitz.open(ROOT/'papers/Unfolding_Technique_Manuscript.pdf')
cards=[]
for page_number in range(22,34):
    page=doc[page_number-1]
    views=[('Full page',page.rect,4),('Upper section',fitz.Rect(36,58,600,410),6),('Lower section',fitz.Rect(36,389,600,755),6)]
    for section,clip,duration in views:
        pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,alpha=False)
        paper=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        paper.thumbnail((W-110,H-140),Image.Resampling.LANCZOS)
        im=Image.new('RGB',(W,H),'#10191e');d=ImageDraw.Draw(im)
        d.text((40,20),f'PAPER / PAGE {page_number}',font=F(27),fill='#65ded0')
        label=section+'  |  Pause to read';box=d.textbbox((0,0),label,font=F(24))
        d.text((W-40-box[2],23),label,font=F(24),fill='#c0d1d8')
        im.paste(paper,((W-paper.width)//2,75+(H-140-paper.height)//2))
        d.text((40,H-40),'Unfolding Technique for a Manifold in complex plane  |  Shaimaa Said Soltan',font=F(20),fill='#b2c4cc')
        name=f'page-{page_number:02}-{section.lower().replace(" ","-")}.png';path=TMP/name;im.save(path)
        cards.append((path,duration))
    print(f'Prepared readable views of page {page_number}',flush=True)
title=Image.new('RGB',(W,H),'#10191e');d=ImageDraw.Draw(title)
d.text((100,330),'Paper pages 22-33',font=F(72),fill='#edf4f5')
d.text((104,445),'Full pages and enlarged details',font=F(38),fill='#65ded0')
d.text((104,515),'Pause the video to read any formula or handwritten construction.',font=F(28),fill='#c1d3d9')
title.save(TMP/'title.png');cards.insert(0,(TMP/'title.png',3))
manifest=TMP/'images.txt'
manifest.write_text(''.join(f"file '{p.as_posix()}'\nduration {duration}\n" for p,duration in cards)+f"file '{cards[-1][0].as_posix()}'\n",encoding='utf-8')
print('Encoding 1080p paper appendix...',flush=True)
run(['-f','concat','-safe','0','-i',manifest,'-vf','fps=24','-t',sum(d for _,d in cards),'-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',TMP/'appendix.mp4'])
print('Preparing Part 2 for the 1080p appendix...',flush=True)
run(['-i',OUT/'earlier-edits/unfolding-part-2-pages-22-33-donut-cutaway.mp4','-vf','scale=1920:1080:flags=lanczos','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p',TMP/'part2-1080.mp4'])
def join(paths,dest):
    listing=TMP/'join.txt';listing.write_text(''.join(f"file '{p.as_posix()}'\n" for p in paths),encoding='utf-8')
    run(['-f','concat','-safe','0','-i',listing,'-c','copy','-movflags','+faststart',dest])
part2=OUT/'unfolding-part-2-with-paper-pages-22-33.mp4'
join([TMP/'part2-1080.mp4',TMP/'appendix.mp4'],part2)
print(f'Saved {part2}',flush=True)
join([OUT/'unfolding-transformations-01-22.mp4',OUT/'earlier-edits/unfolding-part-2-pages-22-33-donut-cutaway.mp4'],OUT/'earlier-edits/unfolding-complete-pages-1-33.mp4')
print('Updating the combined video...',flush=True)
run(['-i',OUT/'unfolding-transformations-01-22.mp4','-vf','scale=1920:1080:flags=lanczos','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p',TMP/'part1-1080.mp4'])
complete=OUT/'unfolding-complete-with-paper-pages.mp4'
join([TMP/'part1-1080.mp4',TMP/'part2-1080.mp4',TMP/'appendix.mp4'],complete)
print(f'Saved {complete}',flush=True)
