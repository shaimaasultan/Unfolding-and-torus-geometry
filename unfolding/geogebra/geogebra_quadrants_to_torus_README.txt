FOUR QUADRANTS AND THEIR TORUS PREIMAGES
Open geogebra_quadrants_to_torus.ggb in GeoGebra Classic.
Orange I: ReY>0, ImY>0. Blue II: ReY<0, ImY>0.
Purple III: ReY<0, ImY<0. Green IV: ReY>0, ImY<0.
Checkboxes hide/show each quadrant region on BOTH views.
The large reference-target dots remain visible for comparison.
Large colored dots show the three distinct preimages of each sample target
Y=10+10i, -10+10i, -10-10i, 10-10i.
The slider still updates ReY=x_line. Initial x_line=0.
Colors classify the fixed quadrants of the mapped Y plane; they do not move
with the slider, and are not quadrants of the period-coordinate zeta plane.

The result tests the proposed interpretation rather than assigning one color
to each apparent loop by hand. A quadrant color occurs in multiple torus
patches. One finite generic Y value has three elliptic preimages: the cubic
4X^3-g2*X-g3=Y^2 has three roots, each corresponding to a torus point with
the specified sign of Y=wp prime(zeta). Hence this is not a one-to-one
identification of four visible circles with four quadrants.
The ReY=0 contour separates the positive and negative real halves. To
separate all four quadrants one also needs the boundary ImY=0.
Axes and the pole have no open-quadrant color.

Display: 18,816 point samples on the torus, not exact filled surface regions.
Straight contour segments approximate analytic arcs; the small pole
neighborhood is omitted. x=0 contours use the previously documented
1e-10 displacement for numerical branch resolution. Boundaries should not
be read as exact at the pixel scale. All colors are computed from the
elliptic map using a 20-term Fourier expansion. 156 independent checks
use Jacobi elliptic functions, including all 12 marked target preimages.
Model: tau=i*2^(-1/4), R=sqrt(1+sqrt(2)), circular tube radius 1.
Scripts: scripts/create_quadrant_torus.py and scripts/linked_line_torus.js.
Construction CC BY 4.0, software MIT; Shaimaa Said Soltan, 2026.
