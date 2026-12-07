ORIGINAL COMPLEX FORMULA AND TORUS TRAJECTORY
Shaimaa Said Soltan, 2026. Construction CC BY 4.0; scripts MIT.

Open geogebra_original_formula_torus.ggb in GeoGebra Classic.
Use Play S, Pause, Restart, or drag S. Initial S=1, A=1, B=1.
This file uses the original formula directly, with no elliptic mapping,
critical-line contour, known-zero heights, or sampled quadrant clouds.

PLANAR FORMULA (left)
h(S)=S*ln(S)/pi, S>=1 in this animation.
q=A*h(S)
rho=exp(pi+B*sin(q))
Z=e*(A+i*B)+rho*exp(-i*q)
ReZ=e*A+rho*cos(q); ImZ=e*B-rho*sin(q).
The gray centre marks e*(A+i*B). The BLUE point is Z.
The pale planar curve is one phase cycle; the dark curve shows progress.
A and B are fixed parameters while S animates. Editing either changes the
chosen frame point and regenerates its analytic trace.

TORUS LIFT (right)
The supplied planar formula has one phase, so an extra rule is needed to
place it on a torus with two angles. This file explicitly chooses
u=q=A*h, v=h and removes the planar centre shift.
P=((R+r*cos(q))*cos(h),(R+r*cos(q))*sin(h),-r*sin(q)).
The minus sign follows the imaginary direction of exp(-i*q).
The point always lies on the displayed surface.

Normal circular torus checkbox ON (default): r=1 and R=3.
This normalizes the original radial factor and displays phase on a standard
ring torus. The original varying rho remains visible in the planar view
and readout. In this mode changing B does not change the torus point's
position at a fixed A,S; its radius information is not encoded there.

Checkbox OFF: r=exp(B*sin(q))=rho/exp(pi), R=exp(abs(B))+1.
The corresponding surface is
T(u,v)=((R+exp(B*sin(u))*cos(u))*cos(v),
        (R+exp(B*sin(u))*cos(u))*sin(v),
        -exp(B*sin(u))*sin(u)).
It carries the original varying radius, scaled uniformly by exp(pi), and
is generally deformed when B is nonzero. R exceeds the maximum tube radius,
so the central opening remains clear. Zoom out for large absolute B.

The blue torus point starts at (R+1,0,0). Orange marks that start.
Pale blue is the path h=0..2pi; dark blue is the path traversed so far.
At S=1 the partial path has zero length, so only the point may be visible.
For integer A, h advancing by 2pi returns the point on this chosen lift.
The planar point returns whenever q advances by 2pi, but the lifted point
also requires v=h to return modulo 2pi. Noninteger A need not close at h=2pi.
At A=0 the planar point is constant, while v=h still moves the lifted
point around a parallel. This is a consequence of the stated extra lift
rule, not motion inferred from the constant planar point.

The native sliders, curves and animation do not require embedded JavaScript.
356 independent formula, point-on-surface, and return checks are recorded
in output/data/original_formula_torus_verification.json (data/ in GitHub).
Generator: scripts/create_original_formula_torus.py.
