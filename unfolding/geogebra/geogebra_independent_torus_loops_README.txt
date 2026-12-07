INDEPENDENT TORUS LOOPS: CRITICAL-LINE CROSSINGS
Shaimaa Said Soltan, December 7, 2026. Model CC BY 4.0; software MIT.

Open geogebra_independent_torus_loops.ggb in GeoGebra Classic.
q moves the BLUE point. Right: its accumulated analytic torus trace and
pale full orbit; teal is the critical-line preimage. Left: mapped complex
point Y, a screen trace while moving, and x=ReY=0.5.
Orange dots are computed intersections, not assumed zeta zeros.

Controls:
q: phase in radians. Drag or animate it; buttons add pi or 2pi.
A: relative meridian winding rate. Default 1; also try 9.
u_start=pi/3 and v_start=pi/7: independent simple starting angles.
turns: q range from 0 to 2pi*turns, default 2.
cross_index: which computed crossing is selected (1-based).
Go to crossing moves q to that crossing; Restart returns q to zero.
Changing A, the start angles, or turns recomputes the crossings.
For A=sqrt(2) or exact angles, enter SetValue(A,sqrt(2)), etc., in Input.

Trajectory: u(q)=u_start+A*q; v(q)=v_start+q.
Torus: R=sqrt(1+sqrt(2)), unit circular tube, tau=i*2^(-1/4).
a=v/(2pi) modulo 1; b=atan2(sin(u/2)/K,cos(u/2))/pi modulo 1,
where K=sqrt((R+1)/(R-1)). Then Y=wp prime(a+b*tau).
Here the whole complex value is Y=x+iy. The critical-line condition is
x=ReY=1/2; y is its height. None of the starting angles, winding rates,
or crossing computations uses a known zero height.
q is directly the phase: an additional S(t) law has not been imposed.

The code first finds sign-changing roots ReY(q)-0.5=0 by scanning and
bisection, rejecting pole-like sign flips. It THEN compares the resulting
heights to the first 30 positive known zero heights and their negatives.
Outside that reference-height range, no nearest-zero claim is displayed.
A height gap is not itself a test that zeta vanishes.
The offline JSON/CSV also evaluates abs(zeta(0.5+i*height)) independently
at high-precision refined roots. Tested A=1,9,sqrt(2), starts pi/3,pi/7,
q=0..4pi: 8,40,9 sign-changing crossings respectively, including repeats.
None of these computed crossings gives zero zeta residual.
The default first crossing is t=-16.2759529497391, abs(zeta)=1.7339804501.
This tests these chosen paths; it neither proves nor rules out a different
independently specified rule for zero locations.

For integer A, a 2pi phase advance repeats the same torus point and Y.
Repeating integer-winding loops therefore repeats crossings and does not
by itself generate new heights. pi steps need not be crossings.
Noninteger A changes this return behavior; rational A still has a longer
common period. Irrational A generally does not close after finitely many turns.

Numerical limits: a finite scan can miss tangencies, narrow crossing pairs,
or near-pole features. The current algorithm detects sign changes, not
all possible contacts. Heights above 1e6 are excluded. The 20-term Fourier
map and display polylines are numerical approximations. The file needs
JavaScript enabled for live recomputation. Orange crossings from the
initial settings are also stored natively. Very large mapped coordinates
may lie outside the left viewport: zoom out or go to a crossing to inspect.
The screen trace can persist after settings change; refresh the view to clear.
To preserve your view choose File > Save to your computer.

Sources: scripts/create_torus_loop_experiment.py, torus_loop_experiment.js,
linked_line_torus.js. Results: output/data/independent_torus_loop_results.json
and independent_torus_loop_crossings.csv (data/ in the GitHub layout).
