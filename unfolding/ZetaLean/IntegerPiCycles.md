# From integer π cycles to candidate zero heights

The [quarter-turn experiment](PhaseReconciliation.md) gave a weight of $-31.41592654i$. The exact value is $-10\pi i$. Three distinct quantities enter this calculation. The frequency tells us where the transform is evaluated, the weight records a cycle count, and the half-angle map converts the recovered angle into a candidate height.

## The exact resonance

For the calibrated profile $F_L(u)=-\cos(2Lu)/2$ and $L>0$, evaluate its derivative transform at $s=1/2+2Li$. The real integrand is odd. Integrating the imaginary part gives

$$
W_L(a)=\int_{-a}^a L\sin(2Lu)e^{-2iLu}\,du
=-i\left(La-\frac{\sin(4La)}4\right).
$$

Thus $La=n\pi$ gives $W_L(a)=-in\pi$. At $a=\pi/3$ the consecutive product $L=m(m+1)$ gives an integer count $n=L/3$ precisely for positive $m$ congruent to 0 or 2 modulo 3.

| $m$ | $L$ | Frequency $2L$ | $W_L(\pi/3)$ |
|---:|---:|---:|---:|
| 2 | 6 | 12 | $-2\pi i$ |
| 3 | 12 | 24 | $-4\pi i$ |
| 5 | 30 | 60 | $-10\pi i$ |
| 6 | 42 | 84 | $-14\pi i$ |

All four rows give the same height $\Gamma(\pi/3)=3+\sqrt3$. For the $m=5$ row, the computed values of $|\zeta(1/2+it)|$ are about 0.587 at $t=60$ and 0.701 at $t=3+\sqrt3$.

## Recovering the angle and testing the height

For $0<n<L$ the normalized imaginary part gives

$$
a_{n,L}=-\frac{\operatorname{Im}W_L(n\pi/L)}{L}=\frac{n\pi}{L},
\qquad
t_{n,L}=\Gamma(a_{n,L})=
\cot^2\!\left(\frac{n\pi}{2L}\right)+\cot\!\left(\frac{n\pi}{2L}\right).
$$

Let $A(t)=2\arctan(2/(\sqrt{1+4t}-1))$ be the principal inverse of the height map. Write $C(t)-iD(t)=(1-2^{1-s})\zeta(s)$ at $s=1/2+it$. For $t>0$, Lean proves

$$
[t_{n,L}=t\ \land\ \zeta(1/2+it)=0]
\iff [LA(t)=n\pi\ \land\ C(t)=D(t)=0].
$$

The first condition locates a grid point. The last two test zeta balance. There is no assumption that a zero has to lie exactly on any finite grid.

For a fixed target $a\in(0,\pi)$ take $L_j=(j+1)(j+2)$ and $n_j=\lfloor L_j a/\pi\rfloor$. The recovered angles satisfy

$$
a-\pi/L_j\le a_{n_j,L_j}\le a.
$$

The indices are positive for all sufficiently large $j$. By continuity the heights tend to $\Gamma(a)$. At $a=A(t)$, the sampled zeta values tend to zero if and only if $\zeta(1/2+it)=0$. This approximation works for every positive height, so convergence of the angles alone cannot select zeros. This limit theorem takes a target as input. The search below starts without one.

## Searching the grid

Run `python ZetaLean/check_integer_cycles.py` from the workspace root. The [script](check_integer_cycles.py) scans consecutive interior points with heights in $[10,65]$ for sign changes of the real Hardy function $Z(t)=e^{i\theta(t)}\zeta(1/2+it)$ using mpmath at 55 digits. Its phase factor has modulus one. The code uses no zero list.

| $m$ | $L$ | Sign changes | First height bracket |
|---:|---:|---:|---|
| 5 | 30 | 2 | 12.54981949 to 17.66025404 |
| 11 | 132 | 7 | 13.89960346 to 15.00439281 |
| 23 | 552 | 14 | 14.03652493 to 14.29295653 |
| 47 | 2256 | 14 | 14.10132470 to 14.16385423 |

