# Normalizing the 2a-lattice for decay and half-angle balance

**Conclusion.** Midpoint calibration, symmetry and rapid spatial decay do not suffice. The explicit whole-line family below controls the exponential in the proposed zero sum and still fails the first-refinement balance at $a=1$. The proof uses published estimates on actual zeta zeros, with no RH assumption. The original finite-window transform is treated separately.

## A smooth normalization that cancels the cotangent poles

Fix $0<a<\pi/2$, $u=2ax-a$, and a real even envelope E with $E(0)=1$. Define
$$
N_a(x)=-\frac{E(u)\sin(ax)\sin(a(1-x))}{1+\cos a}.
$$
Away from poles, multiplication by the cotangent pair gives
$$
F(u)=K_a(x)=-\frac{E(u)(\cos u+\cos a)}{2(1+\cos a)}.
$$
Use the right side as the continuous extension at poles. Thus $F(0)=-1/2$ and $N_a(1/2)=-1/(2\cot^2(a/2))$. Reflection preserves the multiplier. The factor $1+\cos a$ fixes the scale before any zeros are evaluated. See **smoothN_product** and **smoothN_midpoint** in [Lean](ZetaLean.lean).

## Why the transform domain matters

The [earlier construction](PhaseDerivative.md) used $H_{\rm win}(s)=\int_{-a}^a F'(u)e^{-(s-1/2)u}\,du$. With a Gaussian envelope $E_\sigma(u)=\exp(-u^2/(2\sigma^2))$, the endpoint derivative is nonzero. Twice integrating by parts gives, for large real t,
$$
H_{\rm win}(1/2+it)=2i F'(a)\cos(at)/t+O(t^{-2}).
$$
This envelope alone gives no uniform exponential suppression after the sharp cutoff.

Even smoothing all the way to zero at both ends has a limitation. For any integrable compactly supported derivative g, a uniform bound $|\widehat g(t)|\le C e^{-b|t|}$ with $b>0$ would make its inverse Fourier integral holomorphic on $|\Im u|<b$ by absolute convergence on closed substrips. Fourier inversion identifies it with g almost everywhere. Its continuous restriction vanishes outside the support, so the identity theorem forces it to vanish everywhere. This rules out that **uniform continuous-frequency bound** for a nonzero compactly supported derivative. It does not rule out special estimates on the discrete zero set or a different summation rule.

## Whole-line extension and absolute convergence

