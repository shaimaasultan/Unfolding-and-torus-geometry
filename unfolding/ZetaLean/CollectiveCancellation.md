# Collective cancellation at fixed a

We keep the same $2a$-lattice and the same normalized spatial profile throughout each sum. This extends the [individual pair test](XiCancellation.md) without imposing interpolation at zeros. The weight H below is the [candidate derivative transform](PhaseDerivative.md).

## A constraint on the whole sum

Set $F(u)=K_a(1/2+u/(2a))$ for a real, differentiable, even normalized profile with $F(0)=-1/2$. Define

$$
H(s)=\int_{-a}^a F'(u)e^{(1/2-s)u}\,du,\qquad
Z_T(x)=\sum_{\rho\in S_T}H(\rho)e^{i\rho x}.
$$

Use a finite list $S_T$ closed with multiplicity under $\rho\mapsto1-\overline\rho$. A complete height cutoff of nontrivial zeros has this symmetry by conjugation and the functional equation. In Lean the permutation of each cutoff is an explicit hypothesis. Critical-line zeros are fixed by this map, so no doubling is required. No assumption about individual real parts enters the calculation.

Reality gives $H(\overline s)=\overline{H(s)}$ and odd reflection gives $H(1-s)=-H(s)$. For real x the partner term is

$$
H(1-\overline\rho)e^{i(1-\overline\rho)x}
=-e^{ix}\overline{H(\rho)e^{i\rho x}}.
$$

Summing over the permutation, then passing to a pointwise limit if it exists, gives

$$
\boxed{Z(x)=-e^{ix}\overline{Z(x)}}.
$$

Equivalently $e^{-ix/2} Z(x)$ is purely imaginary. The result applies separately at every finite cutoff and to limits of such cutoffs. No infinite sum is reordered. See **phaseWeight_conj**, **zeroWave_partner**, **spectralCut_phase**, **spectrum_limit_phase**.

## Full complex reflection

Take $x=1/2+u$ and $y=1/2-u$. If $Z(x)=Z(y)=z$, then $(e^{ix}-e^{iy})\overline z=0$. Since the difference of phases is $2i e^{i/2}\sin u$, we obtain, whenever $\sin u\ne0$,

$$
Z(x)=Z(y)\quad\Longleftrightarrow\quad Z(x)=Z(y)=0.
$$

If $A=M+Z$ and $A(x)=A(y)$, this is also equivalent to $M(x)=M(y)$. In particular, full complex remainder symmetry throughout the open unit window forces the collective sum to vanish at every point there except possibly the center. Continuity would give the center too. No individual coefficient is assumed to vanish. See **spatialPhase_separate**, **collective_balance_iff**, **collective_remainder_iff**.

For the first refinement of cycle j, $u=(4j+1)\pi/(4a)$. The phase exception is $u\in\pi\mathbb Z$, or $(4j+1)/(4a)\in\mathbb Z$. The harmonic cycle in the variable $2au$ does not generally repeat the exponential phase in x. A formula valid only on $0<x<1$ needs an extension for samples outside that interval.

## Real projection and the first refinement

For the real projection used in the [quarter-turn criterion](QuarterCancellation.md), the same phase relation yields
$$
(1+\cos x)\Re Z(x)=-\sin x\,\Im Z(x).
$$
Define $R(x)=\sin x\,\Im Z(x)/(1+\cos x)$ where the denominator is nonzero. If $A_{\mathbb R}=\Re Z+M_{\mathbb R}$ and $A_{\mathbb R}(x)=A_{\mathbb R}(y)$ then
$$
M_{\mathbb R}(x)=M_{\mathbb R}(y)\quad\Longleftrightarrow\quad R(x)=R(y).
$$
This can hold with nonzero values. Assuming in addition that the entire real odd projection is $B\sin(2au)$, this one scalar equality at the first refinement of any cycle is equivalent to global real cancellation. The single-frequency assumption and the scalar equality are independent targets for the actual explicit formula. See **collective_real_value** and **collective_quarter_real**.

## Fixed-scale numerical experiment

The [script](check_collective.py) fixes $a=0.589696164585552\ldots$ once, using the first numerical zero height as a reference, and keeps the same profile for every term. This particular parameter choice illustrates the earlier height correspondence. It is not a zero-independent prediction of a height. With $q=\pi/a$, $k=s-1/2$ the test profile and weight are
$$
F(u)=-\tfrac12\cos^2(qu/2)\quad(|u|\le a),\qquad
H(s)=-\frac{q^2\sinh(ka)}{2(k^2+q^2)}.
$$
The removable values at $k=\pm iq$ are $-ka/4$. The spatial profile is extended by zero and is continuously differentiable. The test takes the first N positive heights returned by mpmath and their negative partners. It does not certify completeness of a list of zeros. Each column below gives $\log_{10}|(Z_N(1/2+u)-Z_N(1/2-u))/2|$.

| Pairs | Interior u = 1/4 | First refinement π/(4a) | Coarse node π/(2a) |
|---:|---:|---:|---:|
| 1 | 3.168 | 9.810 | 17.986 |
| 2 | 4.277 | 14.187 | 26.346 |
| 5 | 8.161 | 23.755 | 42.813 |
| 10 | 13.623 | 37.006 | 65.796 |
| 20 | 22.281 | 58.471 | 103.077 |

The last two offsets go outside the open spatial window, while $u=1/4$ stays inside. At the interior offset even the real odd part grows in magnitude, with base-10 logarithm increasing from 2.732 to 21.845 across these cutoffs. Each reported phase residual divided by $\max(1,|Z_N|)$ was below $10^{-50}$. Symmetry is visible even as the sums grow. These observations neither prove divergence nor evaluate the complete remainder.

For the paper's exponential, the negative-height mode has magnitude $|H(1/2-it)|e^{tx}$ for positive x. The weight in this test has only polynomial suppression modulated by a sine. A concrete next check for any proposed normalization is to bound the contributions of successive full height shells before passing to the limit. A different synthesis factor or regularization would require a new derivation from the contour.
