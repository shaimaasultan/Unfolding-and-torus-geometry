UNIFIED TORUS, SPHERE AND CONE - WITH AN EINSTEIN-DETERMINED GRAVITY DRIVE
Author: Shaimaa Said Soltan
AI assistance: Anthropic Claude (gravity-drive equations, generator, verification).
Copyright (c) 2026 Shaimaa Said Soltan. Construction: CC BY 4.0. Generator script: MIT.

File: geogebra_torus_gravity_drive_3D.ggb
Built from: geogebra_torus_sphere_cone_time_3D.ggb (Shaimaa Said Soltan, CC BY 4.0),
            copied unchanged into source/. All its objects, presets and modes are kept.
Generator:  ../scripts/create_gravity_drive_geogebra.py
Background: ../TORUS_QUANTUM_GRAVITY.md, Sections 3.2-3.3.

WHAT IS NEW
The drive slider now has three settings:
  drive=0  manual geometry (unchanged)
  drive=1  prescribed clock m(t_c), eta(t_c) (unchanged)
  drive=2  GRAVITY: the vacuum 2+1 Einstein solution on the torus

In gravity mode, m = eta = 0, so the surface is the regular Section 17 torus with
deformation B. Its major radius is no longer chosen with g: Einstein's equations fix it.

  sigma    = t_c - 2 pi                    log cosmic time, sigma = ln(kappa t)
  t_cosmic = exp(sigma)                    cosmic time (units 1/kappa)
  tau_2    = exp(sigma)                    Im tau of the Einstein solution tau = i e^sigma
  y_rep    = exp(-abs(sigma))              equivalent modulus with Im tau <= 1 (tau -> -1/tau)
  R_grav   solves  tau_2(R,B) = y_rep,  with
           tau_2(R,B) = (1/2pi) Integral_0^2pi rho sqrt(1+B^2 cos^2 u)/(R+rho cos u) du
           (the conformal period of note eq. 21.2), rho = r_0 exp(B sin u).
  R_start  = R_grav in gravity mode, otherwise r_0 (exp|B| + g) as before.

Numerics: Rh_0 = sqrt(1+1/y_rep^2) cosh(B) seeds five Newton steps
Rh_{k+1} = Rh_k + (L_k - 2 pi y_rep)/D_k, where L_k and D_k are GeoGebra Integrals.
tau2_check recomputes the period at the result and should equal y_rep.
For B = 0 the result is exactly R = r_0 sqrt(1 + 1/y_rep^2).

HOW TO READ THE ANIMATION
Set drive=2 and animate t_c from 0 to 4 pi:
  t_c = 0      sigma = -2 pi : near the Big Bang (t = e^-2pi)
  t_c = 2 pi   sigma = 0     : the square torus (tau = i), the self-dual turning point
  t_c = 4 pi   sigma = +2 pi : late times
The drawn shape is symmetric about t_c = 2 pi. Early and late tori are the same
conformal shape, related by swapping the meridian and the parallel (a large
diffeomorphism, tau -> -1/tau). What differs is the true size: the area grows in
proportion to t (readout area_ratio). The drawing shows shape, not size.
York_T = -1/t is the York time used in the reduced Hamiltonian H = tau_2 |p| / |T|.
Gravity_readout shows ln t, Im tau, the drawn Im tau, the check, R/r_0 and the area ratio.

B in gravity mode only changes how the same conformal torus is embedded in 3D
space; the gravitational state is tau alone (Section 3.1 of the report). The marked
point P still follows the author's S = 1 + t_c, U = A h, V = h law.

VALIDATION
The generator runs 2121 checks over B in [-1,1] and the full t_c range:
  - every Newton iterate stays a regular torus (R above the true d > 0 limit),
  - R agrees with an independent root solve (worst relative error 2.8e-13),
  - the period at R equals the target modulus,
  - the B = 0 closed form,
  - the t -> 1/t symmetry of the drawn shape.
The file was also loaded into the GeoGebra 3D Calculator (web). For B = 0, 0.55 and
-0.9 at five clock values, its R_grav agreed with an independent Python solve to
about 1e-9, and tau2_check equalled y_rep. Manual, clock, sphere and cone modes gave
their original values.

SCOPE
This is the classical vacuum (Lambda = 0) solution of 2+1 gravity on T^2 x R,
restricted to rectangular moduli (Re tau = 0), which is all a surface of revolution
can represent. General solutions move along semicircular geodesics with Re tau != 0;
those need a sheared torus and are not drawn here. Matter, Lambda != 0 and the
quantum theory are described in the report, not animated in this file.

LICENSE AND CITATION
Copyright (c) 2026 Shaimaa Said Soltan.
Construction: CC BY 4.0 (derived from the author's own unified file). Generator script: MIT.
Cite:
  Shaimaa Said Soltan (2026), Torus quantum gravity: extending Unfolding and torus
  geometry to 2+1 gravity. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
  Shaimaa Said Soltan (2026), Unfolding and torus geometry.
  https://github.com/shaimaasultan/Unfolding-and-torus-geometry
