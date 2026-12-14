# Successive refinement of the prime contribution

The [Lean file](PrimeRefinement.lean) proves exact compatibility for all positive integer refinements without any zero hypotheses. Sections 3 and 4 below give further arguments on paper. The uniform bound remains open.

## 1. The same primes at every scale

Use $h=1/(2a)>0$, $K_h(u)=(h-|u|)_+/h^2$, and write

$$
P_h(t)=\sum_p\frac{\log p}{\sqrt p}K_h(t-\log p),\quad
M_h(t)=W_h(1/2)e^{t/2},\quad F_h=M_h-P_h.
$$

Here $F_h$ excludes higher powers, unlike the all-power discrepancy in [ArithmeticEnergy.md](ArithmeticEnergy.md). In Lean **primes** is $P_h$ and **primeOnly** is $F_h$. The multiplier is $W_h(z)=(\sinh(hz/2)/(hz/2))^2$, extended by continuity at zero.

For $h=md$ and a positive integer $m$ define

$$
(\mathcal A_{m,d}f)(t)=
\frac1{m^2}\sum_{i,j=0}^{m-1}f(t+(i-j)d)
=\sum_{k=1-m}^{m-1}\frac{m-|k|}{m^2}f(t+kd).
$$

For each of $U=P,M,F$,

$$
U_{md}=\mathcal A_{m,d}U_d,\qquad
U_{mnd}=\mathcal A_{m,nd}\mathcal A_{n,d}U_d=\mathcal A_{mn,d}U_d.
$$

The order can be reversed. The weights count ordered pairs of subcells. They sum to one. All identities hold for every real $t$, so no lattice offset is omitted.

**Proof.** With $\Delta_d^2 B(t)=B(t+d)-2B(t)+B(t-d)$, one has

$$
d^2 F_d(t)=\Delta_d^2\left(4e^{t/2}-
\sum_p\frac{\log p}{\sqrt p}(t-\log p)_+\right).
$$

The second difference of a positive part is a triangle. The sum is locally finite. Summing the two first differences separately over the two indices telescopes to $\Delta_{md}^2$. Division by $(md)^2$ gives the average. This also works for the exponential and prime terms separately. See **primitive_second**, **prime_successive**, **primes_finite**, and **primes_successive**.

## 2. A prime-only difference with exact pole cancellation

At the first refinement, $d=h/2=1/(4a)$, the weights are $1/4,1/2,1/4$. Set

$$
c_d=\cosh^2(d/4),\qquad D_d(t)=P_{2d}(t)-c_dP_d(t).
$$

The double-angle identity gives $W_{2d}(z)=\cosh^2(dz/2)W_d(z)$, so $M_{2d}=c_dM_d$. Therefore

$$
D_d=c_dF_d-F_{2d},\qquad
4D_d(t)=2\cosh(d/2)F_d(t)-F_d(t-d)-F_d(t+d).
$$

The first formula is **contrast_cancel** in Lean. For $z=\rho-1/2$, the multiplier of the centered mode is

$$
W_d(z)\,[c_d-\cosh^2(dz/2)]
=W_d(z)\sinh(d/4+dz/2)\sinh(d/4-dz/2).
$$

When $-1/2<\Re z<1/2$ both hyperbolic sine arguments have positive real part. The bracket cannot vanish. For $\Re z\ne0$ the triangular multiplier also cannot vanish. Lean verifies this in **contrast_detects**. Thus the difference removes the growing pole while retaining all potential off-line modes. Some on-line modes can still be killed by the triangular multiplier.

## 3. Recovering the error from the prime-only difference

This is an additional paper argument. Fix $d>0$ and put $q=e^{-d/2}$. The exact inverse is

$$
F_d(t)=\frac{2}{\sinh(d/2)}
\lim_{N\to\infty}\sum_{j=-N}^{N}q^{|j|}D_d(t+jd).
$$

The boundary condition matters because $e^{t/2}$ and $e^{-t/2}$ solve the homogeneous recurrence. For the actual primes, $F_d(t)=o(e^{t/2})$ as $t\to+\infty$. Indeed the fixed-contour expansion in [ArithmeticEnergy.md](ArithmeticEnergy.md), divided by $e^{t/2}$, tends to zero by dominated convergence. Each nontrivial zero has real part strictly less than one, and the absolute smoothed coefficients are summable. The bounded higher powers and decaying tail also tend to zero after division. At sufficiently negative $t$, $P_d(t)=0$ and $F_d(t)=M_d(t)$.

To verify the inverse, abbreviate $F_j=F_d(t+jd)$. Multiply the recurrence by $q^{|j|}$ and sum over $-N\le j\le N$ for $N\ge1$. The result is

$$
4\sum_{j=-N}^N q^{|j|}D_d(t+jd)
=(q^{-1}-q)F_0+q^{N+1}(F_N+F_{-N})-q^N(F_{N+1}+F_{-N-1}).
$$

Both boundary terms vanish by the conditions just proved. This proves the formula without assuming RH.

Let $\|U\|_n=(\int_0^1 |U(d(n+r))|^2dr)^{1/2}$. If $\|D_d\|_n\le B$ for all $n\ge0$, enlarge $B$ to cover negative indices, of which only finitely many meet the prime sum's support. Minkowski's inequality for the finite sums and Fatou's lemma give

$$
\|F_d\|_n\le\frac{2B}{\sinh(d/2)}\frac{1+q}{1-q}.
$$

Likewise, a bound $\|D_d\|_n\le B_b e^{bdn}$ for $0<b<1/2$ transfers to $F_d$ with a finite geometric factor because $q e^{bd}<1$. The recurrence gives the reverse estimates. Consequently subexponential cell energy of $D_d$ is equivalent to subexponential cell energy of $F_d$, hence to RH under the arithmetic connection already described. This criterion uses only two prime sums, with no growing main term to subtract numerically.

## 4. Why consistency alone cannot give the estimate

For $0<\delta<1/2$, the family $U_d(t)=W_d(\delta)e^{\delta t}$ satisfies every refinement identity, by taking the same triangular average of $e^{\delta t}$ at every scale. Its cell energy grows like $e^{2\delta dn}$ and its two-scale difference retains that growth. Even the boundary condition $U_d=o(e^{t/2})$ holds. This tests the logic of refinement alone, not the distribution of primes.

The remaining task is an arithmetic estimate for the signed prime sum with kernel $K_{2d}-c_dK_d$. Its weighted integral against $e^{-u/2}$ is zero, but the squared sum contains cross terms from distinct primes. The exact refinement equations do not estimate those terms.

## 5. Numerical check

Run **python check_prime_refinement.py**. For $h=1/\pi$ the test compares direct refinement by six with subdivision by two then three, using 512 midpoint offsets in each coarse cell. It also evaluates the dyadic difference at fine width $h/2$. The table uses the coarse cells for all comparisons.

| Cell | Max error, direct six | Max error, two then three | Mean square of $D_{h/2}$ |
|---:|---:|---:|---:|
| 6 | 2.22e-15 | 2.22e-15 | 1.783978 |
| 16 | 8.88e-15 | 7.11e-15 | 0.563382 |
| 28 | 4.26e-14 | 2.84e-14 | 1.333861 |
| 36 | 1.71e-13 | 1.14e-13 | 0.713914 |

The small errors concern compatibility. The last column is a separate quantity whose uniform bound is unknown.
