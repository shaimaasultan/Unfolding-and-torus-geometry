# Complex folding and the lowest prime modes

[Lean proofs](PrimeFold.lean) · [Numerical check](check_prime_fold.py) · [Integer cycles](PrimeCycles.md)

## The edge and the midpoint

On the principal branch, $\log(-1)=i\pi$ and $(-1)^i=\exp(-\pi)$.
The opposite edge is $(-1)^{-i}=\exp(\pi)$ on that same branch.
We extend the original exponential carrier by taking complex $L$ with
$L(2a)=i\pi$. This gives

$$
e^{-2iL(2ar-a)}=G(r)=e^{2\pi(r-1/2)},\qquad
G(r)G(1-r)=1,\qquad G(r)=G(1-r)\iff r=1/2.
$$

The endpoint values differ, so this carrier is nonperiodic. The Fourier indices of the cell remain integers. The midpoint is an offset in the cell. Identifying it with the real part of a zeta zero would require another argument.

## What the reciprocal factors control

Applying both multipliers successively leaves every coefficient unchanged
(reciprocal_mode). The profile $z e^{2\pi i k r}$ has coefficient $z$
at $k$ for arbitrary complex $z$ (pure_mode). This rules out an amplitude
bound from reciprocity alone for generic profiles. Prime profiles have additional structure.

For a separate test I chose the auxiliary partition
$p(r)=G(r)/(G(r)+G(1-r))$, $q(r)=p(1-r)=1-p(r)$.
It preserves the original profile $f=pf+qf$ and introduces no additional overall normalization.
Write $A_k=c_k(pf)$ and $B_k=c_k(qf)$ with $c_k$ the unit-cell Fourier integral.
The parallelogram identity gives

$$
|c_k(f)|^2=2(|A_k|^2+|B_k|^2)-|A_k-B_k|^2.
$$

The subtracted square is a gap from an upper bound. A positive gap alone does not imply destructive interference. The actual cross term is $2\operatorname{Re}(A_k\overline{B_k})$, negative exactly when the gap exceeds half the doubled cost.

Apply this to the existing profiles $f_j(r)=V_d(d(j+r))$ for $j=2n,2n+1$,
with weights $(1+e^{-d})/2,1/2$ respectively. Sum over $k=-1,0,1$.
Denote the weighted doubled cost by $S_n$ and the weighted gap by $D_n$.
Then low_exact and low_upper give the unconditional result

$$
\mathrm{cycleBand}(d,n,1)=S_n-D_n\le S_n.
$$

## Remaining prime estimate

Suppose the combined powers at $\pm m$ are at most $b_n/m^2$ for every
$m\ge2$, with $b_n\ge0$. Then band_upper gives $F_n\le S_n-D_n+b_n$.
For $d>0$, fold_drift proves the existing contraction test if, for a fixed
$\delta>0$, this tail hypothesis and the following inequality hold eventually

$$
S_{n+1}+b_{n+1}+\delta\le
8(A_{n+1}-e^{-d}A_n)+D_{n+1}.
$$

Here $A_n$ denotes cellA. The eventual estimate remains open. The split
is exact, so proving a useful saving requires information about prime correlations.

## Numerical check

Run python check_prime_fold.py from this directory with NumPy. For $d=1/(2\pi)$
and $1\le n\le44$, both fine cells were integrated piecewise at orders 24 and 40
and checked against the analytic prime coefficients in check_prime_cycles.py.
The first pair includes both signs. These are floating-point checks without zero inputs.

| n | Constant | First pair | Cost | Gap | Low power |
|---:|---:|---:|---:|---:|---:|
| 7 | 6.047952 | 1.598919 | 13.391239 | 5.744368 | 7.646871 |
| 25 | 9.549088 | 1.964041 | 16.905043 | 5.391914 | 11.513129 |
| 44 | 1.643002 | 1.793435 | 5.801867 | 2.365430 | 3.436437 |

At cell 44 the aggregate cross term is approximately $3.436437-5.801867/2=+0.535503$.
Thus even a sizable gap can coexist with constructive interference.

## How the earlier sign criterion survives folding

The original [ordered prime-pair criterion](PrimeCrossTerms.md) uses the sign of the integrated sum over distinct primes. For this comparison we use its own residual
$f(r)=\mathrm{fineResidual}_d(h(n+r))=4\,\mathrm{contrast}_d(h(n+r))$.
This differs from the two outgoing profiles in the preceding test.

