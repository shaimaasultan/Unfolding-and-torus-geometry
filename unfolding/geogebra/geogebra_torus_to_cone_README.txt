TORUS TO CONE - GeoGebra 3D
Author: Shaimaa Said Soltan

Open geogebra_torus_to_cone_3D.ggb in GeoGebra Classic / 3D Calculator.
m=0: original Section 17 torus. m=1: exact finite cone lateral surface.
stage jumps to m=0, 0.4, 0.8, 1; manual changes to m do not update stage.
height and width control the cone height and base radius in units r_0.
a sets r_0=a exp(pi). B and g control the starting torus.
u_0/v_0 select an orange meridian and teal parallel.
A and S drive the point using U=A h(S), V=h(S), h=S ln(S)/pi.
The base is open: this file constructs the lateral cone surface, not a filled solid.

Morph equations
rho(u)=r_0 exp(B sin(u))
R_start=r_0(exp(abs(B))+g)
k(u)=(1-cos(u))/2
H_c=height*r_0, R_c=width*r_0
d_m(u)=(1-m)[R_start+rho(u)cos(u)]+m R_c k(u)
z_m(u)=(1-m)rho(u)sin(u)+m H_c[1-k(u)]
T_m(u,v)=(d_m cos(v),d_m sin(v),z_m)

At m=0 this is exactly the starting torus. At m=1 the closed meridian
collapses onto a line segment, tracing it twice. The displayed endpoint instead
uses a standard cone parametrization without that retracing:
C(s,v)=(R_c s cos(v),R_c s sin(v),H_c(1-s)), 0<=s<=1.
Its apex is (0,0,H_c), its base rim has radius R_c at z=0, and
(x^2+y^2)/R_c^2=(1-z/H_c)^2, with 0<=z<=H_c.
The cone_error readout evaluates the difference between these two sides for P.
It is zero at m=1 up to floating-point error; it need not vanish during the morph.

This is a separate geometric morph law, not a regular change of topology within
the original embedded-torus family. The endpoint has an apex and a boundary rim.
The previous torus and torus-to-sphere files are unchanged.

Validation: 1260 independent numerical checks cover the original torus,
angular seams, cone equation, height range, apex and base rim. The file was
opened in GeoGebra and checked at m=0,0.4,0.8,1; the height slider was also checked.

Construction: CC BY 4.0. Generator: MIT. Cite:
Shaimaa Said Soltan (2026), Unfolding and torus geometry.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry
