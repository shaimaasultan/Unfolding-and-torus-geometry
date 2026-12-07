"""Section 21: torus periods, elliptic curves, and Hodge classes on E squared.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; research: CC BY 4.0.
"""
import math
from fractions import Fraction
import numpy as np
from reportlab.platypus import PageBreak


def verify():
    checks = 0
    rng = np.random.default_rng(2101)
    for _ in range(100):
        u,v,du,dv = rng.uniform(-3,3,4)
        b = rng.uniform(-1,1); r0 = rng.uniform(.5,2)
        R = r0*(math.exp(abs(b))+.5)
        rho = r0*math.exp(b*math.sin(u)); rhop = b*math.cos(u)*rho
        d = R+rho*math.cos(u)
        dp = rhop*math.cos(u)-rho*math.sin(u)
        zp = rhop*math.sin(u)+rho*math.cos(u)
        E = rho*rho*(1+b*b*math.cos(u)**2)
        assert abs(dp*dp+zp*zp-E)<1e-10; checks += 1
        dz = complex(dv,math.sqrt(E)/d*du)/(2*math.pi)
        assert abs((2*math.pi*d)**2*abs(dz)**2-(E*du*du+d*d*dv*dv))<1e-9
        checks += 1
        a,b0,c = [Fraction(int(k),7) for k in rng.integers(-20,21,3)]
        x,y,z = b0+c,a+c,a+b0
        assert ((y+z-x)/2,(x+z-y)/2,(x+y-z)/2)==(a,b0,c);checks += 1
    J=np.array([[0,1,1],[1,0,1],[1,1,0]])
    assert round(np.linalg.det(J))==2; checks += 1
    K=np.array([[0,1,1,1],[1,0,1,1],[1,1,0,2],[1,1,2,0]])
    assert round(np.linalg.det(K))==-4; checks += 1
    tau=complex(.17,1.2);Q=np.exp(2j*np.pi*tau)
    for m in range(-3,4):
        for n in range(-3,4):
            assert abs(np.exp(2j*np.pi*(m+n*tau))/Q**n-1)<1e-12;checks += 1
    return checks