The positive shares exchange order at $r=1/2$. For real prime contributions $x,y$ at the same offset, $p(r)x\,q(r)y<0$ exactly when $xy<0$ (edge_pair_sign). This preserves each crossing. A variable positive weight can still change the sign of an integral containing both signs.

Write $X_k=2\operatorname{Re}(A_k\overline{B_k})$. Lean proves
$X_k\le0$ exactly when the squared difference exceeds or equals half the doubled cost.
For the entire spectrum, edge_cross_sum proves

$$
\sum_{k\in\mathbb Z}X_k
=\int_0^1 2p(r)q(r)|f(r)|^2\,dr\ge0.
$$

This follows by subtracting Parseval for the two shares from Parseval for their sum.
Since $G(r)G(1-r)=1$, the weight is $2/(G(r)+G(1-r))^2$.
At either edge it is $2/(e^\pi+e^{-\pi})^2$, and at the midpoint it is $1/2$.

Let $L_n,O_n$ be the original like-sign and opposite-sign ordered pair masses and $A_n$ the diagonal sameMean. The theorem folded_dominance gives

$$
L_n\le O_n\quad\Longleftrightarrow\quad
\sum_{k\in\mathbb Z} (|A_k|^2+|B_k|^2+X_k)\le16 A_n.
$$

Here the coefficient $A_k$ refers to the first share, distinct from the diagonal $A_n$.
The factor 16 comes from squaring the residual factor 4. The theorem folded_suffices applies the existing dominance_suffices theorem to this eventual inequality. No RH assumption enters the implication. Establishing eventual dominance remains open.

### Comparing signs on identical cells

Run python check_fold_sign.py. The test uses $h=2d=1/\pi$, the actual prime residual and 20- and 32-point quadrature per affine interval. The last column uses the spatial Parseval integral. The first column is in contrast units and the remaining columns in residual units.

| Cell | $L_n-O_n$ | $X_0$ | $X_{-1}+X_1$ | All folded cross terms |
|---:|---:|---:|---:|---:|
| 6 | 0.291985 | -9.099721 | 9.200465 | 2.041328 |
| 7 | -1.177413 | -0.489528 | 1.369316 | 1.975106 |
| 44 | -14.544481 | 0.417595 | -0.847221 | 0.231940 |

Of cells 1 through 44, 38 had negative ordered prime cross terms, five positive and one within $10^{-8}$ of zero. In 33 of the 38 negative cases the combined low folded cross term was positive. The numerical signs distinguish the two tests. They give no eventual estimate.

## Successive cell refinement with the folding edge

Keep the prime kernel width $d>0$ fixed. On a parent of width $2h$ let $f$ be the normalized residual profile. The children $l(r)=f(r/2)$ and $s(r)=f((r+1)/2)$ have indices $2n,2n+1$ at width $h$. For real frequency $u$ write $C_f(u)=\int_0^1 f(r)e^{-2\pi iur}\,dr$. The theorem residual_transfer proves

$$
2 C_f(u)=C_l(u/2)+e^{-i\pi u}C_s(u/2).
$$

The mean averages the child means. Mode 1 takes half the difference of the child samples at $1/2$. Mode 2 averages their integer first modes. The half samples are integrals on the unit interval, outside the integer Fourier basis. Repeating this identity brings in quarter frequencies.

The folding edge scales exactly (edge_children)

$$
G(r/2)^2=e^{-\pi}G(r),\qquad G((1+r)/2)^2=e^\pi G(r).
$$

For the first share of the parent the inherited_fold theorem uses $p(r/2)l(r)$ and $p((1+r)/2)s(r)$. Resetting both children to $p(r)$ would change the folded coefficients. Summing both complementary shares returns the original residual.

### Exact criterion for a decrease on combining two cells

Define $E(g)=\sum_{k=-1}^1|C_g(k)|^2$ and $H(g)=\sum_{k=-1}^1|C_g(k/2)|^2$. The defect is

$$
D=\frac{|C_l(0)-C_s(0)|^2+
\sum_{\sigma=\pm1}|C_l(\sigma/2)+C_s(\sigma/2)|^2}{4}.
$$

By transfer_energy and transfer_contraction_iff,

$$
E(f)+D=\frac{H(l)+H(s)}2,\qquad
E(f)\le\frac{E(l)+E(s)}2
\iff D\ge\frac{H(l)-E(l)+H(s)-E(s)}2.
$$

