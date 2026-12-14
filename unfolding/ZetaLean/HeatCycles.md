# A zero test from successive cycles with a heat rule

The [integer-cycle construction](IntegerPiCycles.md) recovers a grid point from the imaginary weight. Write

$$
L_j=(j+1)(j+2),\quad n_j=\lfloor L_j a/\pi\rfloor,\quad
a_j=n_j\pi/L_j,\quad t_j=\Gamma(a_j),
\qquad \Gamma(a)=\cot^2(a/2)+\cot(a/2).
$$

For every $0<a<\pi$, the approximations satisfy $0\le a-a_j\le\pi/L_j$ and $t_j\to\Gamma(a)$. A coarse grid may have $n_j=0$. Discard those finitely many indices when using the classical cotangent. Lean uses total division at zero and the same limiting statement holds.

The new criterion tests a specific **level** of a weighted cycle sum. Merely testing whether successive scores become close would accept every angle.

## How the weighting enters

Use the unit coordinate $u$ on the cycle and the modes $f_k(u)=\cos(k\pi u)$ for integer $k$. They return with sign $(-1)^k$ at $u=1$. The rule chosen here advances a profile by a small multiple of its curvature,

$$
f\longmapsto f+\frac{x}{N\pi} f'',\qquad x>0.
$$

This extra rule acts equally on the two orientations. Since $f_k''=-(k\pi)^2 f_k$, after $N$ steps the amplitude at zero is

$$
\left(1-\frac{\pi k^2x}{N}\right)^N\longrightarrow e^{-\pi k^2x}.
$$

Take this limit for each fixed $k$ **before** summing. At fixed $N$ the polynomial amplitudes grow with $|k|$ and cannot be summed over all modes. This use of $N$ is distinct from the grid index $j$.

The resulting heat sum has the reciprocal symmetry

$$
H(x)=\sum_{k\in\mathbb Z} e^{-\pi k^2 x}=x^{-1/2}H(1/x).
$$

The factor $1/\pi$ in the local rule gives the reciprocal scale $x\leftrightarrow1/x$. For example, replacing the exponent by $-b\pi k^2x$ for $b>0$ gives $H(bx)=(bx)^{-1/2}H(1/(bx))$, with the corresponding reflection in $x$ now $x\mapsto1/(b^2 x)$. Integer periodicity alone leaves this scale free.

## Why the target is exactly one

Remove the constant mode on each side of the reciprocal scale. Put $B(x)=H(x)-1$ for $x>1$ and $B(x)=H(x)-x^{-1/2}$ for $0<x<1$. Its value at 1 does not affect integration. With $s=1/2+it$ define

$$
S(t)=\frac{s(1-s)}2\int_0^\infty x^{s/2-1}B(x)\,dx.
$$

This expression uses the critical line as an input. The Mellin transform of the modified kernel, divided by two, is the entire part of the completed zeta function in mathlib. Subtracting its two pole terms gives

$$
\Lambda(s)=\frac12\int_0^\infty x^{s/2-1}B(x)\,dx-\frac1s-\frac1{1-s}.
$$

Thus $S(t)-1=s(1-s)\Lambda(s)=-2\xi(s)$. The one comes from $s(1-s)(1/s+1/(1-s))=1$. On the critical line the completion factor is nonzero. This proves the equivalence without assuming RH or knowing any zeros.

$$
\boxed{\displaystyle\lim_{j\to\infty} S(t_j)=1
\iff \zeta(1/2+i\Gamma(a))=0.}
$$

By contrast, $S(t_{j+1})-S(t_j)\to0$ for **all** interior angles by continuity. The fixed level is essential. The construction uses the classical theta representation of the completed function. Avoiding a zeta call is possible because we compute an equivalent transform. Neither the curvature rule nor the Mellin transform has been deduced uniquely from the unweighted lattice.

## Computing with real cycles

Reflect the part $0<x<1$ by $x\mapsto1/x$, use the reciprocal symmetry and set $u=\log x$ on the upper half. The two complex powers become conjugates, giving

$$
S(t)=2(t^2+1/4)\int_0^\infty e^{u/4}
\left(\sum_{k=1}^\infty e^{-\pi k^2 e^u}\right)\cos(tu/2)\,du .
$$

The [search](check_heat_cycles.py) uses this real integral and the half-angle formula. It does not use known heights, zeta, eta, Hardy Z or a gamma function evaluator. Run it from the workspace root with Python and mpmath.

    python ZetaLean/check_heat_cycles.py

The scan evaluates adjacent interior indices with heights in $[10,65]$. It found 2, 7, 14 and 14 changes of sign of $S-1$ at orders 30, 132, 552 and 2256 respectively. At the final order the first bracket has indices 423 and 424. Each of 90 bisections doubles the denominator and uses an integer numerator. This adaptive search differs from the floor sequence for a prescribed target in the theorem.

| Working digits | Positive modes | Upper integration limit | Gauss–Legendre nodes | Purpose |
|---:|---:|---:|---:|---|
| 65 | 7 | 4 | 112 | Scan and refine |
| 80 | 9 | 5 | 152 | Repeat the final scan and check both endpoints of each refined bracket |

The [14 candidate heights](heat_candidates.csv) agree within $1.9\times10^{-28}$ with the [previous search](cycle_candidates.csv) in a comparison performed afterward. The residuals are for $S-1$, whose scale shrinks rapidly at high frequencies. The endpoint signs matter more than a tiny residual. These are numerical checks without rigorous quadrature error bounds. Crossings can be missed and even-order zeros need not change sign.

## A control using the original cycle

At $L=30$, $n=10$, the weight $-10\pi i$ recovers $a=\pi/3$. The height stays $3+\sqrt3$ under any exact reindexing of this angle. The computed score is $0.413189794623970619$, far from one. In comparison the endpoint $423\pi/2256$ gives a score of about $1.00007920374922$. The script also integrates the original complex formula directly on $-4\le\log x\le4$ at these two heights. Both results agree with the folded integral to within $10^{-45}$.

## What Lean checks

In [ZetaLean.lean](ZetaLean.lean), `cycle_curvature` and `cycle_steps_limit` give the mode curvature and the limit of the scalar update. `cycle_heat_eq`, `cycle_heat_reciprocal` and `heat_window_eq` connect the integer sum and the modified window to mathlib. `heat_score_identity` and `heat_score_one_iff` establish the exact score and zero condition. `heat_refinement_limit`, `heat_successive_gap` and `heat_cycle_selection` address successive refinements. The real integral reduction is given here in writing. The finite quadrature and root search are numerical.
