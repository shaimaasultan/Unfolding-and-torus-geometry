"""Create an illustrated PDF companion note with explicit mathematical scope."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Image,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor,black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'tmp/torus-note';TMP.mkdir(parents=True,exist_ok=True)
OUT=ROOT/'pdf';OUT.mkdir(parents=True,exist_ok=True)
DEST=OUT/'Unfolding_and_Torus_Geometry.pdf'
R=10*math.e;r=math.exp(math.e)
plt.rcParams.update({'font.family':'serif','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})
teal='#267d80';purple='#8a6db3'
def save(fig,name):
    fig.savefig(TMP/name,dpi=240,bbox_inches='tight');plt.close(fig)
def cap(ax):
    th=np.linspace(-np.pi/2,np.pi/2,200)
    z=np.r_[R+r*np.exp(1j*th),-R+r*np.exp(1j*(th+np.pi))]
    ax.fill(z.real,z.imag,color='#eee6f7');ax.plot(np.r_[z.real,z.real[0]],np.r_[z.imag,z.imag[0]],color=purple)
    ax.set_aspect('equal');ax.set_xlim(-46,46);ax.set_ylim(-20,20);ax.set_xlabel('Real coordinate X');ax.set_ylabel('Imaginary coordinate Y');ax.grid(alpha=.17)

# Figure 1: expose the exact circle and its translating center.
fig,ax=plt.subplots(figsize=(7.6,2.8));t=np.linspace(-10,10,1800);S=.5;w=-math.e*t+r*np.exp(-1j*S*t)
ax.plot(w.real,w.imag,color=teal,lw=1.3,label='Curve at S = 0.5')
x=3;c=-math.e*x;theta=np.linspace(0,2*np.pi,300);q=-math.e*x+r*np.exp(-1j*S*x)
ax.plot(c+r*np.cos(theta),r*np.sin(theta),color=purple,ls='--',lw=1,label='Generating circle')
ax.plot([-R,R],[0,0],color='#8b9297',lw=1);ax.scatter([c,q.real],[0,q.imag],color=['#333333','#bd7841'],s=25,zorder=4)
ax.plot([c,q.real],[0,q.imag],color='#bd7841');ax.annotate('center = -ex',(c,0),xytext=(-24,5),arrowprops={'arrowstyle':'-','color':'#555555'},fontsize=10)
ax.set_aspect('equal');ax.set_xlabel('Re(w)');ax.set_ylabel('Im(w)');ax.grid(alpha=.15);ax.legend(loc='upper right',fontsize=8,frameon=False);save(fig,'moving-circle.png')

# Figure 2: the projected torus and phase-relaxed map share the same image.
fig,axs=plt.subplots(1,2,figsize=(8.1,3.1))
for ax in axs:cap(ax)
axs[0].set_title('Independent circle phases',fontsize=11)
for c in np.linspace(-R,R,15):axs[0].plot(c+r*np.cos(theta),r*np.sin(theta),color=purple,alpha=.24,lw=.7)
axs[1].set_title('Torus projected onto the XZ plane',fontsize=11);axs[1].set_ylabel('Vertical coordinate Z')
u,v=np.meshgrid(np.linspace(0,2*np.pi,130),np.linspace(0,2*np.pi,30))
X=(R+r*np.cos(v))*np.cos(u);Z=r*np.sin(v)
for row in range(0,len(v),2):axs[1].plot(X[row],Z[row],color=teal,alpha=.22,lw=.6)
fig.tight_layout();save(fig,'matching-projections.png')

# Figure 3: a 3D cutaway and its central plane section.
from PIL import Image as PILImage
from render_part2 import draw_torus
cutaway=PILImage.new('RGB',(1000,700),'white')
draw_torus(cutaway,az=0,elev=.72,cut=1,section=True,rect=(30,0,970,650))
fig,axs=plt.subplots(1,2,figsize=(8.1,3.0));ax,ax2=axs
ax.imshow(cutaway);ax.set_axis_off();ax.set_title('Solid torus with one half removed',fontsize=10)
for c in [-R,R]:
    ax2.fill(c+r*np.cos(theta),r*np.sin(theta),color='#d5c5ea');ax2.plot(c+r*np.cos(theta),r*np.sin(theta),color=purple,lw=1.5)
ax2.set_aspect('equal');ax2.set_xlim(-46,46);ax2.set_ylim(-20,20);ax2.set_xlabel('X');ax2.set_ylabel('Z');ax2.grid(alpha=.15);ax2.set_title('Central section: disks and their boundaries',fontsize=10)
fig.tight_layout();save(fig,'central-sections.png')

for name,file in [('TNR','times.ttf'),('TNRB','timesbd.ttf'),('TNRI','timesi.ttf')]:pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+file))
pdfmetrics.registerFont(TTFont('MathSymbols','C:/Windows/Fonts/seguisym.ttf'))
pdfmetrics.registerFontFamily('MathSymbols',normal='MathSymbols',bold='MathSymbols',italic='MathSymbols',boldItalic='MathSymbols')
styles={
 'title':ParagraphStyle('title',fontName='TNRB',fontSize=22,leading=26,spaceAfter=10),
 'subtitle':ParagraphStyle('subtitle',fontName='TNRI',fontSize=11,leading=15,spaceAfter=14,textColor=HexColor('#444444')),
 'h':ParagraphStyle('h',fontName='TNRB',fontSize=15,leading=19,spaceBefore=12,spaceAfter=7,keepWithNext=True),
 'body':ParagraphStyle('body',fontName='TNR',fontSize=11.5,leading=15.6,spaceAfter=8),
 'eq':ParagraphStyle('eq',fontName='TNR',fontSize=12,leading=18,alignment=TA_CENTER,spaceBefore=5,spaceAfter=9),
 'caption':ParagraphStyle('caption',fontName='TNRI',fontSize=9.5,leading=12.5,spaceAfter=10),
 'small':ParagraphStyle('small',fontName='TNR',fontSize=10,leading=13,spaceAfter=6),
 'cell':ParagraphStyle('cell',fontName='TNR',fontSize=10.5,leading=13),
}
story=[]
def supported_symbols(text):
    for symbol in ('∈','⊆','ℓ','℘','∪','↦','⊗'):
        text=text.replace(symbol,'<font name="MathSymbols">'+symbol+'</font>')
    return text
def p(t,style='body'):story.append(Paragraph(supported_symbols(t),styles[style]))
def h(t):p(t,'h')
def eq(t):p(t,'eq')
def fig(name,width,caption):
    path=TMP/name;w0,h0=ImageReader(str(path)).getSize();story.append(Image(str(path),width=width,height=width*h0/w0));p(caption,'caption')
def table(rows,widths,*,vertical_padding=7):
    t=Table([[Paragraph(supported_symbols(str(c)),styles['cell']) for c in row] for row in rows],colWidths=widths,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#eeeeee')),('GRID',(0,0),(-1,-1),.4,HexColor('#cccccc')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),vertical_padding),('BOTTOMPADDING',(0,0),(-1,-1),vertical_padding)]));story.append(t);story.append(Spacer(1,8))

p('Unfolding and torus geometry','title')
p('Complex frames, exact returns, evolving torus time slices, and sphere mappings','subtitle')
p('<b>Author:</b> Shaimaa Said Soltan','small')
p('<b>AI assistance:</b> OpenAI ChatGPT (Codex), for mathematical exposition, calculations, figures, and document preparation.','small')
p('<b>Scope.</b> Sections 1-6 derive the original moving-circle construction and its torus projection. Sections 7-17 formalize the later complex-frame, logarithmic-phase, and exact-return models. Section 18 introduces evolving torus slices, metric choices, and sphere mappings. Section 19 proposes a classical closed-string embedding and distinguishes its geometry from the dynamics still to be established.')
h('1. The map as a moving circle')
p('The expression used for the second animation is read from the manuscript as [1]')
eq('w(x, S) = -ex + exp[-(ixS - e)] = -ex + e<super>e</super> exp(-iSx).')
p('Throughout this note, <b>x is real</b> and lies in [-L, L]. This is the one-dimensional input slice plotted in the video. Set r = e<super>e</super>. Euler\'s formula gives')
eq('X(x, S) = -ex + r cos(Sx), &nbsp;&nbsp; Y(x, S) = -r sin(Sx).')
p('Consequently, for each input x,')
eq('(X + ex)<super>2</super> + Y<super>2</super> = r<super>2</super>.')
p('The generating circle has center (-ex, 0) and fixed radius r. The parameter S selects the angular phase -Sx. At any fixed S, varying x traces a curve; the circle center and the phase change together.')
fig('moving-circle.png',480,'Figure 1. The real-input curve at S = 0.5, with one generating circle and its radius highlighted. The circle center moves along the real axis as x varies. Diagram derived from the displayed map.')
story.append(PageBreak())

h('2. The shared capsule envelope')
p('For the video interval L = 10, the half-length of the center interval is R = eL = 10e ≈ 27.183, and the circle radius is r = e<super>e</super> ≈ 15.154. These values determine the comparison model used below.','small')
p('To distinguish an envelope from a single trajectory, introduce an auxiliary family with an independently variable phase θ:')
eq('w̃(x, θ) = -ex + r exp(iθ), &nbsp; -L ≤ x ≤ L, &nbsp; 0 ≤ θ &lt; 2π.')
p('This family allows every point of every generating circle. In the present case R &gt; r, its image is the capsule-shaped region')
eq('C = {(X, Y): Y<super>2</super> + [max(|X| - R, 0)]<super>2</super> ≤ r<super>2</super>}.')
p('One way to check this description is to fix Y and put q = √(r<super>2</super> - Y<super>2</super>). The possible horizontal coordinates form the two intervals [-R - q, R - q] and [-R + q, R + q]. Since R ≥ r ≥ q, they overlap and combine into [-R - q, R + q]. This is precisely the horizontal extent of the capsule.')
h('3. The torus projection has the same image')
p('A standard ring torus with major radius R and tube radius r, where R &gt; r, has the parametrization [2]')
eq('T(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v),')
eq('0 ≤ u &lt; 2π, &nbsp;&nbsp; 0 ≤ v &lt; 2π.')
p('Project orthogonally onto the XZ plane by discarding the second coordinate. At a fixed height Z, the largest radial distance is R + √(r<super>2</super> - Z<super>2</super>). Varying u fills the horizontal interval between its negative and positive values. Thus the projected torus surface has exactly the same capsule image C, after identifying Z with Y.')
fig('matching-projections.png',480,'Figure 2. Left: the independently swept circle family. Right: the orthographic projection of a torus with the same R and r. Their outer boundaries and filled projection regions agree. Sampled grid lines illustrate the constructions; the equality follows from the interval calculation above.')
p('<b>Scope of the equality.</b> It applies to the auxiliary two-parameter family and the torus projection. A single fixed-S trajectory is a smooth curve inside this envelope. It does not fill the two-dimensional capsule exactly; increasingly rapid oscillation can make the plotted band appear filled.','small')
story.append(PageBreak())

h('4. A projection and a cut section show different sets')
p('The capsule in the reference image is naturally interpreted as a projected envelope. A literal central section of the standard torus has a different description. Using coordinates (X, Y, Z), its surface equation is')
eq('(√(X<super>2</super> + Y<super>2</super>) - R)<super>2</super> + Z<super>2</super> = r<super>2</super>.')
p('Intersecting with the plane Y = 0 gives')
eq('(|X| - R)<super>2</super> + Z<super>2</super> = r<super>2</super>.')
p('Because R &gt; r, this is the union of two disjoint circles:')
eq('(X - R)<super>2</super> + Z<super>2</super> = r<super>2</super>, &nbsp;&nbsp; (X + R)<super>2</super> + Z<super>2</super> = r<super>2</super>.')
fig('central-sections.png',480,'Figure 3. Left: the solid torus after removal of the front half. Right: the central plane section. The two filled disks belong to the solid section; their boundary circles belong to the surface section.')
table([
 ['View or construction','What it contains','What it reveals'],
 ['Edge-on projection','Points from all depths superimposed','The capsule silhouette; the central hole is hidden by overlap.'],
 ['Central surface section','Only surface points in Y = 0','Two circles of radius r centered at X = ±R.'],
 ['Central solid section','Only solid points in Y = 0','Two disks, showing the circular tube cross-sections.'],
 ],[115,190,199])
p('The comparison therefore explains how circular tube geometry can produce a capsule-shaped view. Rotating the torus exposes the central hole; slicing it exposes the tube sections. Neither operation is encoded automatically by a planar silhouette.')
story.append(PageBreak())

h('5. Phase repetition does not close the trajectory')
p('The circular term is periodic in its angle, but the real translation -ex continues. For S &gt; 0, define Δx = 2π/S. Then')
eq('w(x + Δx, S) = w(x, S) - eΔx = w(x, S) - 2πe/S.')
p('After one full angular cycle, the curve is displaced along the real axis. It has repeated its circular phase, but it has not returned to the same point. Increasing S reduces the displacement per turn and packs more oscillations into the chosen interval.')
h('Integer samples and the manuscript parameters')
p('For integer input n, the exponential factors all equal 1 when S = 2πk for integer k:')
eq('exp(-inS) = 1, &nbsp;&nbsp; w(n, 2πk) = -en + r.')
p('Thus integer sample points lie on the real axis at these parameters. This is a statement about the sampled phases. For arbitrary real x, the entire continuous curve does not generally collapse onto that axis.')
table([
 ['Manuscript value','Relevant comparison','Interpretation'],
 ['S = 6.285','2π ≈ 6.283185','Near one exact integer-phase period.'],
 ['S = 12.285','4π ≈ 12.566371','A selected comparison value, not the exact second alignment.'],
 ['S = 25.3','8π ≈ 25.132741','A nearby later comparison, not an exact alignment.'],
 ['Seed 12.5','4π ≈ 12.566371','The selected seed differs from 4π by about -0.066371.'],
 ],[110,165,229])
p('The displayed seed examples and the S = 87.5 illustration can be reproduced as parameter choices. Their use does not by itself establish a new intrinsic torus period. The standard torus angles u and v are individually periodic modulo 2π.')
h('What changes when S changes?')
p('For this real-input model, S changes angular frequency and sample alignment. It does not change r = e<super>e</super>, R = eL, the comparison torus\'s hole size, or its surface curvature. The apparent folding is a change in the planar trajectory and its projection pattern.')
story.append(PageBreak())

h('6. Interpretation and the next mathematical step')
p('The supported relationship is an equality of projected envelopes for the stated construction. In the video, R = 10e was chosen from the input interval [-10, 10], while r = e<super>e</super> comes from the exponential amplitude. The torus was introduced as a three-dimensional geometric model of that envelope; it was not recovered uniquely from the image.')
im=ROOT/'assets/donut-reference.png';w0,h0=ImageReader(str(im)).getSize();story.append(Image(str(im),width=430,height=430*h0/w0))
p('Figure 4. User-supplied reference, corresponding to the illustration on PDF page 33 of the manuscript [1]. The caption is reproduced as supplied. The example S = 12.5 × 7 equals 87.5; the broader caption is not used as an algebraic identity in this note.','caption')
p('To construct a full torus from an unfolding description, one would need an explicit map with two independent angular coordinates, a rule that closes the centerline into a circle, and verified seam conditions. For a parametrized surface F, these include F(0, v) = F(2π, v) and F(u, 0) = F(u, 2π), with compatible derivatives for smooth joining. Regularity and absence of unwanted self-intersections would also need to be checked.')
p('The restriction to real x is essential. If x = a + ib is complex, then |exp(e - iSx)| = exp(e + Sb). The circular amplitude varies with b, so the fixed-radius capsule argument above does not automatically describe the full complex-input image.')
h('References and provenance')
p('[1] Shaimaa Said Soltan, <i>Unfolding Technique for a Manifold in complex plane</i>, supplied manuscript, PDF pages 22-33. ','small')
p('[2] Peter Perry, <i>Math 213 - Parametrized Surfaces</i>, University of Kentucky, November 8, 2023, PDF pages 12-14, “Parametrizing the Torus”. <link href="https://www.ms.uky.edu/~perry/213-f23-perry/Lecture-33-Parametrized-Surfaces.pdf" color="#245e84">University of Kentucky lecture PDF</link>.','small')
p('The envelope equality and translation-per-turn identity are derived above. Figures 1-3 use the stated equations. The expanded formal development follows; the original manuscripts are compared in Appendix A, with notation and derivation issues recorded in Appendix B.','small')

from formal_unfolding_extension import append_formal_sections
append_formal_sections(story=story, p=p, h=h, eq=eq, fig=fig, table=table, tmp=TMP, root=ROOT)

def footer(c,doc):
    c.setFont('TNR',9);c.setFillColor(HexColor('#555555'))
    c.drawString(54,31,'Unfolding and torus geometry');c.drawRightString(558,31,str(doc.page))
doc=SimpleDocTemplate(str(DEST),pagesize=(612,792),rightMargin=54,leftMargin=54,topMargin=42,bottomMargin=48,title='Unfolding and Torus Geometry',author='Shaimaa Said Soltan',subject='Complex frames, logarithmic wrapping, phase synchronization, exact returns, and torus geometry')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
from screenshot_appendix import append_screenshot_appendix
append_screenshot_appendix(DEST,ROOT)
import fitz,re
with fitz.open(DEST) as finished:
    outline=[]
    for i,page in enumerate(finished):
        for line in page.get_text().splitlines():
            title=line.strip()
            if re.match(r'^(?:[1-9]|1[0-9]|2[01])\.\s+[A-Za-z]',title) or title.startswith(('Appendix A.','Appendix B.','Appendix C.','Sources, files, and verification record')):
                outline.append([1,title,i+1])
            elif re.match(r'^(?:C\.\d+\.|(?:1[789]|2[01])\.\d+\.)\s',title) or title.startswith(('Worked case: fixed A', 'W and sphere coordinates:', 'Geometric interpretation: shape,')):
                outline.append([2,title,i+1])
    finished.set_toc(outline)
    finished.saveIncr()
print(DEST)