Thus the nonnegative defect controls a decrease only if it covers the change in frequency samples. This is a comparison of three modes. The complete normalized energy of the parent equals the average of the child energies by change of variables.

### Two successive tests

Run python check_fold_transfer.py with NumPy. The test fixes $d=1/(2\pi)$ and starts at $h=1/\pi$. It integrates the piecewise affine prime residual by 16-point Gauss quadrature on each interval and checks independently computed parent coefficients. The first level also checks the inherited folding shares.

| Width change | Parent indices | Parent low energy below child average | Range of ratios |
|---|---|---:|---:|
| $h$ to $2h$ | 1 through 21 | 20 of 21 | 0.02151 to 1.06461 |
| $2h$ to $4h$ | 1 through 10 | 10 of 10 | 0.00718 to 0.11685 |

At the first level parent 3 combines cells 6 and 7. The half-sample average is 20.346101 and the defect is 3.280451. Their difference 17.065650 exceeds the child integer-mode average 16.029911. These finite floating-point results do not settle eventual contraction. Changing the kernel width as well requires the separate prime refinement law.

## Simultaneous kernel and cell refinement

Theorems sibling_ratio and normalized_step verify the geometric invariants

$$
G((1+r)/2)/G(r/2)=e^\pi,\qquad
[G(r+1/m)/G(r)]^{m/2}=e^\pi\quad(m>0).
$$

For the prime residual $R_d$ the change in kernel has a separate effect. Put $M=e^{d/2}+e^{-d/2}$, and let $S$ sum the translates at $\pm d$. The centered residual applies $M-S$ to the prime error. At twice the width the centered operator becomes $M^2-S^2$, since $M_{2d}=M^2-2$ and the two outer translations sum to $S^2-2I$. The dyadic triangle averages the prime error by $(S+2I)/4$. Thus residual_double gives

$$
R_{2d}(t)=\tfrac14\sum_{j=-2}^2 w_j R_d(t+jd),
\qquad w=(1,M+2,2M+2,M+2,1).
$$

These coefficients after division by four sum to $M+2$. A constant input to this linear combination is amplified, so the operator alone gives no general contraction. No extra division by this sum was applied.

For each child $j$ let $f_j$ be its original residual and $g_j$ the five-shift combination on the same interval. Apply the Fourier transfer above to $g_{2n},g_{2n+1}$ with the inherited shares. Write $\Delta_j=H(g_j)-E(f_j)$. Theorem simultaneous_balance proves

$$
E(\text{parent at }2d,2h)-\tfrac12(E(f_{2n})+E(f_{2n+1}))
=\tfrac12(\Delta_{2n}+\Delta_{2n+1})-D(g_{2n},g_{2n+1}).
$$

This separates the change in the half-frequency samples from the nonnegative transfer defect. The geometric invariant alone does not fix the sign of this difference.

### Numerical comparison

Run python check_fold_joint.py. The initial widths are $h=2d=1/\pi$. Each row doubles both widths. The ratio is parent three-mode energy divided by average child three-mode energy. No zero data enter the calculation.

| Child scale | Parent indices | Ratios below one | Minimum | Maximum |
|---|---|---:|---:|---:|
| $d,h$ | 1 through 21 | 21/21 | 0.002173 | 0.246152 |
| $2d,2h$ | 1 through 10 | 10/10 | 0.011181 | 0.394278 |

For first-level cell 3 the average child energy is 16.029911. The parent has 17.065650 at fixed kernel width and 3.945787 at doubled width. The latter change is approximately $-10.915945-1.168179$.

The script compares direct parent integrals with shifted child integrals for both the full profile and its first folding share. The sieve covers through $\lceil\exp(48h)\rceil$ using the initial $h$. The last coarse kernel needs four initial cell widths beyond its right endpoint. An earlier trial at $46h$ truncated this support and was discarded. The script checks support before testing. The numbers are floating-point observations on nested intervals. They do not establish eventual contraction, a bound for all modes, or RH.

## Analytical limits of five-term cancellation

### An exact calibrated counterexample

The simultaneous comparison fails for some actual prime cells, even with the geometric ratio in force. Take

$$
d=\frac{\log 2}{6},\qquad a=\frac{3}{2\log 2},\qquad h=2d.
$$

