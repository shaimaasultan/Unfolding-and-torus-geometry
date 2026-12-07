"""First-zero observation, fitted preimage, and conformal torus angles.
Copyright (c) 2026 Shaimaa Said Soltan. MIT software; CC BY 4.0 research.
"""
from pathlib import Path
from reportlab.platypus import PageBreak, Image
from reportlab.lib.utils import ImageReader


def append_first_zero_sections(*, story, p, h, eq):
    def page(title):
        story.append(PageBreak())
        h(title)

    def bold(text):
        return '<font name="TNRB">'+text+'</font>'

    page('21.8. A near match in imaginary height')
    p('The earlier Scene 4 screenshot uses a=0.34 and b=0.39. It precedes the fitted preimage in Section 21.9 and illustrates a numerical near match in the imaginary part only.')
    screenshot=Path(__file__).resolve().parents[1]/'assets/session-screenshots/16-first-zero-near-height.png'
    w, height=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot), width=500, height=500*height/w))
    p('Figure 19. Author-supplied screenshot, reproduced without alteration. The readouts show Re Y approximately 20.43131397 and Im Y approximately 14.13339580. The independent x_c slider reads 0.5. A larger reproduction is Screenshot C.16.','caption')
    eq('Y≈20.43131397+14.13339580i,')
    eq('s₁≈0.5+14.13472514i. &nbsp; (21.22)')
    p('Here s₁ denotes the first nontrivial Riemann-zeta zero with positive imaginary part. The imaginary-height difference is approximately 0.00132934, but the real parts differ substantially. The independent slider x_c=0.5 does not set Re Y: the blue elliptic mapping depends on a,b.')
    eq('|ζ<sub>R</sub>(0.5+i Im Y)|≈0.00105427. &nbsp; (21.23)')
    p('In (21.23), ζ_R denotes the Riemann-zeta function, distinguished from the elliptic coordinate ζ. Thus the constructed value 0.5+i Im Y is near the known zero but is not a zero. This observation supplies no equality between Re Y and Re s₁, and no derivation of a relation between them. The full complex fit below is a separate construction.','small')

    page('21.9. A fitted preimage of the full first zero')
    p('For the same period ratio τ=i2<super>-1/4</super> and elliptic coordinate ζ=a+bτ, inversion of the elliptic mapping gives')
    eq('a≈0.4947523891518681, &nbsp; b≈0.3526111035101562,')
    eq('Y=℘′(ζ)≈0.5+14.13472514173469i. &nbsp; (21.24)')
    p('This fit matches both the real and imaginary parts of s₁. To construct it, start with the known value s₁, solve 4X³-g₂X-g₃=s₁², invert X=℘(ζ), choose the sign of ζ to match ℘′(ζ)=s₁, and reduce ζ modulo the period lattice. Of the available preimages, (21.24) selects the branch used for Z₁ in Sections 21.5-21.7.')
    p(bold('Precision of the calculation.')+' An independent 60-digit recalculation gives an absolute matching residual below 10<super>-58</super> using the unrounded fitted parameters. This is a numerical residual, not a certified error bound or an exact symbolic identity. The internal parameters begin')
    eq('a≈0.4947523891518681009547466457896010222789,')
    eq('b≈0.3526111035101561889547923109548677178597.')
    p('Using only the 16-decimal inputs in (21.24), the high-precision mathematical evaluation instead gives a residual approximately 8.90×10<super>-16</super>. GeoGebra uses its own finite-precision evaluation; neither its screenshot nor the rounded inputs demonstrate a 10<super>-58</super> match.')
    p('Enter these commands in GeoGebra’s Input field to bypass the sliders’ 0.01 steps:')
    eq('SetValue(a, 0.4947523891518681)')
    eq('SetValue(b, 0.3526111035101562)')
    p(bold('What this establishes.')+' This is a fitted preimage: the known zeta zero is supplied as the target and the elliptic map is inverted. The nonconstant meromorphic function ℘′ on the compact complex torus attains every finite complex value. Therefore the ability to fit this value alone does not derive or characterize Riemann-zeta zeros. An additional derivation selecting zero heights independently remains necessary.')

    page('21.10. The fitted point’s two torus angles')
    p('For the circular-tube torus used in this illustration, the tube radius is 1 and R=√(1+√2). The coordinate a determines revolution around the central axis directly:')
    eq('v=2πa≈178.110860°≈3.108620942211015 rad. &nbsp; (21.25)')
    p('The coordinate b is the normalized conformal meridian coordinate. It is not the geometric tube angle divided by 2π. On the branch 0&lt;b&lt;1/2 applicable to this point, the actual meridian angle is')
    eq('u=2 arctan[√((R+1)/(R-1)) tan(πb)],')
    eq('u≈153.825002°≈2.684752755174554 rad. &nbsp; (21.26)')
    p('Thus 360b≈126.939997° is the conformal phase, whereas approximately 153.825002° is the geometric meridian angle in the rendered torus. Away from this branch, the inverse-tangent expression needs the appropriate continuous branch or a two-argument angle convention.')
    p('These angle coordinates place the point on the embedded torus through')
    eq('P=((R+cos u)cos v, (R+cos u)sin v, sin u),')
    eq('P≈(-0.655966309, 0.021636173, 0.441114278). &nbsp; (21.27)')
    p('The same elliptic point can be represented by a+integer and b+integer; its torus position is unchanged. This periodic identification concerns the elliptic coordinate, not periodicity of the Riemann-zeta zero heights.')
    p(bold('Interpretation.')+' The two angles locate the fitted preimage of s₁ in the chosen torus geometry. They do not independently characterize the first zero. Figure 19 shows the earlier near-height observation; the later fitted coordinates describe Z₁ on the contour shown in Figure 18. These are distinct parameter choices and distinct levels of numerical agreement.')