At $L=2256$ the first sign change is between indices 423 and 424. The height decreases as the index increases. The angular midpoint has index $2n+1$ at order $2L$, so each bisection stays on an integer grid. Any resulting rational angle $p\pi/q$ can also be written with consecutive-product order $q(q+1)$ and index $p(q+1)$. This reindexing preserves the angle and height, while changing the transform frequency.

After 145 bisections, the final midpoint gives $a\approx0.58969616458555$ and $t\approx14.13472514173469$ for the first bracket. The [CSV](cycle_candidates.csv) records the initial bracket, exact final integer pair, angle, height and residuals for all 14 candidates. The residuals use the unrounded working values. Recomputing from the integer pairs at 85 digits confirmed the bracket signs and gave maximum residuals of about $1.02\times10^{-44}$ for $|\zeta|$ and $1.22\times10^{-44}$ for $|\eta|$. These numerical checks do not certify the roots or their completeness. A sign scan can miss even multiplicities, multiple crossings within a cell, and roots near the edges of the search range.

## Why equating the frequency with the height fails

The following general argument is a written proof. The Lean file proves the special case $a=\pi/3$ for consecutive products.

Suppose $L,n$ are integers with $0<n<L$, $a=n\pi/L$, and $c=\cot(a/2)>0$. Assume $c^2+c=2L$. Put

$$
z=2-2\cos a=\frac4{1+c^2}.
$$

This is an algebraic integer. Indeed, take $S_0(y)=2$, $S_1(y)=y$ and $S_{k+1}(y)=yS_k(y)-S_{k-1}(y)$. The cosine addition formula gives $S_k(2\cos a)=2\cos(ka)$, so $z$ solves the monic integer polynomial $S_{2L}(2-z)-2=0$.

If $c$ is rational, the monic equation makes it an integer. Since $L\ge2$, we have $c\ge2$. Then $z$ is a rational algebraic integer strictly between 0 and 1, impossible.

Otherwise $c$ is quadratic with conjugate $c'=-1-c$. Conjugation gives an algebraic integer $z'=4/(1+c'^2)$. Their product is also an algebraic integer, yet

$$
zz'=\frac{16}{(1+c^2)(1+c'^2)}
=\frac{16}{(1+2L)^2+1}\in(0,1).
$$

This rational number cannot be an integer either. Thus $\Gamma(n\pi/L)\ne 2L$ on every such grid. The argument does not exclude a grid height coinciding with a zeta zero at a frequency different from $2L$.

## Lean coverage

The [source](ZetaLean.lean) proves the resonance formula, the $-10\pi i$ example, the fixed-angle height comparison, the angle readout and balance equivalence, the floor approximation and its limits, and the midpoint identity. The main declarations are `integer_pi_resonance`, `ten_pi_resonance`, `third_height_ne_frequency`, `cycle_angle_readout`, `cycle_gamma_test`, `sampled_bounds`, `sampled_height_limit`, `cycle_zero_limit_iff` and `cycle_mid_angle`. The numerical search and the general algebraic-integer argument above are separate. Deriving the balance conditions from geometry alone and controlling zeros off the critical line remain open.

## Full-window cycles

Take $a,L>0$ and count periods of $e^{-2iLu}$ across the whole interval $[-a,a]$. The full phase change is $-4La$, so exactly $n$ complete turns occur when

$$
L(2a)=n\pi,\qquad n=1,2,\dots.
$$

For even $n=2k$ this is the earlier condition $La=k\pi$. For odd $n$ both endpoints have carrier value $-1$, so the wave returns to the same endpoint value after an odd number of turns. In spatial coordinates $u=2ax-a$,

$$
e^{-2iLu}=(-1)^n e^{-2\pi inx},\qquad
F_L(2ax-a)=-\frac{(-1)^n}{2}\cos(2\pi nx).
$$

