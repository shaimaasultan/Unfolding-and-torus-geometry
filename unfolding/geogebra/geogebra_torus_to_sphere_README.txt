TORUS TO SPHERE - GeoGebra 3D
Author: Shaimaa Said Soltan

Open geogebra_torus_to_sphere_3D.ggb in GeoGebra Classic / 3D Calculator.

Controls
m: 0 = original Section 17 torus; 1 = exact sphere.
stage: jumps to m = 0, 0.4, 0.8, 1. Manual changes to m do not update stage.
B: initial meridian deformation (-1 to 1).
a: scale, r_0 = a exp(pi).
g: initial major-radius gap.
u_0, v_0: meridian and parallel selections.
A, S: drive the tracked point with U=A h(S), V=h(S), h=S ln(S)/pi.
Use the 3D zoom controls to enlarge the sphere after shrinking the torus.

Morph equations (a separate extension of Section 17)
b_eff = (1-m) B
R_M = (1-m) r_0 (exp(abs(B)) + g)
rho(u) = r_0 exp(b_eff sin(u))
T(u,v) = ((R_M+rho cos(u))cos(v),
          (R_M+rho cos(u))sin(v), rho sin(u))

At m=0, this equals the original surface. At m=1, R_M=0,
b_eff=0, and x^2+y^2+z^2=r_0^2 exactly. A native sphere replaces the
surface rendering at this endpoint. The limiting full-angle parametrization
covers the sphere twice; it is not a one-to-one torus parametrization there.

The intermediate family can pinch and self-intersect. This does not establish
that a regular embedded torus is topologically a sphere. safe_gap>0 is a
sufficient torus guarantee; safe_gap<=0 alone does not classify the shape.
For B=0, the standard ring torus reaches its horn stage at
m = 1 - 1/(1+g), then a spindle stage before the sphere endpoint.

sphere_error is x(P)^2+y(P)^2+z(P)^2-r_0^2; at m=1 it is zero
for every A and S, up to floating-point error. It need not vanish elsewhere.

Validation: 601 independent numerical checks passed. Opened natively in
GeoGebra; m=0, 0.4, 0.8, 1 and the stage jump controls were checked.
Original geogebra_section17_torus_3D.ggb preserved.

Construction: CC BY 4.0. Generator: MIT. Cite the project:
Shaimaa Said Soltan (2026), Unfolding and torus geometry.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry
