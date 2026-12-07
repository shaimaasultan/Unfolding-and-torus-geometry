LINKED COMPLEX LINE AND TORUS
Copyright 2026 Shaimaa Said Soltan. Construction CC BY 4.0; scripts MIT.

Open geogebra_complex_line_to_torus.ggb in GeoGebra Classic.
Left: complex Y plane with the vertical line Re(Y)=x_line.
Right: the numerical inverse contour Re(wp prime(zeta))=x_line on the fixed torus.
Move the visible x_line slider, initially 0.5; try 1, -1, or 0.
The slider ranges from -5 to 5 in steps of 0.05.
For an exact value, edit the slider definition or use SetValue(x_line, 1)
from GeoGebra Input when the Input bar is enabled.
The torus can be rotated independently with the usual 3D controls.

MODEL
Periods: 1 and tau=i*2^(-1/4). zeta=a+b*tau.
R=sqrt(1+sqrt(2)); tube radius 1.
v=2*pi*a; u=2*atan2(sqrt((R+1)/(R-1))*sin(pi*b),cos(pi*b)).
P=((R+cos(u))*cos(v),(R+cos(u))*sin(v),sin(u)).
All preimage components are shown, rather than selecting just one inverse branch.
The left line is in the mapped Y plane, not the period-coordinate zeta plane.
x_line=0.5 represents the critical-line target in the Y plane; the map itself
neither identifies nor predicts Riemann-zeta zeros.

NUMERICAL DISPLAY
Embedded offline JavaScript recomputes contours when x_line changes.
A periodic 160x160 parameter mesh finds crossings, refined by bisection
against a 20-term Fourier expansion of wp prime. Curve segments between
refined nodes are straight display approximations, not exact analytic arcs.
A tiny neighborhood of the affine pole is omitted; ends are not closed there.
For x_line=0, a 1e-10 displacement resolves exact mesh coincidences at the
critical level, so the zero-level picture is a limiting numerical view.
The finite left viewport does not truncate the contour in the right view.
191 independent Jacobi-elliptic checks at x=.5,1,-1,0,5 gave a maximum
sampled absolute real-part residual 2.58e-8. This is not a global error bound.
JavaScript must be enabled for live updates; initial contours are also stored
as native GeoGebra polylines, so the starting view loads directly.

SOURCES
scripts/create_linked_line_torus.py creates the native file and verifies samples.
scripts/linked_line_torus.js supplies the embedded contour algorithm.
output/data/linked_line_torus_verification.json records the numerical checks.
