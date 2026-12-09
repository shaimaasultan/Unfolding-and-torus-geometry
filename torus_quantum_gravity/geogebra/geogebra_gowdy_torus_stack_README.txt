GOWDY TORUS STACK - 3+1 EXTENSION OF THE TORUS MODEL
Author: Shaimaa Said Soltan
AI assistance: Anthropic Claude (equations, generator, verification).
Copyright (c) 2026 Shaimaa Said Soltan. Construction: CC BY 4.0. Generator script: MIT.

File: geogebra_gowdy_torus_stack_3D.ggb
Generator: ../scripts/create_gowdy_stack_geogebra.py
Background: ../GOWDY_TORUS_STACK.md

WHAT YOU SEE
Eight torus layers at heights theta_k = 2 pi k / 8, k = 0..7, bottom to top.
Height is a SPACE direction. The faint torus on top is a copy of layer 0: the stack is
glued top to bottom, so space is a 3-torus. Animate the slider t (areal time).

CONTROLS
t        areal time (0.05 .. 14). Every layer has true area 4 pi^2 t.
a_1      amplitude of the n=1 standing gravitational wave
a_2      amplitude of the n=2 standing wave
phi_2    phase of the n=2 wave

EQUATIONS
P(t,theta) = a_1 J0(t) cos(theta) + a_2 J0(2t) cos(2 theta + phi_2)
  solves P_tt + P_t/t - P_thth = 0 (vacuum Einstein, polarized Gowdy T^3).
Layer k: Im tau_k = e^{-P_k}    (objects tau2_0 .. tau2_7)
         R/r = sqrt(1 + e^{2 P_k})   (object Rh_k; Section 17 circular-tube torus)
         drawn with equal embedded area, tube radius r_k = 1/sqrt(Rh_k)
J0 is the power series Sum((-1)^k (x/2)^(2k)/(k!)^2, k, 0, 60) (objects J_1, J_2).
Readout lists Im tau for all layers. In the Algebra panel GeoGebra shows its
definition; switch the panel to show values to read the numbers.

COLOURS AND SHAPES
Thin-tube torus (large hole): Im tau < 1, P > 0. Fat-tube torus: Im tau > 1, P < 0.
Near t = 0 the shapes are frozen (J0 ~ 1); at late times the waves decay like t^-1/2.

SIMPLIFICATIONS
Layer spacing is drawn uniform. The true proper spacing e^{lambda/4} t^{-1/4} d theta is
used in the Python figures (G2, G4). Layer colours are fixed per layer, not per shape.

VALIDATION
The generator checks the 60-term series against scipy's J0 at t = 0.05, 3.3, 7.7, 14.
The file was loaded into the GeoGebra 3D Calculator (web). J_1, J_2, P_3, tau2_5 and
Rh_6 matched scipy to 2.6e-7 at those times, and all eight layers plus the gluing copy
rendered.

LICENSE AND CITATION
Copyright (c) 2026 Shaimaa Said Soltan. Construction: CC BY 4.0. Generator script: MIT.
Cite:
  Shaimaa Said Soltan (2026), The Gowdy torus stack: a 3+1-dimensional extension of the
  torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
  Shaimaa Said Soltan (2026), Unfolding and torus geometry.
  https://github.com/shaimaasultan/Unfolding-and-torus-geometry
