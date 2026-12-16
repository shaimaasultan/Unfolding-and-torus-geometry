# Integer cycles and the two newly entering prime energies

[Lean proofs](PrimeCycles.lean) · [Numerical check](check_prime_cycles.py) · [Successive cells](GammaCells.md) · [Cycle convention](IntegerPiCycles.md)

## Transfer to one fine cell

Fix $0<a<\pi$, $d=1/(4a)$, $h=2d$, $\lambda=e^{-d}$ and $p=e^{d/2}$. The full prime sum gives $V_d(x)=pP_d(x)-P_d(x+d)$. In each fine cell use the normalized coordinate $r$ and set

$$
f_j(r)=V_d(d(j+r)),\qquad
c_{j,k}=\int_0^1 f_j(r)e^{-2\pi i k r}\,dr.
$$

The choice here is to apply the paper's window map $u=2ar-a$ separately to each fine cell. For $L(2a)=k\pi$ the carrier is $e^{-2iLu}=(-1)^k e^{-2\pi i k r}$. Lean proves the projection identity and preservation of squared magnitude in **cycle_carrier**, **cycle_projection** and **projection_power**. Negative frequencies are the conjugate partners for real profiles. The zero coefficient is the cell mean. This use of all integer cycles varies $L$ at fixed $a$. A simultaneous requirement $\Gamma(a)=2L$ would select at most one positive order at fixed $a$. It cannot be imposed on every Fourier term.

## Exact power and contraction

Put

$$
C_{n,k}=\frac{(1+\lambda)|c_{2n,k}|^2+|c_{2n+1,k}|^2}{2},\qquad
S_n(K)=\sum_{|k|\le K} C_{n,k}.
$$

Lean's **fresh_parseval** gives $F_n=\sum_{k\in\mathbb Z} C_{n,k}$ with convergence, without RH. The proof uses the half-open interval $(0,1]$ to represent the circle. No assumption equates the two endpoint values of the prime profile. Different orders contribute nonnegative powers. Cancellation can occur inside each coefficient when adding the primes. A partial sum alone gives a lower bound.

For any upper estimates $U_j\ge F_j$ write $m_n=8(A_{n+1}-\lambda A_n)-U_{n+1}$. The earlier cell recurrence yields

$$
B_N-8A_N\le\lambda^N(B_0-8A_0)-\sum_{j=0}^{N-1}\lambda^{N-1-j}m_j .
$$

A fixed positive eventual margin suffices. The weighted test also permits individual negative margins. **finite_cycle_drift** and **weighted_cycle_test** establish the implications in Lean given the band and tail bounds. The proof of eventual success for the actual sequence is still open. **all_cycles_iff_rh** uses the existing contour and higher-power hypotheses to characterize a uniform bound on every finite set of powers across all cells.

## Tail estimate from the prime kernel

The following piecewise integration is on paper. Its coefficient inequalities enter Lean as explicit hypotheses. For a fine cell let $v=(\log \ell-jd)/d$ for each prime $\ell$, $w=(\log\ell)/(d\sqrt\ell)$ and $T(x)=\max(0,1-|x|)$. The summand is $w[pT(r-v)-T(r+1-v)]$. Only $-1<v<3$ contributes in the interior. At positions $v-2,v-1,v,v+1$ the slope changes are respectively $w$ times

$$
-1,\quad p+2,\quad -2p-1,\quad p .
$$

Keep only knots $z$ strictly inside $(0,1)$ with slope changes $b_z$. Write $f=f_j$, $c_k=c_{j,k}$, $J=|f(1)-f(0)|/(2\pi)$ and $D=2\sum_z|b_z|/(2\pi)^2$. Integrating each linear piece twice, with $\omega=2\pi i k$ and $k\ne0$, gives

$$
c_k=\frac{f(0)-f(1)}{\omega}+
 \frac{\sum_z b_z(e^{-\omega z}-1)}{\omega^2},