def append_hodge_sections(*,story,p,h,eq,table):
    checks=verify()
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('21. From torus periods to an elliptic curve')
    p('This section identifies a fixed regular Section 17 torus with an elliptic curve, forms its Cartesian powers, and interprets lattice-compatible logarithmic wrapping as equations for algebraic cycles. The spanning statements below are established results in algebraic geometry, illustrated by the author\'s model; no proof of the general Hodge conjecture is claimed.')
    p(bold('Fix the regular geometry.')+' Let r₀&gt;0 and B be real, and choose R&gt;r₀ exp(|B|). Keep these controls constant while constructing the complex structure. Set')
    eq('ρ(u)=r₀ exp(B sin u), &nbsp; d(u)=R+ρ(u)cos u&gt;0,')
    eq('T(u,v)=(d(u)cos v,d(u)sin v,ρ(u)sin u). &nbsp; (21.1)')
    p('Its induced surface metric is ds²=E(u)du²+d(u)²dv², where E(u)=ρ(u)²[1+B²cos²u]. Define a dimensionless meridian coordinate and its full period by')
    eq('ξ(u)=∫<sub>0</sub><super>u</super> √E(s)/d(s) ds, &nbsp; L=ξ(2π)&gt;0,')
    eq('ζ=[v+iξ(u)]/(2π), &nbsp; τ=iL/(2π), &nbsp; Im τ&gt;0. &nbsp; (21.2)')
    p('Direct differentiation gives the conformal identity')
    eq('ds²=(2πd(u))²|dζ|². &nbsp; (21.3)')
    p('A full parallel increases v by 2π and ζ by 1. A full meridian increases u by 2π and ζ by τ. Hence the frame-of-reference angular identifications become')
    eq('ζ ~ ζ+m+nτ, &nbsp; m,n∈ℤ; &nbsp; Λ=ℤ+τℤ, &nbsp; E=ℂ/Λ. &nbsp; (21.4)')
    p('The meridian and parallel provide two independent periodic directions and intersect once. Independence means that their coordinates can vary separately; it does not mean that the cycles are disjoint. Their periods, together with the complex structure, define one elliptic curve E. The Cartesian product E²=E×E consists of two complete elliptic curves, rather than two separated cycles of one torus.')
    p('Here E denotes the elliptic curve, while E(u) denotes the metric coefficient. The origin O is the class ζ=0. The lattice generators use the complex structure obtained from the metric. This is a conformal identification, not an isometry to the flat quotient metric: the factor (2πd)² retains the curved surface geometry.')
    p('For B=0 the integral can be evaluated: L=2πr₀/√(R²-r₀²), so τ=ir₀/√(R²-r₀²). This gives a check against the circular-tube torus. The nonzero-B case uses the same integral definition, without fitting a cubic to the GeoGebra coordinates.')
    p('The construction uses regular torus states with d&gt;0. It is not applied through the sphere endpoint, pinches, or self-intersecting stages of Section 20. A moving point controlled by h(S) does not by itself determine the two-dimensional complex structure. The lattice/elliptic-curve correspondence is standard [H2].','small')

    page('21.1. Obtaining the polynomial relation from the periods')
    p('The lattice Λ fixes the Weierstrass function and its invariants. In the following sums λ ranges over nonzero lattice elements:')
    eq('℘(ζ)=1/ζ²+Σ<sub>λ∈Λ, λ≠0</sub>[(ζ-λ)<super>-2</super>-λ<super>-2</super>],')
    eq('g₂=60Σ<sub>λ∈Λ, λ≠0</sub>λ<super>-4</super>, &nbsp; g₃=140Σ<sub>λ∈Λ, λ≠0</sub>λ<super>-6</super>. &nbsp; (21.5)')
    p('These are lattice constructions, not arbitrary powers of the original torus. The function ℘ and its derivative are periodic under ζ↦ζ+λ. Near the origin their Laurent expansion begins')
    eq('℘(ζ)=ζ<super>-2</super>+(g₂/20)ζ²+(g₃/28)ζ⁴+O(ζ⁶).')
    p('Consider F=(℘′)²-4℘³+g₂℘+g₃. Substituting this expansion cancels its pole and constant term at zero. Periodicity gives the same cancellation at every lattice point. Thus F is an entire doubly periodic function: it is bounded on a period parallelogram and hence constant. Its limiting value at zero is zero. Therefore')
    eq('(℘′(ζ))²=4℘(ζ)³-g₂℘(ζ)-g₃. &nbsp; (21.6)')
    p('Set x=℘(ζ) and y=℘′(ζ). Their polynomial relation is')
    eq('y²=4x³-g₂x-g₃, &nbsp; Δ<sub>alg</sub>=g₂³-27g₃²≠0. &nbsp; (21.7)')
    p('The nonzero discriminant follows from a genuine rank-two lattice. The projective completion is the smooth cubic')
    eq('Y²Z=4X³-g₂XZ²-g₃Z³, &nbsp; [X:Y:Z]∈ℙ²(ℂ). &nbsp; (21.8)')
    p('The map ζ↦[℘(ζ):℘′(ζ):1] extends across the lattice class as O=[0:1:0], identifying ℂ/Λ with this elliptic curve. This last isomorphism is the standard Weierstrass uniformization theorem [H1-H2]. The cancellation argument explains the cubic identity; the uniformization theorem supplies the global identification.')
    p('The coordinates x,y here are complex algebraic coordinates. They are not the Cartesian coordinates of the three-dimensional rendering. In particular, raising the GeoGebra coordinates to p+iq does not replace this construction. The two periods determine Λ; Λ determines ℘, g₂ and g₃; these determine the cubic.')

    page('21.2. Cartesian powers and logarithmic wrapping cycles')
    p('For a positive integer N, use the Cartesian power X=E<super>N</super>. This is a smooth projective variety of complex dimension N and real dimension 2N. It is not a coordinate-wise power of the embedded torus. If V is a complex codimension-p algebraic subvariety of X, its cycle class lies in H<super>2p</super>(X,ℚ) and has Hodge type (p,p) [H3].')
    eq('Hdg<super>p</super>(X)=H<super>2p</super>(X,ℚ) ∩ H<super>p,p</super>(X). &nbsp; (21.9)')
    p('A rational algebraic cycle is a finite formal sum Σq<sub>j</sub>[V<sub>j</sub>], q<sub>j</sub>∈ℚ. Rationality concerns the coefficients, not rational coordinates of its points. The Hodge conjecture asks whether every class in (21.9) is a rational combination of such cycle classes.')
    p(bold('Exact wrapping condition.')+' For integer coefficients a₁,...,a<sub>N</sub>, not all zero, the relation')
    eq('Σ<sub>j</sub>a<sub>j</sub>ζ<sub>j</sub>∈Λ &nbsp; is equivalent to &nbsp; Σ<sub>j</sub>[a<sub>j</sub>]P<sub>j</sub>=O. &nbsp; (21.10)')
    p('The right side is the fiber over O of a nonzero algebraic group homomorphism E<super>N</super>→E. It is an algebraic divisor, possibly with multiple components. Integer coefficients ensure that changing any lift ζ<sub>j</sub> by a lattice element leaves the condition unchanged. Arbitrary real or complex coefficients generally do not descend to the quotient; additional allowed coefficients are elliptic-curve endomorphisms.')
    p('In multiplicative covering coordinates, put w<sub>j</sub>=exp(2πiζ<sub>j</sub>) and Q=exp(2πiτ), with 0&lt;|Q|&lt;1. Then E is analytically ℂ*/Q<super>ℤ</super>, and (21.10) becomes')
    eq('Π<sub>j</sub>w<sub>j</sub><super>a_j</super>∈Q<super>ℤ</super>. &nbsp; (21.11)')
    p('Indeed exp(2πiΣa<sub>j</sub>ζ<sub>j</sub>)=exp(2πi(m+nτ))=Q<super>n</super>. Conversely, equality to Q<super>n</super> implies Σa<sub>j</sub>ζ<sub>j</sub>-nτ∈ℤ. The change ζ↦ζ+1 is ordinary angular wrapping; ζ↦ζ+τ supplies the second period. This full lattice quotient, rather than only the principal logarithm, is the precise wrapping structure used here.')
    table([['Cycle in E²','Additive wrapping','Multiplicative wrapping'],['D₁={O}×E','ζ₁∈Λ','w₁∈Q^ℤ'],['D₂=E×{O}','ζ₂∈Λ','w₂∈Q^ℤ'],['Δ={(P,P)}','ζ₁-ζ₂∈Λ','w₁/w₂∈Q^ℤ']],[168,168,168])
    p('The diagonal is given algebraically by equality of the two projective elliptic-curve points; on the affine chart, x₁=x₂ and y₁=y₂. Its dimension is one complex dimension. The displayed multiplicative condition is a relation on analytic covering coordinates, not a claim that an infinite union in ℂ* is an algebraic equation there. Algebraicity is proved on E² by the group-law description.')

    page('21.3. Proof that the cycle classes span on E squared')
    p(bold('Theorem 21.1 (non-CM case).')+' Suppose End(E)=ℤ, so E has no complex multiplication. The three classes d₁=cl(D₁), d₂=cl(D₂), δ=cl(Δ) form a ℚ-basis of Hdg¹(E²). Together with the unit class and the point class they generate all rational Hodge classes on E².')
    p(bold('Proof: algebraicity and independence.')+' The three curves are algebraic by Section 21.2, hence their classes have type (1,1). Each pair of distinct curves meets transversely once, at (O,O). A fiber can be translated to a disjoint fiber, giving self-intersection zero. The diagonal has trivial normal bundle, isomorphic to the tangent bundle of E, so its self-intersection is also zero. Thus')
    eq('D₁²=D₂²=Δ²=0, &nbsp; D₁·D₂=D₁·Δ=D₂·Δ=1,')
    eq('J=((0,1,1),(1,0,1),(1,1,0)), &nbsp; det J=2≠0. &nbsp; (21.12)')
    p('Consequently these three classes are independent over ℚ. Independence alone does not yet establish spanning.')
    p(bold('Proof: dimension and spanning.')+' The standard computation of the Néron-Severi group of E×E gives rank NS(E²)=2+rank<sub>ℤ</sub>End(E). Here NS is the group of divisor classes modulo algebraic equivalence. The two fiber factors contribute two dimensions; the mixed component corresponds, using the principal polarization of E, to End(E)⊗ℚ. Thus the rank is three when End(E)=ℤ. Lefschetz\'s (1,1) theorem identifies NS(E²)⊗ℚ with Hdg¹(E²). These standard inputs give dimension three, so the three independent classes span [H3-H4].')
    eq('Hdg¹(E²)=ℚd₁+ℚd₂+ℚδ. &nbsp; (21.13)')
    p('The coefficients can be recovered explicitly. For α∈Hdg¹(E²), put s₁=α·d₁, s₂=α·d₂, s₃=α·δ. Solving the intersection system gives')
    eq('α=[(s₂+s₃-s₁)/2]d₁+[(s₁+s₃-s₂)/2]d₂')
    eq('&nbsp;&nbsp;&nbsp;&nbsp;+[(s₁+s₂-s₃)/2]δ. &nbsp; (21.14)')
    p('For codimension zero, Hdg⁰(E²)=ℚ·1 is represented by the whole surface. For codimension two, Hdg²(E²)=H⁴(E²,ℚ)=ℚ·cl{(O,O)}; the point class equals d₁ cup d₂ because the fibers meet transversely once. There are no other codimensions on this complex surface. This proves the stated rational Hodge result for E² under the non-CM hypothesis.')
    p('The dimension computation and Lefschetz theorem are explicitly invoked established results. The wrapping equations construct the curves; the intersection and dimension arguments prove spanning. This is an exposition of a known case, not a new proof of the general conjecture.','small')

    page('21.4. Complex multiplication, higher powers, and scope')
    p(bold('Do not assume a computed torus is non-CM.')+' The value τ in (21.2) determines whether E has complex multiplication. This occurs exactly when τ is imaginary quadratic. A finite numerical approximation to L or a rendered torus does not by itself establish either case.')
    p('If E has complex multiplication, rank<sub>ℤ</sub>End(E)=2 and dim Hdg¹(E²)=4. The three classes of Theorem 21.1 remain independent but no longer span. Choose a non-integer endomorphism β, and add its graph')
    eq('Γ<sub>β</sub>={(P,β(P)):P∈E}. &nbsp; (21.15)')
    p('The mixed components of the diagonal and this graph correspond to the independent endomorphisms 1 and β over ℚ. Together with the two fiber classes, their four divisor classes therefore span Hdg¹(E²). The point and unit classes handle the other codimensions as before. The graph is algebraic because β is an algebraic elliptic-curve endomorphism.')
    p('For the concrete square lattice Λ=ℤ+iℤ, β is multiplication by i. In the ordered basis D₁,D₂,Δ,Γ<sub>i</sub>, the intersection matrix is')
    eq('J<sub>CM</sub>=((0,1,1,1),(1,0,1,1),(1,1,0,2),(1,1,2,0)),')
    eq('det J<sub>CM</sub>=-4≠0. &nbsp; (21.16)')
    p('Here Δ·Γ<sub>i</sub>=2 because (i-1)P=O has two solutions; the other distinct pairings in the matrix are one. This gives an explicit four-class independence check. Extra endomorphisms preserve the period lattice; merely assigning arbitrary complex values to A or B does not produce them.')
    p(bold('Higher powers.')+' For every elliptic curve E and positive integer N, the rational Hodge ring of E<super>N</super> is generated by divisor classes, so the rational Hodge conjecture holds for these powers. We invoke this established theorem [H2, PDF p. 44]; the E² calculation illustrates it rather than proving it for all N. Lattice-compatible wrapping is a coordinate interpretation of selected algebraic relations, not an additional generation theorem.')
    p(bold('Relation to the author\'s model.')+' The construction begins with the regular torus and its two independent cycles. It does not infer algebraicity from a principal-argument cutoff, an e^π amplitude, a single synchronized trajectory, or a sphere/cone deformation. It supplies a precise mathematical connection to a known Hodge setting while leaving the general conjecture untouched.')
    p('[H1] NIST DLMF, §§23.2-23.3 and 23.20: <link href="https://dlmf.nist.gov/23.3" color="#245e84">Weierstrass invariants and cubic identity</link>; <link href="https://dlmf.nist.gov/23.20" color="#245e84">elliptic-curve correspondence</link>. [H2] J. S. Milne, <i>Shimura Varieties and Moduli</i> (2010), PDF pp. 6, 44: <link href="https://www.jmilne.org/math/xnotes/svh100.pdf" color="#245e84">lattices and the known Hodge theorem for E^N</link>.','small')
    p('[H3] P. Deligne, <i>The Hodge Conjecture</i>, pp. 1-2: <link href="https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf" color="#245e84">cycle classes and Lefschetz (1,1)</link>. [H4] T. Bauer and C. Schulz, <i>Seshadri constants on the self-product of an elliptic curve</i> (2008), §§2,4: <link href="https://arxiv.org/abs/0806.4488" color="#245e84">fiber/diagonal basis and CM graph classes</link>.','small')
    p(f'hodge_elliptic_extension.py checks {checks} coordinate, wrapping, intersection-matrix, and exact rational coefficient identities. These checks do not independently prove the cited uniformization, Néron-Severi, or Hodge-generation theorems.','small')

    from zeta_contour_extension import append_contour_sections
    append_contour_sections(story=story,p=p,h=h,eq=eq)
