HEXAGONAL TORUS STACK - 1:1 TURN PLUS TAU -> TAU+1
Author: Shaimaa Said Soltan
AI assistance: Anthropic Claude (equations, generator, verification).
Copyright (c) 2026 Shaimaa Said Soltan. Construction: CC BY 4.0. Generator script: MIT.
Cite: Soltan, Shaimaa Said. (2026). The Gowdy torus stack: a 3+1-dimensional extension of the
      torus model. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Builds on the author's rotation factor (1+i)^S / e^(S/pi) (geogebra-export_rotation_axes.ggb).

File: geogebra_hexagonal_torus_stack_3D.ggb
Generator: ../scripts/create_hexagonal_stack_geogebra.py
Background: ../GOWDY_TORUS_STACK.md, section 10.2 (20/20 checks in ../data/hexagonal_checks.json)

WHAT YOU SEE
Centre: eight torus layers at heights theta_k = 2 pi k / 8 over one turn of the stack. Height is a
SPACE direction. Each layer is glued to the next by the author's quarter turn (meridian <-> parallel
swap) followed by tau -> tau+1, i.e. tau -> -1/(tau+1). The faint torus on top is layer 0 seen
through the glue.
Right: each layer's flat cell, the parallelogram with sides 1 and tau (drawn with equal area).
At eps = 0 every cell is the 60-degree rhombus of the hexagonal torus tau = e^(2 pi i/3).
Left: the hexagonal cell (grey) and a copy turned by the author's 1:1 factor e^(i pi S/4) (orange).

CONTROLS
t     areal time (0.1 .. 14). Animate it to watch the waves.
eps   wave amplitude (0 .. 0.6). eps = 0 is the uniform hexagonal stack (an exact solution).
c_2   strength of the second wave (wave number 2/3).
S     the author's rotation parameter: the orange hexagon is turned by 45 S degrees.

EQUATIONS
rho = e^(2 pi i/3) = -1/2 + i sqrt(3)/2
w(t, theta) = eps [ J0(t/3) e^(-i theta/3) + i c_2 J0(2t/3) e^(2 i theta/3) ]   (objects wr_k, wi_k)
tau = (rho - conj(rho) w) / (1 - w)                                         (objects tau1_k, tau2_k)
Layer k: R/r = sqrt(1 + 1/Im tau^2) (object Rh_k), tube radius r_k = 1/sqrt(Rh_k).
J0 is the power series Sum((-1)^k (x/2)^(2k)/(k!)^2, k, 0, 60) (objects J_a, J_b).

LIVE CHECKS IN THE FILE
glue_err   = |tau computed by the wave at theta = 2 pi  -  (-1/(tau_0 + 1))|. It is ~1e-16 for every
             t, eps, c_2: the glue is exact.
hex_match  = |sin(3 pi S/4)|. It is 0 exactly when the turned hexagon fits back onto the lattice:
             S = 4/3, 8/3, 4, ... (60-degree steps). At S = 1 (45 degrees) it is 0.707: a 45-degree
             turn does not fit, which is why the stack uses the quarter turn plus tau+1.

ACCURACY
The waves w are the exact solution of Einstein's equations linearised about the hexagonal torus.
Compared with the full nonlinear evolution (scripts/gowdy_hexagonal_stack.py), the drawn tau is
within 0.013 at the default eps = 0.2 for t in [0.1, 12]. The error grows with eps (0.086 at
eps = 0.35), so use small eps for a faithful picture. Layer spacing is drawn uniform.

VERIFIED
Loaded in the GeoGebra 3D web app: 102 objects, none undefined. tau values agree with Python to
1e-15; glue_err = 4e-16 at t = 0.1 and t = 7.7; hex_match = 0 at S = 4/3 and 0.707 at S = 1.
