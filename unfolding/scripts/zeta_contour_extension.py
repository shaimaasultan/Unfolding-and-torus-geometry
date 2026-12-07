"""Sections 21.5 onward: fitted zero contour and related observations.
Copyright (c) 2026 Shaimaa Said Soltan. MIT software; CC BY 4.0 research.
"""
from pathlib import Path
import json
from reportlab.platypus import PageBreak,Image
from reportlab.lib.utils import ImageReader


def append_contour_sections(*,story,p,h,eq):
    root=Path(__file__).resolve().parents[1]
    data_dir=root/'output/data' if (root/'output/data').is_dir() else root/'data'
    data=json.loads((data_dir/'torus_zeta_contours.json').read_text(encoding='utf-8'))
    assert data['marker_branches']==[data['highlighted_branch']]*6
    assert data['max_relative_mapping_error']<1e-40
    screenshot=root/'assets/session-screenshots/15-green-contour-projected-loop.png'
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('21.5. Six fitted markers and their common contour')
    p('The subsequent GeoGebra illustration fixes the circular-tube torus r₀=1, B=0 and R=√(1+√2), with τ=i2<super>-1/4</super>. The labelled points Z₁,...,Z₆ are selected preimages of the first six known positive-height Riemann-zeta zeros under Y=℘′(ζ). Their labels here refer to these new fitted points, not the earlier frame-of-reference nodes with similar names.')
    eq('Y(ζ(T))=℘′(ζ(T))=1/2+iT, &nbsp; T∈ℝ. &nbsp; (21.17)')
    p('Fixing Re Y=1/2 gives a continuous level set on the torus. The known zero heights select six discrete markers on it; other heights on this contour generally do not give Riemann-zeta zeros. Inversion of the cubic (21.7), followed by Weierstrass uniformization, constructs the markers rather than predicting the zeros.')
    w,hh=ImageReader(str(screenshot)).getSize()
    story.append(Image(str(screenshot),width=500,height=500*hh/w))
    p('Figure 18. Author-supplied GeoGebra screenshot: the selected branch is green/teal and Z₁-Z₆ are colored markers. Here other_branches=1 also displays the other two sampled lifts in muted colors. The small green loop-shaped outline is a projection feature examined in Section 21.6. The original pixels are preserved; a larger reproduction is Screenshot C.15.','caption')
    p('The numerical continuation places all six selected markers on the same branch. An independent check integrates dX/dT=2i(1/2+iT)/(12X²-g₂); its maximum discrepancy at the six markers is below 4×10<super>-11</super>. This supports the sampled branch assignment and is not a proof concerning all zeta zeros.','small')
    p('File: geogebra_zeta_zeros_torus_contour.ggb. show_contour toggles the highlighted branch; other_branches reveals the other lifts; zero_focus=0 shows all markers and 1-6 isolates one. The original six-marker construction remains a separate file.','small')

    page('21.6. Why the green branch appears looped')
    p(bold('The small green loop is an apparent loop in the viewing projection.')+' Different parts of the spatial contour overlap on the screen. As T changes in (21.17), both torus angles u and v change, carrying the point around the tube and around the central axis. A nearer part can therefore pass in front of a farther part in the displayed view.')
    p('For an orthographic viewing direction represented by a unit vector n, the projected point is')
    eq('Π<sub>n</sub>(P)=P-(P·n)n. &nbsp; (21.18)')
    p('Distinct spatial points P,Q have the same projection whenever P-Q is parallel to n. This is an overlap in screen position, not equality in three-dimensional position. Rotating the torus changes n and separates the apparent crossing in depth. A perspective view can likewise place distinct points on the same viewing ray.')
    p(bold('Exact check against a finite self-intersection.')+' Let γ(T) be the torus point associated with one continued inverse branch ζ(T). The torus used here is embedded, and its elliptic identification is one-to-one modulo Λ. If γ(T₁)=γ(T₂), then ζ(T₁)-ζ(T₂)∈Λ. Periodicity of ℘′ gives')
    eq('1/2+iT₁=℘′(ζ(T₁))=℘′(ζ(T₂))=1/2+iT₂,')
    eq('hence T₁=T₂. &nbsp; (21.19)')
    p('Thus this exact branch cannot cross itself at two different finite T values. The argument concerns the specified inverse branch on the regular embedded torus; it is not a claim that every curve drawn on a torus is free of self-intersections. The rendered polyline is a sampled approximation to that exact branch.')
    p(bold('Why the curve extends beyond the six markers.')+' The green contour includes negative and positive T, while Z₁-Z₆ mark only six positive heights. The lower portion of the loop-shaped outline therefore includes points outside the marked sequence. Its appearance is not evidence that the six zeros alone generate an additional orbit.')
    p(bold('The gray pole is a separate limiting feature.')+' Near the lattice origin, ℘′(ζ) behaves as -2/ζ³. The contour approaches that torus point as |T| becomes large, but its affine Y coordinate is unbounded there. This limiting meeting does not establish a regular closed cycle through the pole.')
    p('The construction samples 1,613 points on each lift over -10⁶≤T≤10⁶ and joins consecutive samples by short segments. No segment is added to close either end at the pole. create_zeta_contour_torus.py records 2,460 high-precision node, conjugation and marker-membership checks; the separate ODE check corroborates the six-marker continuation. These calculations describe the model and its display, not a derivation of zeta-zero locations.','small')

    page('21.7. What the contour alignment establishes')
    p(bold('The six markers lie on a specific contour of the torus.')+' There is an exact reason for their alignment: each preimage was chosen to satisfy')
    eq('℘′(ζ<sub>n</sub>)=1/2+it<sub>n</sub>, &nbsp; n=1,...,6,')
    p('where t<sub>n</sub> is a known positive Riemann-zeta-zero height. Taking real parts gives')
    eq('Re ℘′(ζ<sub>n</sub>)=1/2. &nbsp; (21.20)')
    p('Thus the common level set, with the pole excluded, is')
    eq('C={ζ mod Λ : ζ mod Λ≠O, &nbsp; Re ℘′(ζ)=1/2}. &nbsp; (21.21)')
    p('All six markers are selected points of C, with different values of Im ℘′(ζ). Fixing the real part determines the contour; the six known imaginary parts determine the marked locations on it. This separates the geometry of the alignment from the additional condition of being a Riemann-zeta zero.')
    p(bold('Established exactly, by construction.')+' Every one of the six selected preimages belongs to the same level set C. This is an immediate consequence of its defining complex value, rather than a conclusion inferred only from the screenshot.')
    p(bold('Subsequently checked numerically.')+' The continuation and independent ODE comparison in Section 21.5 put all six selected markers on one connected branch. The earlier discussion listed this as still to check; the completed calculation now supplies numerical support for that branch assignment.')
    p(bold('Not established by these results.')+' The finite display does not show that this branch is a regular closed cycle through the pole, and no discrete-lattice structure for the marked positions has been proved. A finite collection of distinct plotted points is discrete as a set; that alone does not make it a lattice or an equally spaced orbit.')
    p('Figure 18 and the contour GeoGebra file implement the proposed next illustration: they draw Re ℘′(ζ)=1/2 through the markers. The contour contains a continuum of other points whose images are not zeta zeros. Consequently, displaying it explains why the six fitted points align, while leaving a derivation of zeta-zero heights as a separate mathematical question.')
    from first_zero_extension import append_first_zero_sections
    append_first_zero_sections(story=story,p=p,h=h,eq=eq)
