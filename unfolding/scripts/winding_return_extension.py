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

    page('17.5. Breathing with the kernel-lattice height parameter')
    p('Theorem 11 of <i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i> defines the height parameter Γ(a) on the branch 0&lt;a&lt;π. Use this parameter for the centre and radial deformation of the torus model in Section 17.4, with A=1/2 fixed.')
    eq('B=Γ(a)=cot(a/2)[cot(a/2)+1], &nbsp; q(S)=S ln(S)/(2π). &nbsp; (17.9)')
    p('If γ<sub>n</sub> is the height of a known zeta zero, the inverse on this branch gives a<sub>n</sub>=2 arccot[(√(1+4γ<sub>n</sub>)−1)/2]. Thus Γ(a<sub>n</sub>)=γ<sub>n</sub>. The lowercase lattice parameter a sets B, while the uppercase A sets the meridian winding rate.')
    p('Let λ(S)&gt;0 multiply the radius in the original complex map. The shared test law below ranges from 1/2 to 3/2 and reaches its maximum whenever S=nπ.')
    eq('Z<sub>λ</sub>(S)=e[1/2+iΓ(a)]+λ(S) exp[π+Γ(a) sin q] exp(−iq), &nbsp; λ(S)=1+(1/2)cos(2S). &nbsp; (17.10)')
    p('On the branch q=π+δ with 0&lt;δ&lt;π/2, the crossing condition Re Z<sub>λ</sub>=1/2 is')
    eq('Γ(a) sin δ−ln(cos δ)=π+ln λ(S)−ln((e−1)/2). &nbsp; (17.11)')
    p('At S=3π, put δ<sub>*</sub>=(3/2)ln(3π)−π. Solving (17.11) for the multiplier gives a distinct value for each lattice parameter.')
    eq('λ<sub>required</sub>(3π)=((e−1)/2) exp[Γ(a) sin δ<sub>*</sub>−π]/cos δ<sub>*</sub>. &nbsp; (17.12)')
    table([
        ['Zero used as input', 'Lattice parameter a', 'B = Γ(a)', 'Required λ at S = 3π'],
        ['First', '0.5896961646', '14.1347251417', '0.872437263'],
        ['Second', '0.4771012477', '21.0220396388', '4.012978177'],
        ['Third', '0.4349025520', '25.0108575801', '9.711610167'],
    ],[107,124,119,154])
    p('The shared law gives λ(3π)=1.5. Its positive-height crossings occur at S≈9.499339, 9.332478 and 9.277163, respectively. Relative to the constant multiplier λ=1, the second and third crossings move closer to 3π and the first moves farther away.')
    p('The kernel calculation fixes its symmetry variable at x=1/2. The torus calculation fixes the output Re Z<sub>λ</sub>=1/2. The substitution B=Γ(a) connects their parameters. The input γ<sub>n</sub> is a known zero height, and the torus output still needs to satisfy ζ(Z<sub>λ</sub>)=0 to be a zeta zero.','small')
    p('Source for Γ and its inversion. Shaimaa Said Soltan, <i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i>, Journal of Mathematics Research 18(2), 2026, Theorem 11, pp. 81-82. <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80">doi:10.5539/jmr.v18n2p45</a>.','small')

    page('17.6. Lattice phase, torus breathing and zeta balance')
    p(bold('The two parameters in the phase.')+' Section 8.2 of the kernel-lattice paper writes a spectral point as ρ=1/2+β+iγ and samples exp(iρx) on x=(n+r)/(2a<sub>lattice</sub>). Set the lattice offset r to zero. In this subsection a=β is the offset from the critical line and b=2a<sub>lattice</sub>&gt;0 is the reciprocal lattice spacing. The a in Section 17.5 denotes a lattice parameter.')
    eq('ρ=1/2+a+iγ, &nbsp; u<sub>n</sub>=((1/2+a)/b)n, &nbsp; exp(iρn/b)=e<super>−γn/b</super>(cos u<sub>n</sub>+i sin u<sub>n</sub>). &nbsp; (17.13)')
    p('The phase u<sub>n</sub> gives the meridian angle, while an independent angle v<sub>n</sub> gives revolution around the central axis. For n≥0 and γ≥0, take r<sub>n</sub>=r<sub>0</sub>λ(S<sub>n</sub>)e<super>−γn/b</super>, with r<sub>0</sub>&gt;0 and λ from (17.10). With R&gt;3r<sub>0</sub>/2 the resulting tori retain their central openings.')
    eq('P<sub>n</sub>=((R+r<sub>n</sub> cos u<sub>n</sub>) cos v<sub>n</sub>, (R+r<sub>n</sub> cos u<sub>n</sub>) sin v<sub>n</sub>, r<sub>n</sub> sin u<sub>n</sub>). &nbsp; (17.14)')
    p('The radial and vertical displacements from the tube centre are r<sub>n</sub> cos u<sub>n</sub> and r<sub>n</sub> sin u<sub>n</sub>. Their squared sum is r<sub>n</sub><super>2</super>, so both cannot vanish at a single point with positive radius. A balance requires combining contributions. The pair (a,b) enters the meridian phase through one ratio, (1/2+a)/b.')
    p(bold('An exact balance test.')+' Let σ=1/2+a and 0&lt;σ&lt;1. Define C and D as the real cosine and sine sums of the alternating zeta series, with summation index m.')
    eq('C−iD = ∑<sub>m≥1</sub> (−1)<super>m−1</super> m<super>−σ</super>[cos(γ ln m)−i sin(γ ln m)]. &nbsp; (17.15)')
    p('Euler’s formula gives the summand (−1)<super>m−1</super>m<super>−ρ</super>. Separating even terms for Re ρ&gt;1 yields (1−2<super>1−ρ</super>)ζ(ρ), and the identity extends to the critical strip by analytic continuation. The alternating sum converges there because consecutive terms can be paired with differences of order m<super>−σ−1</super>. Since |2<super>1−ρ</super>|=2<super>1−σ</super>&gt;1 in the strip, the prefactor is nonzero.')
    eq('C=D=0 &nbsp; if and only if &nbsp; ζ(1/2+a+iγ)=0, &nbsp; −1/2&lt;a&lt;1/2. &nbsp; (17.16)')
    p('The lattice oscillation uses the linear phase u<sub>n</sub>, while the exact balance test uses the logarithmic phases γ ln m. A common positive breathing factor applied to the display of the summed vector (C,D) preserves its zeros. Changing the weights of individual terms changes the sum and calls for a new identity before it can serve as a zeta-zero test.','small')
    p('Source for the lattice phase. Shaimaa Said Soltan, <i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i>, Journal of Mathematics Research 18(2), 2026, Sections 8.2-8.3, p. 76. <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80">doi:10.5539/jmr.v18n2p45</a>.','small')

    page('17.7. Folding, balance and well depth at a zeta zero')
    p('The side-by-side demonstration uses s=x+iγ with x=1/2+a. In the fold-well torus, u=πa is the meridian angle, and a revolution angle v records the height γ. The reflection x↦1−x sends u to −u, so its fixed critical line x=1/2 maps to the gold outer equator. A point on the gold ring therefore has a=0 at every height.')
    table([
        ['View', 'Signature at a critical-line zero', 'Quantity shown'],
        ['Folding', 'The point is on the gold outer equator.', 'a=0 and x=1/2, the fixed point of the reflection in that height slice.'],
        ['Balance', 'The vector (C, −D) reaches the origin.', 'C=D=0 in the alternating sum of (17.15).'],
        ['Well depth', 'The plotted well reaches its depth cap.', '|ξ(s)| vanishes and the ideal logarithmic depth diverges.'],
    ],[82,192,230])
    p('The alternating sum and completed zeta function are related by a factor M(s) that is nonzero in the critical strip.')
    eq('η(s)=C−iD, &nbsp; ξ(s)=M(s)η(s), &nbsp; 0&lt;Re s&lt;1. &nbsp; (17.17)')
    eq('M(s)=s(s−1)π<super>−s/2</super>Γ(s/2)/[2(1−2<super>1−s</super>)]. &nbsp; (17.18)')
    p('In (17.18), Γ(s/2) is the Euler gamma function. The plotted well measures depth relative to the largest log magnitude on its height slice. Let L(γ)=max<sub>−1/2≤x′≤3/2</sub> log|ξ(x′+iγ)|.')
    eq('d(x,γ)=L(γ)−log|ξ(x+iγ)|, &nbsp; plotted depth = min(d,6). &nbsp; (17.19)')
    p('The balance shows signed cancellation, while the well shows vanishing magnitude. The factor M(s) can change the depth profile while preserving the common zeros of η and ξ in the critical strip.')
    p(bold('Compare two heights at the same fold position.')+' At γ=14 and x=1/2, the sampled well bottom has depth about 2.04665. The balance components are C≈0.012221 and D≈0.252300. At the first detected zero, γ≈14.13472514, both components approach zero and the well reaches the display cap.','small')
    p(bold('Height and number of revolutions.')+' A height γ selects one meridian slice. If the displayed interval starts at γ<sub>0</sub> and spans Δγ, its angular position is v=2π(γ−γ<sub>0</sub>)/Δγ. The number of turns N measured from the start is therefore')
    eq('N=v/(2π)=(γ−γ<sub>0</sub>)/Δγ, &nbsp; N<sub>HTML</sub>=γ/30, &nbsp; N<sub>GeoGebra</sub>=(γ−10)/40. &nbsp; (17.20)')
    p('The HTML interval [0,30] and the GeoGebra interval [10,50] each cover one revolution. The first zero is about 0.471158 turns around the HTML ring and 0.103368 turns around the GeoGebra ring. These angles come from the display ranges. The same height γ≈14.13472514 and fold position u=0 specify the zero in either view.','small')
    p(bold('Phase repetition and spectral height.')+' If the height map is extended, v(γ+kΔγ)=v(γ)+2πk for integer k. For example, γ<sub>1</sub> and γ<sub>1</sub>+30 share an angle in the extended HTML map. Each height has its own zeta evaluation. At kπ the sine is zero and the cosine is (−1)<super>k</super>. Both coordinates repeat after a full turn, while the zero label requires C=D=0 at the height in question.','small')
    p('In <i>torus-fold-well-balance.html</i> the shared scan starts at γ=0 and finds its first Hardy Z sign change in [14.125, 14.250]. The well follows the depth convention in <i>geogebra_fold_well_torus.ggb</i>.','small')

    page('Gold equator and folded well')
    screenshot=assets/'fold-well-geogebra-height-14.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=490,height=490*hh/w))
    p('Figure 8d. Author’s GeoGebra view at γ=14. The gold outer equator is the fold-fixed line x=1/2. The two sides of the blue well profile on the left reflect across the dashed gold line. On the torus, the blue slice bends inward at the well bottom. At this height the depth is finite. The red dots mark known zero heights on the gold equator.','caption')
    screenshot=assets/'fold-well-html-first-zero.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=490,height=490*hh/w))
    p('Figure 8e. Side-by-side HTML view at the first zero detected by the scan, γ≈14.13472514. The red point on the gold ring records the height. The blue well profile reaches the plotted cap at x=1/2, and the green balance vector ends at the origin to browser precision.','caption')

    page('17.8. Theorem 11 in both directions and a scan from height zero')
    p('The height map from Section 17.5 can be evaluated in either direction. Write c=cot(a/2). The forward map is Γ(a)=c(c+1), while solving that quadratic for a positive height γ gives')
    eq('c<sub>+</sub>=(√(1+4γ)−1)/2, &nbsp; a<sub>+</sub>=2 arctan(1/c<sub>+</sub>), &nbsp; 0&lt;a<sub>+</sub>&lt;π. &nbsp; (17.21)')
    p('The map is strictly decreasing on 0&lt;a&lt;π, since c decreases from +∞ to 0 and c(c+1) increases with c there. Each positive height therefore has exactly one principal parameter on this interval. Checking whether the height is a zeta zero requires the separate balance test C=D=0 from (17.16).')
    p('Figure 5 of the kernel-lattice paper illustrates inversion. The code shown uses γ≈21.022039638772, the second positive zero height, although the caption calls it the first. The two screenshots below use that same example and show the round trip.')
    for name, caption in (
        ('inverse', 'Figure 8f. Height to lattice parameter. Entering γ≈21.022039638772 returns the principal a≈0.477101247656.'),
        ('forward', 'Figure 8g. Lattice parameter to height. Entering a≈0.477101247656 returns the same height within numerical precision.'),
    ):
        screenshot=assets/f'theorem11-{name}.png'
        w,hh=ImageReader(str(screenshot)).getSize()
        story.append(Image(str(screenshot),width=490,height=490*hh/w))
        p(caption,'caption')
    p('The standalone browser demonstration is <i>theorem-11-lattice-map.html</i>. The companion Python script <i>theorem11_lattice_map.py</i> uses mpmath and reports the map residual, the zeta balance residual and both root families. Example commands follow.','small')
    p('<font name="Courier">python scripts/theorem11_lattice_map.py height 21.022039638771555<br/>'
      'python scripts/theorem11_lattice_map.py parameter 0.4771012476556057<br/>'
      'python scripts/theorem11_lattice_map.py scan --first</font>','small')
    p('Source for the parameter map and the example. Shaimaa Said Soltan, <i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i>, Journal of Mathematics Research 18(2), 2026, Theorem 11 and Figures 5-6, pp. 81-83. <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80">doi:10.5539/jmr.v18n2p45</a>.','small')

    page('The zero scan and its periodic parameter copies')
    screenshot=assets/'theorem11-scan.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=490,height=490*hh/w))
    p('Figure 8h. The scan starts at γ=0 and detects six sign-change zeros through γ=40. The selected first crossing appears on the Hardy Z plot at right. On the left, the dashed height line intersects the principal green branch and its blue 2π copies. The orange markers solve the same height equation on the excluded negative-cotangent branch.','caption')
    p('The scan samples Hardy Z on the critical line in steps of 1/8. It refines the first bracket [14.125, 14.250] by bisection and checks the alternating-sum residual at γ≈14.134725141735. It starts without a target zero height. A finite sign-change scan can miss zeros if the sampled signs agree on both sides of an interval.')
    eq('Γ(a<sub>+</sub>+2πk)=Γ(a<sub>+</sub>)=γ, &nbsp; k integer. &nbsp; (17.22)')
    p('At the first detected height, the principal parameter is a<sub>+</sub>≈0.589696164586. Its next two periodic representatives are approximately 6.872881471765 and 13.156066778945. All three satisfy the positive-cotangent sign condition and represent one height. The principal interval (0,π) selects the first representative. The complementary quadratic root c<sub>−</sub>=−1−c<sub>+</sub> gives the excluded family, whose first representative is a<sub>−</sub>≈5.825443778997. This separates periodic copies of a single height from distinct zeta zeros found by the scan.')

    page('17.9. Prime sampling and two sign flips on the gold fold')
    p('On the gold fold x=1/2, the cotangent expression is the imaginary coordinate of the input s.')
    eq('s(a)=1/2+iΓ(a), &nbsp; Im s(a)=Γ(a)=cot<super>2</super>(a/2)+cot(a/2), &nbsp; 0&lt;a&lt;π. &nbsp; (17.23)')
    eq('a=2 arctan[2/(√(1+4γ)−1)], &nbsp; γ=Γ(a). &nbsp; (17.24)')
    p('On 0&lt;a&lt;π, both cot(a/2) and Γ(a) decrease as a increases. Decreasing a therefore moves upward in height. The fold color records the sign of the real function')
    eq('F(a)=ξ(1/2+iΓ(a)). &nbsp; (17.25)')
    p('The plot divides F by a positive scale, preserving its sign. A color flip between two sampled a values brackets a zero by continuity.')
    screenshot=assets/'prime-fold-refinement-37-41.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=465,height=465*hh/w))
    p('Figure 8i. The teal interval lies between two plum prime samples. U and L mark the crossings in the upper and lower halves of their original 1/8 cells. The surface colors show the quadrants of the elliptic map ℘′.','caption')
    table([
        ['Height γ = Im s', 'a (radians)', 'Color as γ increases', 'Height bracket at step 1/16'],
        ['37', '0.3532152431', 'Plum (−)', ''],
        ['37.58617815883', '0.3502864527', 'Plum to teal', '[37.5625, 37.625]'],
        ['39', '0.3435041687', 'Teal (+)', ''],
        ['40.91871901215', '0.3348847327', 'Teal to plum', '[40.875, 40.9375]'],
        ['41', '0.3345334089', 'Plum (−)', ''],
    ],[108,105,143,148],vertical_padding=3)
    p(bold('Reading the torus.')+' The cotangent formula places every positive height on the gold fold. The squeeze shows that |ξ| is small, and the color change brackets a zero. At either crossing the ideal well depth (17.19) diverges as |ξ| tends to zero. The colors at 37 and 41 agree because the sign flips twice between them.','small')
    p('In <i>torus-color-scan.html</i>, select a 1/16 step and choose Refine 37–41. Bisection refines each detected bracket without a target zero height. A finite grid can still miss changes between its samples.','small')

    page('17.9 continued. Colored torus folds at the first three zeros')
    p('For each crossing γ<sub>n</sub>, equation (17.24) gives a<sub>n</sub>. The gold curve on the elliptic torus is the preimage of the horizontal line Im Y=Γ(a<sub>n</sub>) under Y=℘′(ζ). The dashed line marks Re Y=1/2. At their intersections, Y=1/2+iγ<sub>n</sub>.','small')
    p('Teal and plum indicate the local positive and negative signs of ξ along the critical line. Each sign is extended over the corresponding region of the torus to show the shape of that side of the fold. Moving from larger to smaller a raises γ. The second zero reverses the color order of the first and third.','small')
    for index,caption in (
        (1,'Figure 8j. First zero, γ≈14.13472514 and a₁≈0.5896961646 rad. Teal below, plum above (+ to −).'),
        (2,'Figure 8k. Second zero, γ≈21.02203964 and a₂≈0.4771012477 rad. Plum below, teal above (− to +).'),
        (3,'Figure 8l. Third zero, γ≈25.01085758 and a₃≈0.4349025520 rad. Teal below, plum above (+ to −).'),
    ):
        screenshot=assets/f'zero-fold-surface-{index}.png'
        w,hh=ImageReader(str(screenshot)).getSize()
        story.append(Image(str(screenshot),width=500,height=500*hh/w))
        p(caption,'caption')
    p('To reproduce the three views in <i>torus-color-scan.html</i>, select Zero folds, choose a zero, leave Color torus surface checked and select Go to zero.','small')

    page('17.9 continued. The first six lattice angles as fractions of a full period')
    p('The lattice parameter a is an angle in radians. The height formula uses the half-angle a/2 inside the cotangent. Since cotangent has period π, the fraction f of one cotangent period is (a/2)/π=a/(2π).')
    eq('f=a/(2π), &nbsp; Γ(2πf)=cot<super>2</super>(πf)+cot(πf), &nbsp; 0&lt;f&lt;1/2.')
    p('For each of the first six positive zero heights γ<sub>n</sub>, use (17.24) to find a<sub>n</sub> on the principal branch. The last column scales this angle by 2/π≈0.6366197724, so 2a/π=4f.')
    table([
        ['Zero', 'Height γₙ', 'aₙ (radians)', 'Full-period fraction aₙ/(2π)', 'Scaled angle 2aₙ/π'],
        ['1', '14.1347251417', '0.5896961646', '0.0938530595', '0.3754122381'],
        ['2', '21.0220396388', '0.4771012477', '0.0759330219', '0.3037320877'],
        ['3', '25.0108575801', '0.4349025520', '0.0692168909', '0.2768675637'],
        ['4', '30.4248761259', '0.3918520752', '0.0623651947', '0.2494607789'],
        ['5', '32.9350615877', '0.3756988970', '0.0597943366', '0.2391773463'],
        ['6', '37.5861781588', '0.3502864527', '0.0557498204', '0.2229992818'],
    ],[45,110,105,139,105])
    p(bold('Periodic copies of the same height.')+' The cotangent has period π, so adding 2kπ to a adds kπ to its half-angle and preserves its height. At a zero height, (17.22) takes the form')
    eq('Γ(a<sub>n</sub>+2kπ)=Γ(a<sub>n</sub>)=γ<sub>n</sub>, &nbsp; k an integer.')
    p('Each zero has its own offset a<sub>n</sub>, with spacing 2π between angular copies or spacing 1 in the normalized coordinate f. Every copy in that family gives the same zero height. The periodic identity holds for every positive height, so the sign flip along the principal branch identifies the zero families in the scan.')

    p(bold('Closest integer returns.')+' Taking q steps of size a<sub>n</sub> advances qf<sub>n</sub> turns. For 1≤q≤30, compare the minimum gap |qf<sub>n</sub>−k| for k=1 and for any positive integer k. In the 2a<sub>n</sub>/π scale, the same return compares q(2a<sub>n</sub>/π) with 4k. The table gives the best gap in turns.','small')
    table([
        ['Zero', '2aₙ/π', 'One turn q', 'Prime?', 'Best q', 'Turns k', 'Gap |qfₙ − k|', 'Best q prime?'],
        ['1', '0.3754122381', '11', 'Yes', '21', '2', '0.0290857502', 'No'],
        ['2', '0.3037320877', '13', 'Yes', '13', '1', '0.0128707150', 'Yes'],
        ['3', '0.2768675637', '14', 'No', '29', '2', '0.0072898365', 'Yes'],
        ['4', '0.2494607789', '16', 'No', '16', '1', '0.0021568844', 'No'],
        ['5', '0.2391773463', '17', 'Yes', '17', '1', '0.0165037218', 'Yes'],
        ['6', '0.2229992818', '18', 'No', '18', '1', '0.0034967680', 'No'],
    ],[32,84,68,50,49,49,94,78],vertical_padding=3)
    p('Three of the six best counts are prime, and all six best pairs (q,k) are coprime. The smallest gap occurs at the fourth zero with the composite count q=16. Every measured gap is nonzero in this finite search.','small')

    page('17.10. Live signed squeeze and zero heights on the torus')
    p('The well of Section 17.7 deepens as |ξ| decreases. Its depth carries the magnitude, while a signed band can also show which side of zero the value lies on. The Live signed squeeze mode in <i>torus-color-scan.html</i> computes the sign as it scans. The inputs are the height interval, the sampling step, and the theta-kernel formula. The live mode uses no saved Hardy Z samples, precomputed sign coefficients, or supplied zero heights.')
    p(bold('Live sign from the theta kernel.')+' Put Ξ(γ)=ξ(1/2+iγ) and p<sub>n</sub>(t)=πn<super>2</super>exp(2t). The Fourier cosine representation on the critical line is')
    eq('Ξ(γ)=∫<sub>0</sub><super>∞</super> K(t) cos(γt) dt. &nbsp; (17.26)')
    eq('K(t)=exp(t/2) ∑<sub>n≥1</sub> [8p<sub>n</sub>(t)<super>2</super>−12p<sub>n</sub>(t)] exp[−p<sub>n</sub>(t)]. &nbsp; (17.27)')
    p('The browser truncates t to [0,2] and retains n=1 through 8. On this interval it generates the kernel values at runtime and applies the composite trapezoid rule with 256 subintervals and compensated summation. At each sampled height it evaluates cos(γt) anew. It uses a positive scaling to make the shrinking signal visible over the displayed heights.')
    eq('G(γ)=Ξ(γ)/[exp(−πγ/4)(1+γ)<super>7/4</super>]. &nbsp; (17.28)')
    p(bold('Scan and refine.')+' Start at γ=0 and step toward γ=26. When adjacent computed signs differ, keep the half of the bracket with opposite endpoint signs and repeat. With exact signs, continuity ensures a zero inside the bracket. The browser uses numerical quadrature and finite precision. The table gives the brackets at step 1/16 and the refined crossings to ten decimal places.')
    table([
        ['Crossing', 'Height bracket', 'Refined γ', 'a (rad)', 'Color as γ rises'],
        ['First', '[14.125, 14.1875]', '14.1347251417', '0.5896961646', 'Teal to plum'],
        ['Second', '[21, 21.0625]', '21.0220396388', '0.4771012477', 'Plum to teal'],
        ['Third', '[25, 25.0625]', '25.0108575801', '0.4349025520', 'Teal to plum'],
    ],[70,118,107,102,107],vertical_padding=5)
    p('As a numerical cross-check, separate 64- and 88-point Gauss-Legendre quadratures of the runtime kernel located the same three crossings and sign directions. An Edge test also recovered them with access to the stored Hardy Z coefficients disabled.','small')
    p('Source for the cosine representation. Hisashi Kobayashi, <i>Fourier Transform Representation of the Function ξ(s)</i> (2015), equations (6) through (12), with t used here for the integration variable. <a href="https://hp.hisashikobayashi.com/wp-content/uploads/2015/12/Riemann-Hypothesis-No.4-shortened.pdf#page=2" color="#267d80">Read the derivation</a>.','small')

    page('17.10 continued. From a sign change to a pinch on the torus')
    p('The slider uses γ=Γ(a) from (17.23). The display maps that height to the revolution angle v=2πγ/42. At this v the gold fold is the meridian position u=0. The band spans from u=0 to the signed meridian angle')
    eq('u<sub>band</sub>(γ)=0.78 tanh[G(γ)/0.085]. &nbsp; (17.29)')
    p('The absolute angle |u<sub>band</sub>| controls the width. Positive u extends the teal band above the equator, and negative u extends the plum band below it. At a sign-changing zero the width collapses to the gold fold and reopens on the opposite side. The pinch locates the height γ, with corresponding critical-line input s=1/2+iγ. Clicking a detected height zooms the a slider around that crossing.')
    p(bold('Reading a height from a pinch.')+' On the displayed turn, a pinch at revolution angle v<sub>n</sub> gives γ<sub>n</sub>=42v<sub>n</sub>/(2π). For example, the second pinch is about 0.50052475 turns from the start, giving γ₂≈21.02203964 and a₂≈0.47710125 rad. Near a simple zero, G(γ)≈G′(γ<sub>n</sub>)(γ−γ<sub>n</sub>), so the band width shrinks approximately in proportion to the distance in height from the zero. The sign of G′ sets the order of the colors. The well in (17.19) deepens at the same height because its depth depends on −log|ξ|.','small')
    screenshot=assets/'live-signed-squeeze-second-zero.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=500,height=500*hh/w))
    p('Figure 8m. Live scan with the second crossing selected. The plum band approaches the gold pinch and the teal band opens on the opposite side. The right panel shows the local sign reversal and the three brackets detected by the scan.', 'caption')
    p('The torus fixes the position and orientation of the display. The integral supplies the signed quantity that drives the band. The gold point is snapped to the refined numerical crossing for display. A finite sign scan can miss crossings between samples and can miss zeros where the sign stays the same. This method examines zeros along the chosen critical line.','small')

    page('17.11. Why x=1/2 is the fixed fold')
    p(bold('Reflection at a fixed height.')+' The completed zeta function satisfies ξ(s)=ξ(1−s) and ξ(conj(s))=conj(ξ(s)), where conj denotes complex conjugation. The latter identity follows from the real coefficients of the zeta series, the conjugation symmetry of its completion factors, and analytic continuation. Composing the two symmetries reflects the real coordinate while keeping the height γ fixed.')
    eq('s=x+iγ, &nbsp; 1−conj(s)=(1−x)+iγ, &nbsp; ξ(1−x+iγ)=conj[ξ(x+iγ)]. &nbsp; (17.30)')
    p('The fixed points of this reflection satisfy x=1−x, so x=1/2 at every γ. Write δ=x−1/2 for the horizontal offset. At a fixed height the real part of ξ is even in δ, the imaginary part is odd, and the magnitude is even. In particular, the imaginary part vanishes at δ=0.')
    eq('Ξ(γ)=ξ(1/2+iγ)=conj[ξ(1/2+iγ)]. &nbsp; (17.31)')
    p(bold('The fixed line becomes the gold fold.')+' In the fold-well torus of Section 17.7, the meridian angle is u=πδ. Reflection sends u to −u and keeps the revolution angle v fixed. The paired points lie at the same radial distance from the torus axis and at opposite vertical coordinates. On the displayed strip, the fixed line δ=0 maps to the gold outer equator u=0. The lattice parameter a in Section 17.10 sets the height through Γ(a), and v=2πΓ(a)/42 places that height around the ring.')
    p(bold('A local model of the squeeze and sign flip.')+' Near a simple critical-line zero s<sub>n</sub>=1/2+iγ<sub>n</sub>, let η=γ−γ<sub>n</sub> and b<sub>n</sub>=Ξ′(γ<sub>n</sub>) be its nonzero real slope. Since Ξ′(γ)=iξ′(1/2+iγ), the first-order expansion is')
    eq('ξ(1/2+δ+i[γ<sub>n</sub>+η])=b<sub>n</sub>η−ib<sub>n</sub>δ+O(δ<super>2</super>+η<super>2</super>). &nbsp; (17.32)')
    p('Across the fold, the leading imaginary term reverses as δ changes sign. Along the fold, δ=0 and the real value changes sign as η crosses zero. To first order the magnitude is |b<sub>n</sub>|√(δ<super>2</super>+η<super>2</super>), which connects the deepening of the logarithmic well to the vanishing width of the live band. The band’s sign places teal above or plum below the gold equator. A positive b<sub>n</sub> gives plum to teal as height increases, as at the second zero in Figure 8m.')
    p('The symmetry makes a real sign test possible on the fold. It also pairs any off-line zero at x+iγ with a zero at (1−x)+iγ. The Riemann hypothesis asks whether such off-line pairs occur among the nontrivial zeros.','small')
    p('Source for the functional equation and completion. <a href="https://dlmf.nist.gov/25.4.E3" color="#267d80">NIST Digital Library of Mathematical Functions, equations 25.4.3–25.4.4</a>.','small')

    page('17.12. The torus squeeze and the odd remainder projection')
    p(bold('The same zero in the well and the explicit formula.')+' Let ρ<sub>n</sub>=1/2+iγ<sub>n</sub> be a simple zero and write s−ρ<sub>n</sub>=δ+iη, with η=γ−γ<sub>n</sub>. Factor ξ(s)=(s−ρ<sub>n</sub>)g<sub>n</sub>(s), where g<sub>n</sub> is analytic and nonzero near ρ<sub>n</sub>. The slope b<sub>n</sub> in (17.32) satisfies |b<sub>n</sub>|=|g<sub>n</sub>(ρ<sub>n</sub>)|.')
    eq('|ξ(s)|<font name="MathSymbols">∼</font>|b<sub>n</sub>|√(δ<super>2</super>+η<super>2</super>), &nbsp; ξ′(s)/ξ(s)=1/(s−ρ<sub>n</sub>)+g<sub>n</sub>′(s)/g<sub>n</sub>(s). &nbsp; (17.33)')
    p('The magnitude gives the local squeeze. The logarithmic derivative gives a pole of residue 1 at the same point. Multiplying by K<sub>a</sub>(s)exp(isx), with K<sub>a</sub> regular there, gives the residue K<sub>a</sub>(ρ<sub>n</sub>)exp(iρ<sub>n</sub>x) used in the kernel-lattice paper’s zero-sum. The magnitude coefficient |b<sub>n</sub>| sets the rate of narrowing. The residue weight is set by the kernel. A zero of multiplicity m contributes residue m in ξ′/ξ.')
    p(bold('Projecting the explicit formula.')+' In the kernel-lattice paper, x is the sampling variable in the explicit formula. Its remainder η<sub>a</sub>(x) collects the terms outside the nontrivial-zero sum. The odd remainder projection extracts the part that changes sign under x↦1−x.')
    eq('P<sub>odd</sub>F(x)=[F(x)−F(1−x)]/2, &nbsp; η<sub>a,odd</sub>=P<sub>odd</sub>η<sub>a</sub>. &nbsp; (17.34)')
    eq('A<sub>a</sub>=Z<sub>a</sub>+η<sub>a</sub>, &nbsp; P<sub>odd</sub>A<sub>a</sub>=P<sub>odd</sub>Z<sub>a</sub>+η<sub>a,odd</sub>. &nbsp; (17.35)')
    p('For one zero term the projection is iK<sub>a</sub>(ρ)exp(iρ/2) sin[ρ(x−1/2)]. This exhibits the reflected oscillation before the contributions are summed. When the full transform is even on the sampled pairs, (17.35) gives P<sub>odd</sub>Z<sub>a</sub>=−η<sub>a,odd</sub> on those pairs.')
    p(bold('Evaluating the projection across the lattice.')+' At x<sub>n</sub>=(n+r)/(2a), evaluate the remainder at both x<sub>n</sub> and 1−x<sub>n</sub>. The second point has index 2a−2r−n in the same offset lattice if 2a−2r is an integer. Otherwise, use the reflected lattice of offset given by the fractional part of 2a−r. The projection always vanishes at x=1/2. Vanishing across the lattice requires equality of the two remainder values at every sampled pair.')
    p('On the torus, the odd part under horizontal reflection has leading term −ib<sub>n</sub>δ, while the real term b<sub>n</sub>η drives the sign flip along the fold. This is a local parity statement. The remainder projection (17.34) applies to the full explicit-formula remainder. Their shared reflection connects the constructions, and (17.33) explains how the zero enters the spectral sum.','small')
    p('In a residue calculation using the completed ξ′/ξ, the completion factors cancel the singularities at 0 and 1 and the trivial-zero singularities. If these pieces are tracked separately via ζ′/ζ and the completion factors, their cancellations belong in the bookkeeping before the projection.','small')
    p('Sources. Shaimaa Said Soltan, <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80"><i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i></a>, §5.6, equations (4.8)–(4.9), and §14.4. <a href="https://dlmf.nist.gov/25.4.E4" color="#267d80">NIST, equation 25.4.4</a>.','small')

    page('17.13. Midpoint locking and height assignment for six zeros')
    p(bold('Theorem 10 fixes the horizontal coordinate.')+' With N<sub>a</sub>(x)=1, keep the two factors in the kernel-lattice paper, A=cot(ax) and B=cot(a(1−x)), and put S=√(AB) on the real principal square-root branch. Substitution into the full expression gives')
    eq('Φ(a,x)=AB+2A−S−A(A+1)=(S−A)(S+A−1). &nbsp; (17.36)')
    p('Midpoint locking is equality of the reflected factors A=B. For 0&lt;a&lt;π, both cotangent arguments lie on the same strictly decreasing branch, so equality forces x=1/2. To establish uniqueness for the full expression, take 0&lt;a≤π/2. On 0&lt;x&lt;1 both factors are positive and the addition formula gives AB=1+cot(a)(A+B)≥1. Thus S+A−1&gt;0 and S−A=A(B−A)/(S+A). The full expression changes from negative to positive across its unique midpoint zero.')
    p(bold('Theorem 11 assigns the vertical coordinate.')+' The sign scan in Section 17.10 selects a zero height γ<sub>n</sub>. Inverting Γ(a)=cot(a/2)[cot(a/2)+1] gives its principal parameter a<sub>n</sub>. The centered sampling offset r<sub>n</sub>=a<sub>n</sub> is valid for these six parameters. The lattice node indexed by m reflects to the node indexed by −m.')
    eq('x<sub>m</sub>=1/2+m/(2a<sub>n</sub>), &nbsp; ρ<sub>n</sub>=1/2+iΓ(a<sub>n</sub>), &nbsp; m an integer. &nbsp; (17.37)')
    table([
        ['Zero', 'Height Γ(aₙ)', 'Principal aₙ (rad)', 'Spacing 1/(2aₙ)'],
        ['1', '14.1347251417', '0.5896961646', '0.8478942717'],
        ['2', '21.0220396388', '0.4771012477', '1.0479955826'],
        ['3', '25.0108575801', '0.4349025520', '1.1496828375'],
        ['4', '30.4248761259', '0.3918520752', '1.2759917114'],
        ['5', '32.9350615877', '0.3756988970', '1.3308529889'],
        ['6', '37.5861781588', '0.3502864527', '1.4274031900'],
    ],[50,145,153,156],vertical_padding=3)
    p(bold('Extra cancellation in the full kernel.')+' For a=2, outside the uniqueness range above, the second factor S+A−1 is positive at the midpoint and tends to −1 as x approaches π/4 from below. It therefore vanishes between these points. Numerically, the extra root is x≈0.6011268953, with A≠B. This cancellation changes x at fixed a. The height stays Γ(a), while a periodic copy of that height comes from shifting a by 2kπ.','small')
    p('For the six parameters in the table, the kernel crosses zero horizontally at the common midpoint. The live ξ scan runs vertically along the gold fold and selects the heights at which its sign changes. Equations (17.36) and (17.37) connect those two operations.','small')
    p('Source. Shaimaa Said Soltan, <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80"><i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i></a>, Theorems 10 and 11, pp. 79–82.','small')

    page('17.14. Theorems 10–14 on the centered sampling lattice')
    p(bold('A special case of the shifted lattice.')+' Section 12.3.1 of the kernel-lattice paper allows samples (m+b)/α, where α is the lattice denominator. For the nth zero, take α=2a<sub>n</sub> and b=a<sub>n</sub>.')
    eq('(m+b)/α=(m+a<sub>n</sub>)/(2a<sub>n</sub>)=1/2+m/(2a<sub>n</sub>).')
    p('The shift b/α=1/2 centers the lattice, so reflection x↦1−x pairs m with −m on the same lattice. Below we use x<sub>n</sub>=(n+r)/(2a) as in Theorems 13 and 14, and t=x−1/2 for the centered harmonic coordinate.','small')
    table([
        ['Theorem', 'Role in the construction'],
        ['10', 'The reflected cotangent factors agree at x=1/2. In the range established in Section 17.13, the full kernel has a unique midpoint zero.'],
        ['11', 'The principal parameter a maps to Γ(a). The sign scan selects the zero heights, and inversion assigns one principal parameter to each.'],
        ['12', 'At fixed frequency, the harmonic equation gives a sine and cosine basis. Window length determines how many crossings a mode can have.'],
        ['13', 'At general frequency λₐ, reflection selects a cosine for the even part and a sine for the odd part under the harmonic model.'],
        ['14', 'The structural cancellation functional compares the integral of the even mode with the odd mode at the same half-coordinate.'],
    ],[69,435],vertical_padding=4)
    p(bold('When the lattice can detect the odd remainder.')+' With E(t)=A cos(λ<sub>a</sub>t) and O(t)=D sin(λ<sub>a</sub>t), sampling the odd part gives')
    eq('t<sub>n</sub>=(n+r−a)/(2a), &nbsp; O(t<sub>n</sub>)=D sin[λ<sub>a</sub>(n+r−a)/(2a)]. &nbsp; (17.38)')
    p('For the six centered lattices, r=a and t<sub>n</sub>=n/(2a). The midpoint sample vanishes for every D. If λ<sub>a</sub>/(2a) is outside π times the integers, the n=1 sample detects every nonzero D. If λ<sub>a</sub>/(2a) is an integer multiple of π, every centered sample vanishes even when D is nonzero. For example, λ<sub>a</sub>=2πa gives O(t<sub>n</sub>)=D sin(nπ)=0. With λ<sub>a</sub>=π, all six spacings in (17.37) give a detectable odd mode.')
    p(bold('What the cancellation condition fixes.')+' For the half-coordinate in Theorem 14, retaining both amplitudes gives')
    eq('D<sub>a</sub>(t)=∫<sub>0</sub><super>t/2</super> E(u) du−O(t/2)=(A/λ<sub>a</sub>−D) sin(λ<sub>a</sub>t/2). &nbsp; (17.39)')
    p('With λ<sub>a</sub>&gt;0, cancellation throughout an interval of positive length forces D=A/λ<sub>a</sub>. Once the amplitudes match, the identity holds throughout the common domain of the harmonic model. A claim about a unique window requires a separate condition selecting that window. On the centered lattice the sine in (17.39) has phase λ<sub>a</sub>n/(4a), while the odd projection itself in (17.38) has phase λ<sub>a</sub>n/(2a).')
    p('The torus fold identifies the reflection midpoint. The live sign scan locates the pinch heights. The harmonic sampling test addresses a separate question: whether an odd remainder with the assumed frequency is visible at the sampled points.','small')
    p('Source. Shaimaa Said Soltan, <a href="https://doi.org/10.5539/jmr.v18n2p45" color="#267d80"><i>A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis</i></a>, Theorems 10–14, pp. 79–87, and §12.3.1, p. 90. The setup of Theorem 14 gives the 2a denominator. Its statement (B) and later proof use n/a. Equations (17.38)–(17.39) use the setup’s lattice.','small')

    page('17.14 continued. Reflected samples and a hidden odd harmonic')
    p('Both views use the first zero’s parameter a₁≈0.58969616 and the same reflected pair m=−1,+1. The gold point marks x=1/2, and the two colored points on that torus slice represent the unwrapped samples x≈−0.347894 and x≈1.347894. The two samples have equal cotangent-core values. The screenshots change only the frequency of the illustrated odd harmonic, whose amplitude is 1.','small')
    for mode, caption in (
        ('pi','Figure 8n. At λ=π, the reflected nodes sample opposite values, approximately −0.459875 and +0.459875, so the odd harmonic is visible on this lattice.'),
        ('alias','Figure 8o. At λ=2πa₁, the odd curve still oscillates between nodes. Every lattice dot lies on its zero line because the sampled phase is mπ.'),
    ):
        screenshot=assets/f'centered-lattice-{mode}.png'
        w,hh=ImageReader(str(screenshot)).getSize()
        story.append(Image(str(screenshot),width=500,height=500*hh/w))
        p(caption,'caption')
    p('To reproduce the comparison in <i>torus-color-scan.html</i>, select Centered lattice, choose the first detected height and sample pair 1, then change the Odd model setting.','small')

    page('17.15. Theorem 10 locking and the golden squeeze')
    p('The two crossings meet at the same torus point. Theorem 10 locks the blue transverse slice to the gold ring at x=1/2. The live sign scan then moves along that ring and identifies the heights where the colored band pinches to zero width.')
    p(bold('Across the fold.')+' At fixed a, the kernel residual in (17.36) is Φ=(S−A)(S+A−1), where A=cot(ax), B=cot(a(1−x)) and S=√(AB). For 0&lt;a≤π/2, the factor S+A−1 is positive and S−A has the sign of B−A. Thus Φ is negative for x&lt;1/2, zero at x=1/2 and positive for x&gt;1/2. The blue curve in the bottom row of each figure crosses zero at the gold midpoint at all three sampled heights.')
    p(bold('Along the fold.')+' The a slider sets γ=Γ(a)=cot²(a/2)+cot(a/2). The displayed locking range is γ≥2. On the gold ring, ξ(1/2+iγ) is real by the reflection and conjugation identities in Section 17.11. The demo computes its sign with the live theta-kernel integral from Section 17.10. The signed display width shrinks to zero at a detected crossing and reopens on the other side. Teal means positive and plum means negative.')
    p('The midpoint lock is present between zeros as well. The zero of ζ occurs at the shared point only when the live band pinches there, at ρ<sub>n</sub>=1/2+iΓ(a<sub>n</sub>). The scan starts from γ=0 and refines brackets with opposite signs using fresh evaluations. The three screenshot sequences use the refined heights and offsets of ±0.25 in γ.','small')
    screenshot=assets/'midpoint-lock-squeeze-1.png'
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=500,height=500*hh/w))
    p('Figure 8p. First zero, γ₁≈14.1347251417 and a₁≈0.5896961646. As height increases, the torus ribbon goes from teal to a gold pinch to plum. The middle plot shows the live sign crossing along the ring. The bottom plot shows the kernel lock across the ring.','caption')

    page('17.15 continued. The second and third golden pinches')
    p('In each sequence the blue dashed slice marks the active height. Its intersection with the gold ring is the locked midpoint. The outlined point marks the active band edge. At the detected zero the two points coincide.','small')
    for index, caption in (
        (2,'Figure 8q. Second zero, γ₂≈21.0220396388 and a₂≈0.4771012477. The flip reverses direction: plum → gold pinch → teal as γ increases. The transverse kernel still crosses from negative to positive through x=1/2.'),
        (3,'Figure 8r. Third zero, γ₃≈25.0108575801 and a₃≈0.4349025520. As at the first zero, the flip is teal → gold pinch → plum. The lower plot retains the same midpoint lock.'),
    ):
        screenshot=assets/f'midpoint-lock-squeeze-{index}.png'
        w,hh=ImageReader(str(screenshot)).getSize()
        story.append(Image(str(screenshot),width=500,height=500*hh/w))
        p(caption,'caption')
    p('To reproduce the sequence, open <i>torus-color-scan.html</i>, select <b>Lock &amp; squeeze</b>, and choose a detected height. Move the a slider on either side of it. The blue x slider probes the transverse residual at the same height.','small')

    page('17.16. The moving Z point inside the polynomial torus')
    p('The polynomial view extends the sign display from the surface into the tube. Write Z=(X,Y,W) for the moving spatial point and use tube radius 1 and major radius R=√(1+√2), as in the demo. At a fixed Cartesian Y, the torus polynomial is')
    eq('L<sub>Y</sub>(X,W)=(X²+Y²+W²+R²−1)²−4R²(X²+Y²). &nbsp; (17.40)')
    p('With d=√(X²+Y²), this factors as [(d−R)²+W²−1][(d+R)²+W²−1]. The second factor is positive since R&gt;1. Thus L<sub>Y</sub>&lt;0 inside the tube and L<sub>Y</sub>=0 on its surface. The outer gold ring is the circle d=R+1, W=0. Each rotating meridian disk displays its radial guide from the tube center to that ring.')
    p('The complex input stays on the critical line at s=1/2+iγ, with γ=Γ(a) as in Section 17.15. Let q(γ) be the scaled live evaluation of ξ(s), with the same sign as ξ. The display uses v=2πγ/42, r=0.64 and u=0.78 tanh(q/0.085), and places the point at')
    eq('Z(γ)=((R+r cos u)cos v, (R+r cos u)sin v, r sin u). &nbsp; (17.41)')
    p('The distance from Z to the tube center in the rotating section is always r, so Z stays in the region L<sub>Y</sub>&lt;0. Since |u|&lt;π/2, the sign of W follows the live sign of ξ. At a detected zero, u=0 in the display and Z lies on the gold guide inside the tube. The quartic gives the inside test, while the live sign sets the direction of motion across the guide.','small')
    for index, caption in (
        (1,'Figure 8s. First zero, γ₁≈14.1347251417. From left to right, Z moves from the teal side onto the gold guide and then to the plum side. The top row shows the torus, the middle row shows the live sign, and the bottom row shows the rotating meridian disk.'),
        (2,'Figure 8t. Second zero, γ₂≈21.0220396388. Z crosses from plum through gold to teal. The quartic remains negative throughout the crossing.'),
        (3,'Figure 8u. Third zero, γ₃≈25.0108575801. The direction returns to teal through gold to plum. Z meets the guide inside the tube at the same height where the surface ribbon pinches.'),
    ):
        if index==2:
            page('17.16 continued. Interior crossings at the second and third zeros')
            p('Each sequence holds the view fixed while γ increases from 0.25 below the refined crossing to 0.25 above it. Select Polynomial view and Play Z in the HTML demo to watch the scan from height 0.','small')
        screenshot=assets/f'polynomial-torus-crossing-{index}.png'
        w,hh=ImageReader(str(screenshot)).getSize()
        width=500 if index==1 else 465
        story.append(Image(str(screenshot),width=width,height=width*hh/w))
        p(caption,'caption')