\qquad |c_k|\le J/|k|+D/k^2.
$$

The term $-1$ accounts for the net difference of the endpoint slopes. The mean is $(f(0)+f(1)-\sum_z b_z z(1-z))/2$. For $K\ge1$, set $b=(1+\lambda)(J_{2n}+D_{2n}/(K+1))^2+(J_{2n+1}+D_{2n+1}/(K+1))^2$. Then $C_{n,k}+C_{n,-k}\le b/k^2$ for $k>K$. Lean's **band_upper** sums this using $1/k^2\le 1/(k-1)-1/k$ and gives $F_n\le S_n(K)+b/K$.

## Eliminating the unknown endpoint difference

For $\sigma=\pm1$ and integers $k>K>0$ the two boundary terms cancel in $kc_{\sigma k}-Kc_{\sigma K}$. Its norm is at most $D(1/k+1/K)\le 2D/K$. This is the **JumpComparison** input. With $D_*^2=(1+\lambda)D_{2n}^2+D_{2n+1}^2$, Lean's **jump_upper** gives

$$
F_n\le S_n(K)+2K(C_{n,K}+C_{n,-K})+8D_*^2/K^3.
$$

For any integer $M\ge1$, one of the $M$ indices $M<K\le2M$ has paired power at most $S_n(2M)/M$. The theorems **small_edge** and **finite_reduction** therefore give

$$
S_n(2M)\le F_n\le5S_n(2M)+8D_*^2/M^3.
$$

The following growth estimate is on paper. Put $X=2nd$. All active log primes in the two profiles lie in $[X-d,X+4d]$. Each prime supplies at most one interior knot per profile. The [elementary Chebyshev bound](ArithmeticEnergy.md#4-removing-the-higher-prime-powers-unconditionally) gives $\sum_{\ell\le y}\log\ell=O(y)$ over primes. Consequently $D_j=O_d(e^{X/2})$ for both profiles, by bounding $1/\sqrt\ell$ by $e^{-(X-d)/2}$. Set $M_n=\lceil e^{X/3}\rceil$. Then

$$
F_n\le 5S_n(2M_n)+O_d(1).
$$

This is independent of zero heights. It reduces the desired control to a **growing** finite band. For example, $S_n(2M_n)=o(n)$ would suffice because the [diagonal asymptotic](PrimeCrossTerms.md) makes $8(A_n-\lambda A_{n-1})$ grow linearly with positive slope. No estimate of that strength for the band is established here. The cutoff cannot be held fixed on the basis of this argument.

## Numerical check

Run the linked Python script with NumPy. For $\Gamma(a)=2$, $a=\pi/2$, $d=1/(2\pi)$ it integrates all active prime tents and independently computes Fourier coefficients from their slope changes. It checks the direct tail estimate, the boundary comparison and the finite reduction for $K=256$, $M=128$. The weighted test uses the sharper direct bound $S_n(K)+b/K$, with the initial excess computed directly. All values are floating-point checks.

| Destination | Constant power | Paired first power | Band through 256 | Direct tail bound | Actual $F_n$ | Upper bound on $B_n-8A_n$ |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 6.047952 | 1.598919 | 8.524874 | 0.004735 | 8.529538 | 27.549572 |
| 16 | 3.521082 | 1.022954 | 4.672393 | 0.000672 | 4.672953 | 13.638136 |
| 25 | 9.549088 | 1.964041 | 11.697177 | 0.001609 | 11.698180 | −15.244751 |
| 28 | 7.993105 | 2.720428 | 11.759998 | 0.010070 | 11.767068 | −27.270141 |
| 44 | 1.643002 | 1.793435 | 3.680561 | 0.057884 | 3.681897 | −76.683542 |

At cell 25 the first three orders alone contribute 11.513129, above the one-step allowance of about 11.457754. The weighted test still succeeds there. It succeeded on cells 21–44 and was inconclusive on cells 1–20. This does not decide eventual contraction.