In both cases $F_L(0)=-1/2$ at the spatial midpoint $x=1/2$. The end values of the profile are $-(-1)^n/2$. This distinction is checked in `window_cycle_even`, `window_cycle_profile` and `window_cycle_endpoints` in [Lean](ZetaLean.lean).

### Resonance and the minus pi value

The original exact integral applies without a new normalization. Since $4La=2n\pi$,

$$
W_L(a)=-i\,n\pi/2,\qquad
-\frac{\Im W_L(a)}{L}=a,\qquad
\frac{\Im W_L(a)}{2aL}\frac1{2a}=-\frac1{4a}.
$$

At $a=\pi/2$, $L=n$. The first full-window cycle has $W_1=-i\pi/2$. The second has $W_2=-i\pi$. Hence $2\Im W_1=\Im W_2=-\pi$, exactly the signed midpoint value discussed in [the reflection comparison](RemainderOffsets.md#8-gamma-calibration-integer-cycles-and-the-minus-pi-term). The factor two here is a comparison of cycle counts. The actual first weight stays $-i\pi/2$. The earlier consecutive-product rule $L=m(m+1)$ at $m=2$ gives $L=n=6$ and $W_6=-3i\pi$. See `full_window_resonance`, `full_window_scale` and `first_window_midpoint_match`.

### Matching the height to the carrier frequency

The cycle count alone determines a product. If we additionally require $\Gamma(a)=2L$, the two conditions reduce to

$$
a\Gamma(a)=n\pi.
$$

This is a test of a proposed frequency match. No identity of the zeta function has been assumed. On $0<a<\pi$ put $c(a)=\cot(a/2)$. Lean proves

$$
\frac{d}{da}(a c(a))=\frac{\sin a-a}{2\sin^2(a/2)}<0.
$$

Both $a c(a)$ and $1+c(a)$ are positive and strictly decreasing, so their product $a\Gamma(a)$ is strictly decreasing. Therefore each positive $n$ allows at most one matching pair $(a,L)$, even if $L$ is real. For $n=1$, the known value $\Gamma(\pi/2)=2$ gives the unique solution $a=\pi/2$, $L=1$. This is the added odd cycle. See `window_cot_deriv`, `window_height_decreasing`, `window_frequency_unique` and `first_window_frequency`.

The [full-window check](check_full_window.py) first fixes $a=\pi/2$ and verifies the integrals at odd and even orders. It then varies $a$ and uses bisection on the height equation before evaluating zeta. The second calculation allows real $L$. An integer or consecutive-product restriction on $L$ would be an additional test.

| $n$ | $a$ | $L$ | $\Gamma(a)=2L$ | $\lvert\zeta(1/2+i\Gamma(a))\rvert$ |
|---:|---:|---:|---:|---:|
| 1 | 1.570796 | 1.000000 | 2.000000 | 0.539633 |
| 2 | 0.811948 | 3.869206 | 7.738413 | 1.242371 |
| 3 | 0.512297 | 9.198558 | 18.397116 | 2.267522 |
| 4 | 0.369194 | 17.018676 | 34.037351 | 1.736712 |
| 5 | 0.287500 | 27.318166 | 54.636333 | 2.907519 |
| 6 | 0.235083 | 40.091309 | 80.182618 | 2.503309 |

Run `python -B ZetaLean/check_full_window.py` with mpmath. These zeta values are numerical diagnostics only.

### Relative phase

The updated count gives a direct spatial Fourier harmonic for each $n$. The independent relative phase of $A/Z$ is still free under the grid and parity constraints alone. In `all_window_cycles_any_phase`, $a=\pi/2$ permits all integer orders, includes the first frequency match, and the same smooth phase family still realizes every first-cell correction. This example uses the calibration and cycle equations as constraints on $a,L$. It does not identify the model signal with the arithmetic zero sum. Deriving such a relation would require additional information from the actual explicit formula.
