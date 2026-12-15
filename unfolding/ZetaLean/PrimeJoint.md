# Three translated prime sums at the first refinement

[Lean proofs](PrimeJoint.lean) · [Numerical check](check_prime_joint.py) · [Pair decomposition](PrimeCrossTerms.md)

## One bound for all three translates

Fix $d=1/(4a)>0$ and $h=2d$. Use the full prime sum $P_d$ of [PrimeRefinement.md](PrimeRefinement.md) and its centered error

$$
F_d(t)=W_d(1/2)e^{t/2}-P_d(t),\qquad
b=4\cosh^2(d/4)-2,\qquad K=2+b^2.
$$

The normalization occurs once. The translated pole values satisfy the same three-point recurrence as $e^{t/2}$. By **centered_three** the signed residual of the prime sums equals

$$
R_d(t)=P_d(t+d)+P_d(t-d)-bP_d(t)
=b F_d(t)-F_d(t-d)-F_d(t+d).
$$

Write $E_j=d^{-1}\int_{jd}^{(j+1)d}|F_d(t)|^2\,dt$. For a coarse cell $[nh,(n+1)h]$ with $n\ge1$ define

$$
J_n=\tfrac12(E_{2n-1}+2E_{2n}+2E_{2n+1}+E_{2n+2}).
$$

This is the cell average of the sum of the three squared errors. Each translated window spans two fine cells. The middle cells belong to two windows each. The first coarse cell is omitted to keep every fine index nonnegative. Lean uses **joint d (2*n+1)** for $J_{n+1}$.

Cauchy–Schwarz for the three coefficients $(-1,b,-1)$ and exact subdivision give **joint_bound**. Since $R_d=4D_d$,

$$
\frac1h\int_{nh}^{(n+1)h}|D_d(t)|^2dt
\le \frac{K}{16}J_n.
$$

Thus **dominance_of_joint** proves that $KJ_n\le16A_n$ suffices for opposite-sign dominance, where $A_n$ is the original signed diagonal. These inequalities use no assumptions about zeros. The sufficient test loses correlations. For real errors $x,y,z$ at the three translates the pointwise loss before division by 16 is exactly
$(x-z)^2+(bx+y)^2+(bz+y)^2$, by expansion.

## How strong is the missing estimate?

**joint_subexp_iff** proves that subexponential growth of $J_n$ is equivalent to subexponential growth of the fine error energies. Every fine cell past the initial endpoint occurs with weight at least $1/2$ in some joint window, and all four indices are within a fixed distance of $2n$. This uses positivity and no zero assumptions.

**joint_iff_rh** then applies **primeOnly_subexp_iff_rh**. Given the project's ContourData at width $d$ and Controlled for the higher powers at that width, subexponential growth of $J_n$ is equivalent to RH. Those hypotheses include strip, multiplicity, mass and contour tail inputs. The formal result does not supply them. In particular, the desired eventual test would imply subexponential growth by the existing polynomial diagonal bound. Proving it for all large cells remains open.

## Unconditional comparison on paper

The [prime number theorem with error term, Elkies, page 1](https://people.math.harvard.edu/~elkies/M229.09/pnt.pdf) gives
$\vartheta(x)-x=O(x e^{-c\sqrt{\log x}})$ for some $c>0$ after removing higher powers as in [ArithmeticEnergy.md](ArithmeticEnergy.md). Fix $T=nh$. All three translates $s=t-d,t,t+d$ for $T\le t\le T+h$ use the common interval $e^{T-2d}\le x\le e^{T+h+2d}$. On it $g_s(x)=x^{-1/2}K_d(s-\log x)$ has total variation $O_d(e^{-T/2})$ uniformly, by the product variation inequality and the bounded variation of the tent. The endpoint values vanish. For large $T$, integrating against $dx$ gives the exact pole by $u=s-\log x$. Integration by parts against $d(\vartheta(x)-x)$ therefore gives simultaneously

$$
\max_s |F_d(s)|=O_d(e^{T/2-c'\sqrt T}),\qquad
J_n=O_d(e^{T-2c'\sqrt T})
$$

for some $c'>0$. This saves a factor tending to zero compared with $e^T$, but its upper bound still grows faster than $e^{\epsilon T}$ for $0<\epsilon<1$. The diagonal grows only linearly by the argument in [PrimeCrossTerms.md](PrimeCrossTerms.md).

## Finite check

Run `python check_prime_joint.py` with NumPy. For $h=1/\pi$ and $d=h/2$ the script sieves all primes needed by cells 1 through 44. It uses five-point Gauss quadrature on each affine piece of the fine prime sum to include the exponential pole. It compares with the independent signed-kernel calculation.

| Cell | Signed energy | Joint upper bound $KJ_n/16$ | Diagonal |
|---:|---:|---:|---:|
| 6 | 1.783988 | 4.545366 | 1.492003 |
| 7 | 0.722372 | 3.318598 | 1.899785 |
| 16 | 0.563395 | 0.983330 | 5.159166 |
| 28 | 1.333857 | 2.411636 | 9.531569 |
| 36 | 0.713908 | 1.301264 | 12.200259 |
| 44 | 0.346658 | 1.359909 | 14.891139 |

The sufficient test held on cells 8, 9 and 11–44. Cells 7 and 10 had actual dominance despite failing the sufficient test. These floating-point results give no eventual guarantee.
