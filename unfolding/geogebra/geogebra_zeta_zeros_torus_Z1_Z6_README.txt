Z1 TO Z6 ON THE TORUS
Author: Shaimaa Said Soltan. Construction and data: CC BY 4.0; script: MIT.

Open geogebra_zeta_zeros_torus_Z1_Z6.ggb in GeoGebra Classic with 3D support.
The six colored, labelled points correspond to the six preimages discussed
in the chat, on the fixed torus r0=1, B=0, R=sqrt(1+sqrt(2)).

zero_focus = 0: show all six points (the default).
zero_focus = 1,...,6: isolate Z1,...,Z6 and update the displayed readouts.
show_points = 0 or 1: hide or show the markers.
Scroll the left Algebra panel to the top to find these two sliders.
Drag the 3D surface to rotate the view; zoom to distinguish nearby points.

Readouts show the known zero's imaginary part, geometric meridian angle u,
revolution angle v (both in degrees), and conformal coordinates a,b.
With zero_focus=0 the readouts describe Z1. The surface and point positions
stay fixed; the selector changes visibility and the readout selection only.

Z1: u=153.82500191 deg, v=178.11086009 deg; height=14.13472514
Z2: u=124.80885767 deg, v=165.74603922 deg; height=21.02203964
Z3: u=120.97332712 deg, v=148.33731278 deg; height=25.01085758
Z4: u=118.26367396 deg, v=135.44256090 deg; height=30.42487613
Z5: u=117.17076147 deg, v=130.98660641 deg; height=32.93506159
Z6: u=115.28480967 deg, v=124.16015191 deg; height=37.58617816

The plotted coordinates are
  ((R+cos u)*cos v, (R+cos u)*sin v, sin u).
The angles use v=2*pi*a and the conformal-to-geometric meridian conversion,
not u=2*pi*b. Each elliptic coordinate zeta=a+b*tau has tau=i*2^(-1/4).
Its Weierstrass derivative Y=wp'(zeta) matches the corresponding known zero
0.5+i*height. The generator computes all three preimages, then chooses the
one nearest the previously selected conformal position at each step.

These are FITTED preimages of known zeta zeros, not zeros predicted by the
torus, and the displayed ordering does not prove a dynamical trajectory or
a universal return law. Only the selected preimage of each zero is plotted.

Reproduce with scripts/create_zeta_zero_torus.py. It performs 30 high-precision
checks of the three preimages per target, surface membership and cubic
identity. Detailed coordinates are in output/data/torus_zeta_zero_preimages.json
(data/torus_zeta_zero_preimages.json in the local GitHub checkout).
