CONTOUR THROUGH Z1-Z6 ON THE TORUS
Author: Shaimaa Said Soltan. Construction/data: CC BY 4.0; script: MIT.

Open geogebra_zeta_zeros_torus_contour.ggb in GeoGebra Classic with 3D support.
The original six-marker file is also retained separately.

CONTROLS (scroll the Algebra panel to its top)
show_contour = 1: draw the teal branch; 0: hide it.
other_branches = 1: also draw the other two sampled lifts in muted colors.
zero_focus = 0: show Z1-Z6; values 1..6 isolate the corresponding marker.
show_points = 1/0: show/hide the six markers.
With zero_focus=0 the angle and height readouts describe Z1.
Drag the surface to rotate it; zoom to separate nearby markers.

WHAT IS DRAWN
The torus has r0=1, B=0, R=sqrt(1+sqrt(2)) and complex period ratio
tau=i*2^(-1/4). The contour condition is Re wp'(zeta)=1/2.
It is parametrized by the target Y=0.5+i*T, with real T.
For each T solve 4*X^3-g2*X-g3=Y^2 and invert the Weierstrass map, keeping
the three roots continuously matched as T changes. Positive and negative
heights are related by complex conjugation for this real period lattice.

All six fitted markers belong to the same numerically continued branch
(branch 2 in the stored data). An independent ODE continuation check uses
  dX/dT = 2*i*(0.5+i*T)/(12*X^2-g2).
It agrees at all six markers, with maximum X discrepancy below 4e-11.

The file renders 1613 samples per branch as short polygonal segments.
The defining level equation holds at the computed nodes; the segments between
nodes are a display approximation, not an exact implicit-curve renderer.
Samples extend over -1,000,000 <= T <= 1,000,000. The largest adjacent spatial
sample distance is below 0.026 in the normalized torus coordinates.
The lattice origin O is marked in gray and is a pole of wp'. The finite arcs
approach O as |T| grows. No straight segment is added to close the gap.
Do not interpret their apparent meeting at O as a demonstrated regular
closed cycle: the finite-coordinate map is undefined at that pole.

WHY THE MARKERS ALIGN
Fixing Re Y=0.5 defines the contour. The known zeta-zero heights select six
points along it. Most other points on the contour are not zeta zeros.
Thus the branch membership is a useful geometric description, not a new
method for deriving zeros or proving the Riemann hypothesis.

VERIFICATION AND FILES
scripts/create_zeta_contour_torus.py generates this file and imports the
six-marker generator. It performs 2460 high-precision node, conjugation and
marker-membership checks, in addition to the six-marker generator's checks.
The inverse-map residual at the sampled positive-height nodes is below 6e-53
in the high-precision calculation. This is a numerical diagnostic.
The independent ODE check is recorded in the data when run separately.
output/data/torus_zeta_contours.json contains the three sampled branches and
marker membership (data/ in the local repository checkout).
output/figures/zeta_zero_torus_contour.png is a static preview.
