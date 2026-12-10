"""Section 17 winding observations and the author's A=1,...,5 screenshots.
Copyright 2026 Shaimaa Said Soltan. MIT code; CC BY 4.0 research.
"""
from pathlib import Path
from reportlab.platypus import PageBreak, Image, Table
from reportlab.lib.utils import ImageReader


def append_winding_sections(*,story,p,h,eq,table):
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'
    page('17.1. A-dependent winding and the two return conditions')
    p('The author’s subsequent animation starts directly from the revised complex formula (13.1). Write h=h(S)=S ln(S)/π and q=Ah. The selected torus lift uses meridian phase q and revolution angle h. To retain the clockwise sign in exp(-iq), its vertical coordinate is negative:')
    eq('P(h)=((R+r(q)cos q)cos h, (R+r(q)cos q)sin h, -r(q)sin q),')
    eq('q=Ah; &nbsp; r(q)=1 in the normal circular-torus display. &nbsp; (17.2)')
    p('The full-radius alternative uses r(q)=exp(B sin q)=ρ(q)/e<super>π</super> and R=exp(|B|)+1. This is the scaled, vertically reflected version of the Section 17 surface. In normal mode R=3 and radius information is retained in the planar view rather than in the torus position. The centre shift e(A+iB) also remains in that planar view. The second angle h is an explicit lift choice.')
    p(bold('A divides the phase step and multiplies the winding count.')+' For A&gt;0, a change π/A in h advances q by π, and a change 2π/A advances it by 2π:')
    eq('Δh<sub>half-meridian</sub>=π/A, &nbsp; Δh<sub>full-meridian</sub>=2π/A. &nbsp; (17.3)')
    table([
        ['A','Half-meridian step in h','Full-meridian step in h','Meridian turns for Δh=2π'],
        ['1','π','2π','1'],['2','π/2','π','2'],['3','π/3','2π/3','3'],
        ['4','π/4','π/2','4'],['5','π/5','2π/5','5'],
    ],[35,155,155,159])
    p('For negative A, use |A| for positive step lengths; the winding direction reverses. At A=0 the meridian phase is fixed, so no nonzero meridian-turn frequency is defined. The planar point is then constant, while this selected lift can still move around a parallel through its independent angle h.','small')
    p(bold('A planar return and a full torus return are different.')+' For A≠0, the planar point returns when AΔh∈2πℤ. On the embedded torus, the revolution angle must return as well:')
    eq('P(h+Δh)=P(h) exactly when Δh∈2πℤ and AΔh∈2πℤ. &nbsp; (17.4)')
    p('Thus Δh=2π/A returns the planar point and meridian phase, but generally places the torus point at another revolution angle. Every integer A returns to the orange torus start at h=2π. If A=p/d is rational in lowest terms, d&gt;0, the first positive full return has Δh=2πd. For irrational A there is no positive exact full return under this lift.','small')

    page('17.2. Author screenshots: one to five meridian turns')
    p('The five supplied screenshots use the normal circular-torus display, B≈π and S=9, while A decreases from 5 to 1. They show the winding law in (17.2): during one revolution around the central axis, the meridian makes A turns for positive integer A. Apparent lobes in a projection visualize this winding; they are not separate connected torus components.')
    screenshot=Path(__file__).resolve().parents[1]/'assets/session-screenshots/17-winding-A5.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=490,height=490*hh/w))
    p('Figure 8a. Author-supplied A=5 view, reproduced without alteration. The normal torus is fixed; the blue trajectory makes five meridian turns during one revolution. The blue endpoint is near the orange starting marker because S=9 is near the exact return. Screenshots C.17-C.21 preserve the complete A=5,4,3,2,1 sequence at larger scale.','caption')
    p(bold('Why S=9 is close, but not exact.')+' The common integer-A return starts from S=1 and requires h(S)=2π, hence S ln(S)=2π². On the S≥1 branch:')
    eq('S<sub>return</sub>=exp(W₀(2π²))≈8.988796730153. &nbsp; (17.5)')
    p('Here W₀ is the real principal Lambert W function, satisfying W₀(x)exp(W₀(x))=x. At S=9, h≈6.294584746189, slightly beyond 2π≈6.283185307180. The revolution-angle excess is about 0.01139944 radians, and the meridian excess is A times this amount. The visible near return follows from these phase values, not from exact equality at S=9.')
    p('In normal mode B does not affect the torus path at fixed A,S. It affects the planar centre and radius; with the radius-deformation mode selected, it also affects the tube geometry. Thus the change from five turns to four, three, two and one in these screenshots is governed by A.')
    p('File: geogebra_original_formula_torus.ggb; controls: S, A, B and Normal circular torus. The generator create_original_formula_torus.py records 356 independent formula, point-on-surface and return checks. These winding observations concern the original periodic-radius construction and its explicit lift, separately from the elliptic mapping and fitted zeta-zero examples in Section 21.','small')

    page('17.3. The outer equator and the zero-real-part contour')
    p('In the author’s recording, the setting A=0 fixes the meridian phase q=Ah at zero. The original planar point stays at Z=e<super>π</super>+ieB. With the chosen lift v=h, the blue point nevertheless travels along the outer equator:')
    eq('P(h)=((R+1)cos h,(R+1)sin h,0). &nbsp; (17.6)')
    p('The two views use different torus radii. Identify their points by the same meridian and revolution angles. On the outer equator, the conformal meridian coordinate b is zero and the elliptic coordinate is ζ=h/(2π) modulo 1. The period lattice in Section 21 is invariant under complex conjugation. Consequently Y=℘′(ζ) is real on this equator wherever it is finite. The teal contour is the preimage of Re Y=0, so a common finite point must have Y=0.')
    eq('h=π, &nbsp; ζ=1/2, &nbsp; Y=℘′(1/2)=0. &nbsp; (17.7)')
    p('Oddness and period 1 give ℘′(1/2)=-℘′(1/2). The same argument gives zeros at the other two nonzero half-periods. These three distinct zeros exhaust the zeros of ℘′ modulo the lattice because its only pole there has order three. Only 1/2 lies on the real period circle. The finite intersection is therefore halfway around the blue circle. The orange starting position h=0 is the lattice origin and a pole of Y, while the direct torus motion is defined there.')
    assets=Path(__file__).resolve().parents[1]/'assets/session-screenshots'
    panels=[]
    for name in ('outer-equator-recording-frame.png','zero-real-part-contour-reference.png'):
        source=assets/name
        w,hh=ImageReader(str(source)).getSize()
        panels.append(Image(str(source),width=239,height=239*hh/w))
    story.append(Table([panels],colWidths=[250,250]))
    p('Figure 8b. Left: frame at 00:04.8 from the author’s GeoGebra recording, with A=0 and the blue outer equator. Right: the author’s earlier teal contour at x=Re Y=0. The equations identify the common point independently of camera angle and screen overlap.','caption')
    p('In this comparison, Y=0 is a zero of the elliptic map ℘′. Section 21’s Riemann-zeta examples use values Y=1/2+it with a separate condition on t.','small')

    page('17.4. The recorded critical-line crossing near S = 3π')
    p('In the HTML recording, the original complex map (13.1) uses A=0.5 and B=14.137. The magenta circles on the normal torus mark the meridian phases for which Re Z=1/2. Each such phase gives a circle because Re Z depends on q and is independent of the revolution angle h.')
    eq('Re Z=e/2+ρ cos q, &nbsp; Im Z=eB−ρ sin q, &nbsp; ρ=exp(π+B sin q), &nbsp; q=S ln(S)/(2π).')
    screenshot=assets/'critical-line-crossing-3pi.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=490,height=490*hh/w))
    p('Figure 8c. Cropped frame at 08:15 from the author’s Screen Recording 2026-12-07 212814.mp4. At S=9.45 the blue point is near the magenta line in the Z plane and near its corresponding parallel on the torus. The recorded point is approximately 0.538931+38.625982i.','caption')
    p(bold('Why the crossing is near 3π.')+' On the visible branch, write q=π+δ with δ positive and small. The equation Re Z=1/2 becomes')
    eq('B sin δ−ln(cos δ)=π−ln((e−1)/2). &nbsp; (17.8)')
    p('The linear approximation gives δ≈[π−ln((e−1)/2)]/B≈0.232964. Substitution in S ln S=2π(π+δ) gives S≈9.443261. Solving (17.8) numerically gives S≈9.44358237, just 0.01880441 above 3π. At S=3π itself, Re Z≈0.374878.')
    table([
        ['Crossing in increasing S', 'S', 'Im Z on Re Z=1/2'],
        ['First crossing, outside the view', '5.68135969', '−31,915,152.325542'],
        ['First visible crossing', '9.44358237', '38.632351'],
    ],[214,112,178])
    p('The earlier crossing is just above q=π/2. There sin q≈1, so ρ≈exp(π+B) and Im Z falls near −31.9 million, below the plotted range. At the second crossing q≈3.374723, sin q&lt;0 and the radius is much smaller. The height stays near the centre height eB≈38.428350, inside the plot.','small')
    p('The first Riemann-zeta zero has height 14.13472514. Using that exact zero height for B gives a visible crossing at Im Z≈38.626202. The magenta guide fixes the real part of the original Z output. A zeta zero also requires ζ(Z)=0.','small')