For a separate test, retain the same spatial normalization and integrate over all real u. This changes the transform. It does not establish a new identity for the finite-window contour. Put $k=s-1/2$, $C_\sigma=\sqrt{2\pi}\sigma/[2(1+\cos a)]$, and $G(k)=e^{\sigma^2 k^2/2}$. Integration by parts and the Gaussian integral give
$$
H_\sigma(s)=\int_{\mathbb R}F'(u)e^{-ku}\,du
=-k C_\sigma\left(\cos a\, G(k)+\frac{G(k+i)+G(k-i)}2\right).
$$
Each weight is odd under $s\mapsto1-s$. At a nontrivial zero $\rho=\beta+it$, $|\beta-1/2|\le1/2$. Thus for $|t|\ge1$ and real x,
$$
|H_\sigma(\rho)e^{i\rho x}|
\le \frac{\sqrt{2\pi}\sigma}{2}(|t|+1)
\exp\left(\frac{\sigma^2}{8}-\frac{\sigma^2}{2}(|t|-1)^2+|t|\,|x|\right).
$$
The quadratic decay dominates every fixed linear exponential. The count $N(T)=O(T\log T)$ for positive ordinates, counted with multiplicity, follows from [Hasanalizade, Shen and Wong, Corollary 1.2](https://arxiv.org/pdf/2107.06506#page=2). Summing over unit height intervals proves absolute convergence at every real x, uniformly on bounded x intervals. The same argument works on bounded complex x sets with an extra constant. This controls the zero sum alone. A contour shift or the identity with the paper's transform requires separate justification.

## Why a positive Gaussian mixture misses balance

On the critical line $H_\sigma(1/2+it)=-i w_\sigma(t)$ with
$$
w_\sigma(t)=t C_\sigma\left[\cos a\,e^{-\sigma^2t^2/2}
+\frac{e^{-\sigma^2(t-1)^2/2}+e^{-\sigma^2(t+1)^2/2}}2\right]>0\qquad(t>0).
$$
The two terms at heights $\pm t$ contribute $-w_\sigma(t)D_t(x)$ to the real sum, where
$$
D_t(x)=2\sin(x/2)\sinh(tx).
$$
This is even and strictly increasing in $|x|$ for $|x|<\pi$. For $x=1/2+v$, $y=1/2-v$, $v>0$, $x<\pi$, the contribution to $\Re Z(y)-\Re Z(x)$ is strictly positive. The same holds for positive mixtures. The [half-angle test](CollectiveCancellation.md) requires this difference to vanish if the real transform A is symmetric.

Lean verifies **imaginary_pair_real**, **pairSize_strict**, **pairSize_gap**, **gaussianMass_pos**, **calibrated_gap** and **gap_limit_ne_zero**. These are sign results for critical-line pairs. Applying them to every zero without a tail argument would assume RH.

## A bound for the actual spectrum at the first refinement

Choose $a=1$, $1/3\le\sigma\le1/2$, $v=\pi/4$, $x=1/2+v$, $y=1/2-v$. These are continued lattice samples, since $x>1$ and $y<0$. Consider the absolutely convergent whole-line sum above. We can prove $\Re Z(y)-\Re Z(x)>0$ without using RH.

1. By [Platt and Trudgian's rigorous verification](https://doi.org/10.1112/blms.12460), every nontrivial zero up to height 1000 lies on the critical line. All such pairs contribute with the same sign. [Corollary 1.2 of the zero-count estimate](https://arxiv.org/pdf/2107.06506#page=2) gives $N(200)>67$ and $N(100)<39$ by substitution. In particular at least one pair has $100<t\le200$.
2. For that pair $C_\sigma>1/5$, $\cos 1>1/2$, and $w_\sigma(t)>e^{-5000}$ from the central Gaussian term alone. Also $D_t(x)-D_t(y)>1$, since $1<x<1.5$, $|y|<0.3$ and $t>100$. Thus the subtotal up to 1000 exceeds $e^{-5000}$.
3. For each shell $n<|t|\le n+1$, $n\ge1000$, the count is at most $2(n+1)^2$ by the same estimate and conjugation. Both samples have modulus below 2. The contribution of the shell to the absolute error in the difference is bounded by
$$
4(n+1)^2(n+2)\exp(1/32-(n-1)^2/18+2(n+1))<e^{-n^2/20}.
$$
The inequality follows by taking logs at 1000 and comparing derivatives thereafter. The sum of these bounds is less than $2e^{-50000}$ by comparison with a geometric series. Thus even arbitrary off-line zeros above 1000 cannot reverse the sign. This proves failure for each width in the stated interval, and for their convex mixtures. The same bounds work for the interior test $v=1/4$ using $x=3/4$, $y=1/4$ and $D_t(3/4)-D_t(1/4)>1$.

The zero-count bounds, Gaussian integral and tail estimates here are a written argument. Lean checks the algebraic sign steps and **tail_preserves_gap**, not the external zero tables or the whole analytic argument.

## Can a signed combination fit the first refinement?

The [experiment](check_normalization.py) fixes $a=1$ before choosing any heights and uses 65-digit working precision. It compares a finite derivative integral with width $1/3$ against whole-line widths $1/3$ and $1/2$. For $P(v)=(\Re Z(1/2+v)-\Re Z(1/2-v))/2$, the first-refinement results at $v=\pi/4$ are

| Positive heights paired | Finite window | Whole line, 1/3 | Whole line, 1/2 |
|---:|---:|---:|---:|
| 5 | 5.31e14 | −4045.6471 | −0.0299174 |
| 10 | 1.95e24 | −4045.6471 | −0.0299174 |
| 20 | 3.19e38 | −4045.6471 | −0.0299174 |
| 40 | −7.82e64 | −4045.6471 | −0.0299174 |

As a second finite-window test, use $E(u)=\exp[-u^2/(1-u^2)]$ for $|u|<1$ and zero elsewhere. All derivatives vanish at the boundary. At the first refinement the corresponding odd projections for 5, 10, 20 and 40 pairs are about $-9.60\times10^{15}$, $8.72\times10^{24}$, $2.13\times10^{39}$ and $1.32\times10^{64}$. Even the interior sample $v=1/4$ has magnitude $2.30\times10^{35}$ at 40 pairs. These finite-window values are numerical evidence only. The two whole-line columns have independent analytical bounds above.

For $E=bE_{1/3}+(1-b)E_{1/2}$ the midpoint is unchanged for any real b. Write p and q for the individual first-refinement responses. When $p\ne q$, the unique fitted value is $b=q/(q-p)$. Fitting the **first 20 pairs** gives $b\approx-0.00000739500651757$. At 40 pairs the first-refinement residual is below $10^{-40}$, but the same mixture gives approximately $-2.55\times10^{-7}$ at $v=1/4$ and $21788.0$ at the coarse node $v=\pi/2$. At the next cycle's first refinement $v=5\pi/4$ the 40-pair mixture gives $6.60\times10^{35}$. These large continued-lattice values come from the same exponential factor at larger inputs. Only $v=1/4$ in this comparison has both samples inside the open unit window. This is a diagnostic fit using the spectrum. It cannot serve as a zero-independent construction.

For a second sample with responses r and s, a common b requires $ps-qr=0$ (**two_sample_mix**). The 40-pair determinant for $v=\pi/4$ and $v=1/4$ is approximately $0.00103063344$. This determinant tests compatibility before fitting. It also explains why fitting one sample cannot establish the earlier single-odd-frequency hypothesis. A more promising candidate would need a structural mechanism for opposite signs or phases, an independent choice of parameters, and a derivation connecting its transform to the paper's actual contour.

## A stronger restriction if balance is required on an interval

This observation applies to any weight with the same two symmetries and an absolutely, locally uniformly convergent entire zero sum Z. The whole-line Gaussian mixtures meet these requirements. Take $f(x)=\Re Z(x)$ for real x.

* Conjugation of the zero list and $H(\overline\rho)=\overline{H(\rho)}$ give $Z(-x)=\overline{Z(x)}$. Thus f is even about zero.
* If $f(1-x)=f(x)$ on any open interval, real analyticity extends the equality to the entire real axis. Combining the two reflections gives $f(1+x)=f(x)$.
* The [collective phase identity](CollectiveCancellation.md) gives $Z(x)=-e^{ix}\overline{Z(x)}$, so $f(2\pi n)=0$ for every integer n. Since $2\pi$ is irrational, these points modulo one are dense. Continuity and period one give $f\equiv0$.
* A purely imaginary Z on the real axis then satisfies $Z(x)=e^{ix}Z(x)$. It vanishes away from the multiples of $2\pi$, hence everywhere by continuity and analytic continuation.

Consequently, for a symmetric real transform A and $M=A-f$, balance of M on an open interval forces the entire aggregate Z to vanish in this analytic class. This argument does not infer termwise vanishing, and a single balanced lattice sample does not give the interval hypothesis. It also explains why a sign change in the weight can help with a finite set of samples while leaving a much stronger global obstruction. This is a written deduction, separate from the Lean lemmas.