Here $0<a<\pi$ and $\mathrm{gammaWidth}(\Gamma(a))=1/(4a)=d$. The parent angle is $a/2$ when the width doubles. No zero height is supplied. This example uses the continuous calibration in GammaCells. It makes no assertion about a restriction to a discrete set of heights.

The two fine cells with indices 0 and 1 cover $[0,4d]$. The widest triangle in $R_d$ has radius $2d$. Thus $t+2d\le6d=\log 2$ throughout both cells. At contact the tent value is zero. All fine Fourier coefficients vanish.

On the parent the radius is $4d$, and $8d<\log 3$. Only the prime 2 can contribute, and the narrower subtracted triangle is still zero. In parent offset coordinates the exact expression is

$$
R_{2d}(4dr)=\frac{6}{\sqrt 2}\max(0,r-1/2),\qquad 0\le r\le1.
$$

The contribution enters precisely at the balance point. Integrating gives mean $3/(4\sqrt 2)$ and mean power $9/32$. Thus the three-mode energy is at least $9/32$ while the fine average is zero. Lean proves the ramp formula, positivity of its mean power and the strict increase. The explicit integral value here follows by elementary integration. The earlier 31 tests began at parent index 1 and used different widths.

### Exact action on a translation mode

Write $M=2\cosh(d/2)$. Suppose $f(t-d)+f(t+d)=2c f(t)$ for every $t$. The theorem five_mode gives the multiplier

$$
g_d(c)=\frac{(1+c)(M+2c)}{2}.
$$

For a global wave $f(t)=e^{i\omega t}$, $c=\cos(\omega d)$. At $c=-1$ the interaction vanishes. If $2\le M\le3$ and $-1\le c\le-1/2$, the amplitude multiplier lies in $[0,1/2]$, so the mode power drops by at least three quarters. For $c\ge0$ the multiplier is at least one. The constant has gain $M+2$. At parent wavelength $4d$ the gain is $M/2=\cosh(d/2)>1$. These are global translation modes. Local Fourier coefficients of the prime residual involve values outside the integration cell.

For successive doublings put $N=2^j$, $\theta=\omega d$ and $z=d/2+i\theta$. Repeated double-angle identities give

$$
\prod_{\ell=0}^{j-1} g_{2^\ell d}(\cos(2^\ell\theta))
=
\frac{1}{N^2}
\left(\frac{\sin(N\theta/2)}{\sin(\theta/2)}\right)^2
\left|\frac{\sinh(Nz/2)}{\sinh(z/2)}\right|^2.
$$

Use the continuous limit at removable singularities. Indeed each factor is $4\cos^2(\theta/2)|\cosh(z/2)|^2$ at its own scale. This product derivation is analytical. Lean checks the single-step multiplier and bounds. A wave with $\theta=\pi/2$ is annihilated at the second step, while the constant grows at every step.

The geometric ratio and calibration therefore allow both suppression and growth. The boundary example rules out uniform cell-by-cell contraction through the origin. It leaves eventual large-cell dominance open. A sufficient proof still needs an arithmetic estimate on the contributions from the shifted windows, including the primes newly reached at each edge.

## Exact midpoint contact and the full set of incoming primes

Fix $d=1/(4a)$, $0<a<\pi$, as given by gamma_width. The parent cell is
$[4nd,4(n+1)d]$ with midpoint $t_*=(4n+2)d$. Write $w_p=\log(p)/\sqrt p$
and $R_{s,p}=4\,\mathrm{signedTerm}(s,p,\cdot)$.

### Exact right-hand contact

A right-hand tent starts precisely at the midpoint when $\log p=(4n+6)d$.
At fixed $d$ there is at most one such pair $(n,p)$. Two contacts would imply
$p^{4m+6}=q^{4n+6}$, so primality gives $p=q$ and then $m=n$.
A second right-hand contact at width $2d$ would require $4n+6=2(4m+6)$,
impossible modulo four. Lean proves hit_unique, hit_no_double and gamma_no_hit.
The ratio $e^\pi$ holds on every cell regardless of whether this contact occurs.

Tracking this prime at the **same spatial point** gives

$$
R_{2d,p}(t_*)=0,\qquad R_{4d,p}(t_*)=\frac{w_p}{4d},\qquad
R_{8d,p}(t_*)=\frac{w_p(3-4\cosh^2(2d))}{16d}.
$$

