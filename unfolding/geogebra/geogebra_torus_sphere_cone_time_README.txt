UNIFIED TORUS, SPHERE AND CONE - TIME-DEPENDENT GEOMETRIC MODEL
Author: Shaimaa Said Soltan

File: geogebra_torus_sphere_cone_time_3D.ggb
Open in GeoGebra Classic / 3D Calculator.

CONTROLS
preset=0: original torus; preset=1: exact sphere; preset=2: exact cone.
A preset turns drive off and updates the manual controls.
The preset number is a jump control, not a live indicator after other edits.
drive=0: manual geometry. m_0 controls progress; eta_0 is sphere(0)/cone(1) blend.
drive=1: m and eta follow the clock t_c. Animate t_c with its Play button.
omega sets the clock modulation frequency.
B,a,g: starting torus deformation, size, and major-radius gap.
height,width: cone height and base radius, in units r_0.
u_0,v_0: the orange meridian and teal parallel selections.
A controls the marked point's phase. S=1+t_c, h=S ln(S)/pi, U=A h, V=h.
The time law is a chosen kinematic driver, not a solved physical equation.
tension_ratio=tension_floor+(1-m)^2 is T_s/T_0 for an optional effective law.
It has not been used to solve the deformation or the marked point's motion.
Use the 3D zoom controls to enlarge smaller endpoint shapes.

UNIFIED GEOMETRY
Use u,v modulo 2pi. For fixed instantaneous controls:
r_0 = a exp(pi)
R_start = r_0 [exp(abs(B))+g]
R_c = width*r_0, H_c = height*r_0
k(u) = (1-cos(u))/2
rho(u) = r_0 exp(B sin(u))
rho_m(u) = r_0 exp((1-m)B sin(u))

Sphere-directed meridian (exactly the previous sphere morph):
d_S = (1-m)R_start + rho_m cos(u)
z_S = rho_m sin(u)

Cone-directed meridian (exactly the previous cone morph):
d_C = (1-m)[R_start+rho cos(u)] + m R_c k(u)
z_C = (1-m)rho sin(u) + m H_c[1-k(u)]

Blend using 0<=eta<=1:
d = (1-eta)d_S + eta d_C
z = (1-eta)z_S + eta z_C
T(t,u,v) = (d(t,u)cos(v), d(t,u)sin(v), z(t,u))
X(t,u,v) = (c t, T(t,u,v))

Each control may be prescribed as a suitable time function. In the saved example,
m(t)=(1-cos(omega*t))/2 and eta(t)=(1-sin(omega*t/2))/2 in driven mode.
At t=0 the image is a torus; at pi/omega it is a sphere; at 2pi/omega
it returns to a torus; at 3pi/omega it is a cone; at 4pi/omega it is a torus.
Slider animation may sample near rather than exactly at these times. The presets
select the exact endpoints. The whole prescribed geometric cycle has period
4pi/omega, but the separate S=1+t marked-point law need not return with it.
This chosen periodic geometry does not prove periodic free-string dynamics.

LIMITS AND ENDPOINTS
m=0: both branches coincide with the original torus for every eta.
m=1,eta=0: x^2+y^2+z^2=r_0^2 (exact sphere).
m=1,eta=1: (x^2+y^2)/R_c^2=(1-z/H_c)^2, 0<=z<=H_c (exact cone).
The cone has an open base. Native sphere and separately parametrized cone
surfaces are used at the endpoints. The limiting full-u cone and sphere maps
are not one-to-one torus charts: the cone generator is retraced, and the sphere
is covered twice. Intermediate blends can pinch, fold, or self-intersect.
Thus this is not a smooth topology change within regular embedded torus slices.
The cone's apex is a genuine geometric singularity; sphere pole degeneracies
are removable with suitable sphere charts.

TIME-HISTORY METRIC (AMBIENT-INDUCED CHOICE)
This family has two surface coordinates plus time: a 2+1-dimensional history,
represented with four ambient coordinates. It is not a general 3+1 spacetime.
For the ambient interval -c^2 dt^2+dx^2+dy^2+dz^2, let subscripts t,u denote
partial derivatives holding the other coordinates fixed:
E = d_u^2+z_u^2
G = d^2
K = d_t*d_u+z_t*z_u
V^2 = d_t^2+z_t^2

ds_ind^2 = (-c^2+V^2)dt^2 + 2K dt du + E du^2 + G dv^2.

On a regular patch d!=0 and E>0, this metric is Lorentzian precisely when
V^2-K^2/E < c^2. A clock animation need not satisfy that speed condition.
Singular endpoints and noninjective maps require separate charts or a different
space; this formula does not remove those problems. Physical evolution laws,
matter/energy equations and quantum consistency have not been established.

VALIDATION
1780 checks cover seams, three endpoint identities, recovery of both previous
morph families, cone height range, and the induced metric/determinant/signature.
Opened natively in GeoGebra: initial torus, sphere and cone presets, and driven
clock mode were checked. Earlier GeoGebra files are unchanged.

LICENSE AND CITATION
Construction: CC BY 4.0. Generator script: MIT. Cite:
Shaimaa Said Soltan (2026), Unfolding and torus geometry.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry
