SECTION 21: TORUS PERIODS, LOGARITHMIC WRAPPING AND E SQUARED
Author: Shaimaa Said Soltan
Construction and guide: CC BY 4.0. Generator: MIT.

Open geogebra_hodge_periods_E2.ggb in GeoGebra Classic with 3D support.
The file opens a 2D explanatory panel and a linked 3D view.
Use the sliders at the TOP of the Algebra panel on the left. If necessary,
scroll that panel upward. The scene slider also appears above the 2D panel.

SCENES (the corrected file starts at scene=4)
0 - Periods. The orange meridian and teal parallel generate the two periods.
    Blue is the reduced lift zeta=a+i*tau_height*b. Purple is the same point
    with lift zeta+n+k*tau. At n=k=0 the markers coincide.
    Change a,b to move the point on the torus; change n,k to change its lift
    without changing its torus position. The lattice grid is a finite excerpt.
1 - Logarithmic wrapping. w=exp(2*pi*i*zeta), Q=exp(2*pi*i*tau).
    A shift n changes phase by 2*pi*n; a shift k multiplies raw w by Q^k.
    The blue point shows w/Q^k, so the displayed quotient representative stays
    fixed when n or k changes. The orange point shows only its unit angular
    phase. Inspect raw_radius, quotient_radius and wrapping_error in Algebra.
    This quotient uses both lattice periods; it is not just principal Arg.
2 - Algebraic cycles on E x E. The diagram is the real slice beta1=beta2=0,
    with coordinates (alpha1,alpha2); it does not render the entire 4D space.
    cycle=0: independent pair, alpha1=a, alpha2=b.
    cycle=1: D1={O} x E, so alpha1=0.
    cycle=2: D2=E x {O}, so alpha2=0.
    cycle=3: diagonal P1=P2, so alpha1=alpha2=a; b is inactive in this scene.
    The two smaller 3D tori show the factors separately at a common reduced
    display scale. Their displayed origins are outer-equator points.
    The left square has identified opposite edges; D1,D2 are drawn on one
    representative edge each. The diagonal meets them at the same quotient
    point even though some representatives lie at different square corners.
    det_J=2 shows independence. Dimension three comes from the cited non-CM
    Neron-Severi computation and Lefschetz theorem in the paper, not animation.
3 - Elliptic cubic. The plotted equation is y^2=4*x^3-g_2*x-g_3.
    Both real components are shown; x_c moves the orange point on the upper
    unbounded component. cubic_error checks substitution in the displayed
    numeric equation. Screen coordinates are (x/16,y/280-1), so the axes have
    different display scales. No assertion of an isometry is made.
    These real points are a one-real-dimensional slice of the complex curve.
    The point at infinity is part of the projective curve and is not plotted.
    The orange point is still the independent real-branch illustration.
    A BLUE mapped point now appears when both mapped coordinates are real.
    For example, set b=0 and a=0.25: blue is the actual mapped lower-branch
    point, while orange remains controlled by x_c. For general b use scene 4.
4 - ACTUAL LINKED MAP. The blue torus point has zeta=a+b*tau modulo Lambda.
    The left blue point displays X=wp(zeta), and the right blue point displays
    Y=wp'(zeta). Together they show the four real coordinates of the same
    point on the complex elliptic cubic. Change a or b to move all blue points.
    The raw coordinates x_re,x_im,y_re,y_im are shown numerically. The panels
    preserve complex direction but compress radius for visibility:
       X panel: 0.7*X/(16+|X|), translated vertically by -0.85;
       Y panel: 0.7*Y/(180+|Y|), translated by 2-0.85*i.
    These are display transformations, not new elliptic-curve coordinates.
    A complex pair generally does NOT lie on the real-locus plot in scene 3;
    projecting to (Re X,Re Y) would not give a point on that real cubic.
    At the lattice origin, the map has the projective value O=[0:1:0].
    For distance <=1e-6 from the reduced origin, the affine blue markers are
    hidden and an infinity notice appears. Placeholder zero readouts in this
    excluded neighborhood are not a finite value of the Weierstrass function.

EXACT TORUS AND COMPLEX STRUCTURE
Choose the circular-tube case B=0 with normalized tube radius r0=1 and
R=sqrt(1+sqrt(2)). The period ratio induced by this surface metric is
tau=i/sqrt(R^2-1)=i*2^(-1/4), and Lambda=Z+tau*Z.
The parameter a is v/(2*pi). The parameter b is the normalized conformal
meridian coordinate xi/(2*pi*tau_height), not simply u/(2*pi).
The generator implements the exact inverse meridian transformation:
u=2*atan(sqrt((R+1)/(R-1))*tan(pi*b)), with the continuous branch correction.
Special values b=0,1/2,1 give u=0,pi,2*pi.

This is an exact non-CM example: tau has algebraic degree four (its reciprocal
satisfies the irreducible polynomial X^4-2). It is not imaginary quadratic.
Thus End(E)=Z and the three divisor classes in scene 2 form the basis used
in Theorem 21.1. Arbitrarily changing the fixed period ratio would require
rechecking the CM case and recomputing the cubic coefficients.

POLYNOMIAL COEFFICIENTS
The generator computes the Weierstrass lattice invariants at 50-digit working
precision using theta constants for the exact chosen tau, then stores double
precision approximations in the GeoGebra file:
g_2 approximately 295.39848401652577
g_3 approximately -570.3746811973311
These coefficients arise from the periods, not a fit to Cartesian torus data.
The surface is drawn in R^3, whereas x,y on the cubic are complex algebraic
coordinates. The analytic uniformization connects them through the lattice.
The corrected file evaluates the full complex Weierstrass map at the moving
torus point. x_c remains a separate control for comparison on the real cubic.

ACTUAL MAPPING IMPLEMENTATION
The file evaluates a 20-term Fourier expansion after reducing the lift to
the centered cell, |Im zeta|<=Im(tau)/2. With Q=exp(2*pi*i*tau):
  wp(zeta) = -pi^2/3 + pi^2/sin(pi*zeta)^2
      + 8*pi^2*SUM[n*Q^n/(1-Q^n)*(1-cos(2*pi*n*zeta)), n>=1].
The derivative is evaluated by differentiating the same series. The script
serializes their real and imaginary parts as native GeoGebra expressions.
No browser callback, online service, plugin, or independent x slider is used
for the blue map. The numerical approximation is compared against independent
50-digit Jacobi-function evaluations in the generator.
See NIST DLMF 23.8: https://dlmf.nist.gov/23.8 .

map_relative_error tests the complex residual
  |Y^2-4X^3+g_2*X+g_3| /
  (1+|Y|^2+4|X|^3+|g_2|*|X|+|g_3|).
It is a numerical consistency diagnostic, not a proof or an absolute error
bound. Changing integer lifts n,k preserves the reduced input to the map.

PROOF AND SCOPE
See Section 21, PDF pages 48-52 of the current local paper. The file illustrates
an established rational Hodge result for E^2, not the general Hodge conjecture.
The meridian/parallel loops are real homology cycles, not the algebraic
divisors D1,D2,Delta. Those divisors live on the product E x E.
The three divisor classes have intersection matrix
  0 1 1
  1 0 1
  1 1 0
with determinant 2. Non-CM gives dim Hdg^1(E^2)=3, hence spanning; the whole
surface and a point handle codimensions zero and two. The CM case needs an
additional endomorphism graph, as explained in the paper.

VERIFICATION
scripts/create_hodge_geogebra.py generates the file and runs 1157 checks of
the conformal meridian relation, lift invariance, Weierstrass cubic identity,
nonzero discriminant and intersection determinant. The additional mapping
checks evaluate the very expressions serialized into GeoGebra and compare
both complex coordinates against independent special-function evaluations,
the complex cubic equation and integer-lift invariance. The earlier four
scenes were opened and inspected in GeoGebra; the corrected mapping scene
requires the updated file to be loaded rather than the earlier open copy.
These checks are numerical consistency tests, not proofs of the cited theorems.

Sources: NIST DLMF 23.3 and 23.20; Milne, Shimura Varieties and Moduli,
PDF pp. 6 and 44; Deligne, The Hodge Conjecture, pp. 1-2; Bauer and Schulz,
Seshadri constants on the self-product of an elliptic curve (2008), Sections 2,4.