The last two terms have opposite signs. Their sum is
$w_p(7-4\cosh^2(2d))/(16d)$, so exact cancellation would require
$\cosh^2(2d)=7/4$. This sum is a diagnostic across widths, not the Fourier energy of a parent cell. Lean verifies the formulas in hit_track, hit_sign_change and hit_two_sum.

### Incoming primes over the whole cell

The widened kernel newly includes the outer intervals
$4d\le|\log p-t_*|<6d$. On the entire parent cell, outer_ramp proves

$$
R_{d,p}(t)=0,\qquad R_{2d,p}(t)=
\frac{w_p}{4d^2}\max(0,4d-|t-\log p|).
$$

Consequently all these terms are nonnegative and their pointwise pair products are nonnegative. Their means reinforce each other. At the original midpoint, outer_reversal proves each of these primes is positive at width $4d$ and negative at width $16d$. This comparison holds with the observation point fixed. Changing widths and changing the cell index are different operations.

For a right ramp active on the final fraction $b$ of the window, $0<b\le1/2$, integration gives coefficients

$$
u_0=\frac{w_p}{d}\frac{b^2}{2},\qquad
u_1=\frac{w_p}{d}\left[-\frac{b}{2\pi i}
+\frac{e^{2\pi i b}-1}{(2\pi i)^2}\right].
$$

A left ramp has the conjugate first coefficient. The real part is nonnegative on both sides. These integrals are derived here and used in the numerical check.

### Required interaction with retained primes

Let $U$ be the coefficients of the incoming primes and $V$ those of all retained primes on the parent. Let $E$ sum squared magnitudes at $0,\pm1$, and $B$ be the average of the two fine energies in those modes. Given the additive coefficient split, Lean's entry_budget gives

$$
E(U+V)\le B\iff
2\operatorname{Re}\sum_{k=-1}^1 U_k\overline{V_k}
\le B-E(U)-E(V).
$$

For a negative right-hand side this requires a quantitative negative correlation. The sign change across widths does not establish its size. Proving this inequality eventually for the complete prime distribution remains open. Even a proof for these three modes would still need a separate argument for the rest of the spectrum.

Run python check_fold_entries.py. The test compares analytic incoming ramps plus independently integrated retained terms with a direct parent calculation at the same 31 pairs as the simultaneous test. The first level starts at $d=1/(2\pi)$ and the second at twice that width. All values are floating-point diagnostics.

| Level | Parent | Incoming power | Retained power | Cross term | Parent power | Fine average |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 8.556387 | 9.144966 | -16.484650 | 1.216703 | 30.683372 |
| 1 | 21 | 50358.262679 | 50368.902160 | -100727.072716 | 0.092123 | 17.513356 |
| 2 | 10 | 56909.316025 | 56871.101357 | -113780.410120 | 0.007262 | 0.148290 |

The cross term was negative in all 31 tests. The smallest fine average minus parent power was 5.58664 at the first level and 0.05307 at the second level. These margins are sample minima only.

## Relative alignment of incoming and retained primes

**Analytical result.** For fixed $d=1/(4a)>0$, $0<a<\pi$, and each $k=0,\pm1$, the actual prime coefficients satisfy

$$
V_{n,k}/U_{n,k}=-1+O_d(e^{-b\sqrt{T}}),\qquad T=4nd,\quad n\to\infty,
$$

for some $b>0$. Here $U$ denotes enteringCoeff and $V$ denotes retainedCoeff. In particular both are eventually nonzero, their magnitude ratio tends to one and their relative unit phase tends to $-1$. No RH input is used. The following proof uses an external prime number theorem estimate.

### 1. Weighted prime sums

Let $\vartheta(x)=\sum_{p\le x}\log p$. The unconditional [Fiori, Kadiri and Swidinsky bound for the Chebyshev function](https://arxiv.org/abs/2204.02588) implies $\vartheta(x)=x+O(x e^{-b\sqrt{\log x}})$ after decreasing $b>0$. Indeed the difference from $\psi$ is at most $O(\sqrt{x}\log^2 x)$ by counting higher powers trivially.

For bounded, compactly supported piecewise smooth $F$ of bounded variation, partial summation gives

$$
\sum_p\frac{\log p}{\sqrt p} F(\log p-T)
=e^{T/2}\left[\int e^{y/2}F(y)\,dy + O_F(e^{-b\sqrt T})\right].
$$

On the support $x\asymp_F e^T$, the weight $x^{-1/2}F(\log x-T)$ has supremum and variation $O_F(e^{-T/2})$. Integrate against $d(\vartheta-x)$ piece by piece. Individual endpoint atoms contribute at most $O_F((T+1)e^{-T/2})$ before factoring out $e^{T/2}$. The main term follows by substituting $x=e^{T+y}$ in the ordinary integral. Apply this argument to real and imaginary parts.

### 2. The full coefficient has zero leading term

Write $K_s(u)=(s-|u|)_+/s^2$ and
$H(u)=4[K_{4d}(u)-\cosh^2(d/2)K_{2d}(u)]$. For a parent define

$$
F_k(y)=\int_0^1 e^{-2\pi i k r} H(4dr-y)\,dr.
$$

This function is Lipschitz and supported on $[-4d,8d]$. Its weighted integral factors by Fubini into the integral of $e^{(2d-2\pi i k)r}$ over the unit interval times $\int e^{-u/2}H(u)\,du$. The second factor vanishes exactly since

$$
\int e^{-u/2}K_s(u)\,du=\left(\frac{\sinh(s/4)}{s/4}\right)^2
$$

and $\sinh(2x)=2\sinh(x)\cosh(x)$. Thus $U_{n,k}+V_{n,k}=O_d(e^{T/2-b\sqrt T})$. The triangle normalization produces the cancellation. The geometric ratio $e^\pi$ remains valid but the two complementary fold shares sum to one and drop out of this calculation.

### 3. The entering coefficient has nonzero leading term

Restrict $F_k$ to $J=(-4d,-2d]\cup[6d,8d)$. The restriction still has bounded variation. Then

$$
U_{n,k}=e^{T/2}(A_k+O_d(e^{-b\sqrt T})),\qquad
A_k=\int_J e^{y/2}F_k(y)\,dy.
$$

The incoming ramps above have strictly positive mean on the interiors. Their first coefficient has real part $(1-\cos(2\pi b'))/(4\pi^2d)$ per unit prime weight, with active fraction $0<b'\le1/2$. Reflection conjugates the coefficient and preserves this real part. Hence $\operatorname{Re}A_k>0$ for all three modes. Dividing the full coefficient by $U_{n,k}$ proves the relative alignment claim. This uses the prime distribution together with the normalization. In mode zero both coefficients are real, so their signs are eventually opposite. In the first pair only asymptotic phase opposition follows.

### 4. The remaining rate

Set $B_n=\mathrm{childBudget}(d,n)$ and $\epsilon_{n,k}=1+V_{n,k}/U_{n,k}$. The exact condition for contraction once the denominators are nonzero is

$$
\sum_{k=-1}^1 |U_{n,k}|^2 |\epsilon_{n,k}|^2 \le B_n.
$$

One sufficient allocation is $|\epsilon_{n,k}|\le \sqrt{B_n/3}/|U_{n,k}|$ in every mode. Its scale is $\sqrt{B_n}e^{-T/2}$. The prime number theorem gives only an absolute energy upper estimate of order $e^{T-2b\sqrt T}$ and supplies no matching lower bound on the fine energy. Both sides have lost their leading terms. Relative alignment alone cannot settle the comparison.

For arbitrary complex $x,y$, the exact errors are $(|x|-|y|)^2$ and $2(|x||y|+\operatorname{Re}(x\bar y))$. Both are nonnegative and sum to $|x+y|^2$, even if either coefficient vanishes. The second is $|x||y|$ times the squared distance between the unit directions of $x$ and $-y$ when both are nonzero.

### Verification boundary

Lean proves the finite coefficient split actual_parts, the nonnegative phase error and exact three-mode identity actual_polar_budget. The theorem alignment_limit assumes the two scaled limits proved analytically above, with scale $s_n=e^{T/2}$. The external prime estimate, partial summation and nonvanishing of $A_k$ have not been formalized. The theorem rate_suffices is conditional on its quantitative bound. Eventual contraction is open.

The NumPy script check_fold_entries.py tests the error identity in all 31 comparisons. These are finite floating-point results.

| Level and cell | Magnitude error | Phase error | Parent energy | Fine average |
|---|---:|---:|---:|---:|
| 1, 21 | 0.00058148 | 0.09154148 | 0.09212296 | 17.51335581 |
| 2, 10 | 0.00690100 | 0.00036111 | 0.00726210 | 0.14828988 |
