# Distinct primes in the two-scale energy

**Main result.** The remaining estimate can be phrased as an eventual sign condition. For fixed widths, the ordered distinct-prime contribution must eventually be nonpositive. The implication from this sign to subexponential energy is elementary. The converse for zeta uses the earlier arithmetic argument and the growth of the diagonal. Proving the sign for every sufficiently late cell remains open.

## Cell identity

Keep the smoothing width $d>0$ separate from the integration width $h>0$. For the first refinement use $h=1/(2a)$ and $d=h/2$. Set

$$
c=\cosh^2(d/4),\quad K_d(u)=(d-|u|)_+/d^2,\quad
H(u)=K_{2d}(u)-cK_d(u),\quad v_p(t)=\frac{\log p}{\sqrt p}H(t-\log p).
$$

Use $\langle f\rangle_n=h^{-1}\int_{nh}^{(n+1)h}f(t)\,dt$. The [two-scale difference](PrimeRefinement.md) is $D_d(t)=\sum_p v_p(t)$. With ordered pairs, both $(p,q)$ and $(q,p)$ are included.

$$
E_n=\langle D_d^2\rangle_n=A_n+C_n,\quad
A_n=\sum_p\langle v_p^2\rangle_n,\quad
C_n=\sum_{p\ne q}\langle v_pv_q\rangle_n .
$$

Only $e^{nh-2d}<p,q<e^{(n+1)h+2d}$ contribute, and pairs require $|\log(p/q)|<4d$. These restrictions alone do not determine the sign. The kernel is negative in the central interval $|u|<d(4c-2)/(4c-1)$ and positive in the outer wings up to $2d$. One pair can contribute with both signs at different offsets.

## Unconditional Lean results

[PrimeCrossTerms.lean](PrimeCrossTerms.lean) uses the actual prime sum. The following results require neither a contour identity nor a hypothesis on the zeros.

* **contrast_energy** and **integrated_pairs** prove the cell identity and interchange of the finite sums with the integral.
* **diag_bound** puts $A_n\le 2e^{h+4d}[(h(n+1)+2d)(1/(2d)+c/d)]^2$. The bound follows by using the maximum possible number of integers in the support, the minimum possible contributing prime in the denominator, and the maximum possible logarithm. **diagonal_subexp** absorbs this polynomial into any positive exponential.
* **prime_cross_criterion** proves that $E_n=O_\epsilon(e^{\epsilon hn})$ for every $\epsilon>0$ if and only if for every $\epsilon>0$ there is a constant $B_\epsilon\ge0$ with $C_n\le B_\epsilon e^{\epsilon hn}$ eventually. Only an upper bound is required since $C_n\ge-A_n$.
* **sparse_pairs** bounds the absolute contribution of selected ordered pairs by $K A_n$ after integration, provided every prime has at most $K$ incoming and outgoing partners. The formal lemma is pointwise and follows from $2|xy|\le x^2+y^2$.

For example, all pairs with $0<|p-q|\le L$ have at most $2\lfloor L\rfloor$ partners per prime. Their contribution is subexponential even for $L=L_n$ growing subexponentially in $n$. Thus the one-sided criterion is unchanged if these pairs are removed. The uncontrolled part involves many possible gaps. A fixed-gap result alone cannot control it.

## What the prime number theorem gives

The remaining calculations are on paper. Put $T=nh$. Use the [prime number theorem with error term, Elkies, p. 1](https://people.math.harvard.edu/~elkies/M229.09/pnt.pdf). Its bound for $\psi$ also applies to $\vartheta(x)=\sum_{p\le x}\log p$ after subtracting the $O(\sqrt x\log x)$ higher powers estimated in [ArithmeticEnergy.md](ArithmeticEnergy.md).

At fixed $t$ the diagonal is the integral of $(\log x)H(t-\log x)^2/x$ against $d\vartheta(x)$. On its support $x\asymp_d e^t$ that function has total variation $O_d((1+t)e^{-t})$, by its finitely many smooth pieces. Partial summation replaces $d\vartheta$ by $dx$ with error $O_d((1+t)e^{-b\sqrt t})$ for some $b>0$. Putting $u=t-\log x$, evenness eliminates the integral of $uH(u)^2$. Hence

$$
A_n=I_d(T+h/2)+o(1),\qquad
I_d=\int H(u)^2du=\frac{1/3+2c^2/3-5c/6}{d}>0.
$$

Here $\int K_d^2=2/(3d)$ and $\int K_{2d}K_d=5/(12d)$. In particular the diagonal diverges linearly.

For $H_\pm=\max(\pm H,0)$, the identity $\int H(u)e^{-u/2}du=0$ gives equal positive masses $J=\int H_+(u)e^{-u/2}du=\int H_-(u)e^{-u/2}du$. The same partial summation with $H_\pm(t-\log x)/\sqrt{x}$ gives positive and negative magnitudes $J e^{t/2}+O_d(e^{t/2-b\sqrt t})$ separately. Thus the like-sign and opposite-sign ordered cross terms have leading terms

$$
\pm 2J^2\frac{e^h-1}{h}e^T .
$$

They cancel to leading order. Squaring the remaining difference still only gives $E_n=O_{d,h}(e^{T-2b\sqrt T})$ by this estimate. Its exponential rate is too large to prove the desired result.

## The eventual sign criterion

If $C_n\le0$ eventually, then $0\le E_n\le A_n$ eventually. This suffices for subexponential energy. Conversely, bounded energy and $A_n\to\infty$ give $C_n<0$ eventually. Lean checks these implications in **sign_suffices** and **sign_of_bounded**, with divergence an explicit premise in the second result.

For the actual primes, the [inverse recurrence](PrimeRefinement.md) and the [fixed-contour expansion](ArithmeticEnergy.md) give the rest of the implication on paper. Subexponential energy implies RH, and RH implies uniformly bounded energy. Fixed positive integration widths are interchangeable by covering each cell with a bounded number of cells of the other width. The starting times of those cells differ by a bounded amount, preserving every subexponential estimate. Consequently for each fixed $h,d>0$,

$$
\mathrm{RH}\quad\Longleftrightarrow\quad
C_n\le0\ \text{for every sufficiently large }n .
$$

Under RH the stronger relation $C_n=-I_d(T+h/2)+O_{d,h}(1)$ follows. This does not establish the eventual sign independently of RH. In particular, sign changes are allowed in every finite initial segment.

## Numerical check

[check_prime_cross.py](check_prime_cross.py) uses $h=1/\pi$, $d=h/2$ and all cells 0 through 44. It splits the integration at every translated knot and zero of the kernel. Between consecutive breakpoints the sums are affine, so their squares integrate by the quadratic formula. Prefix sums avoid enumerating all pairs. For cells 0 through 16 the script also tests the diagonal and total ordered cross term against a direct pair matrix using two Gauss points per piece.

| Cell | Active primes | Diagonal | Like-sign pairs | Opposite-sign pairs | Net cross | Energy |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 1.492003 | 0.303849 | −0.011864 | 0.291985 | 1.783988 |
| 16 | 33 | 5.159166 | 33.957347 | −38.553118 | −4.595771 | 0.563395 |
| 28 | 944 | 9.531569 | 1933.930702 | −1942.128414 | −8.197712 | 1.333857 |
| 36 | 9408 | 12.200259 | 24933.976791 | −24945.463142 | −11.486351 | 0.713908 |
| 44 | 98742 | 14.891139 | 318862.363722 | −318876.908203 | −14.544481 | 0.346658 |

The negative sign across cells 7–44 is a finite floating-point observation. The positive value in cell 6 already rules out a nonpositive sign law for every cell starting at zero.

## Does successive refinement force dominance?

For each ordered pair $p\ne q$ split $v_pv_q$ into its positive part and its negative part in magnitude, then average their sums over the cell. Call the results $L_n$ and $O_n$, respectively. Both are nonnegative. Lean's **sector_split** gives $C_n=L_n-O_n$. The split is made before integration because individual pairs can change sign within a cell.

For the full prime sequence set

$$
R_d(t)=P_d(t+d)+P_d(t-d)-(4c_d-2)P_d(t).
$$

The $m=2$ refinement weights give $R_d=4D_d$ exactly (**fine_identity**). Thus **dominance_iff_fine** proves for every cell

$$
L_n\le O_n\quad\Longleftrightarrow\quad
\frac1h\int_{nh}^{(n+1)h}|R_d(t)|^2\,dt\le16 A_n.
$$

Here $A_n$ is the diagonal of the original signed contributions. The factor 16 comes from squaring 4. **dominance_suffices** proves that eventual dominance implies subexponential energy. The displayed bound is a reformulation and still requires an arithmetic estimate.

### A Lean obstruction for the averaging laws

Take two channels with constant densities 1 and 2. The triangular kernels have integral one, so these densities remain unchanged at every width. **flat_average** verifies invariance under each averaging operator. **flat_obstruction** checks the composition for every pair of positive integer refinements and strict reverse dominance on every cell. Indeed the signed values are $1-c_d$ and $2(1-c_d)$, giving $L_n=4(c_d-1)^2>0$ and $O_n=0$ for $d>0$. This rules out an implication from the averaging identities and calibration alone.

### A discrete obstruction using a subset of primes (paper argument)

Fix $h,d>0$. Even requiring distinct prime locations and the original weights allows a counterexample if primes may be omitted. Put $H=K_{2d}-c_dK_d$. Its autocorrelation

$$
B(y)=\int_{\mathbb R}H(u)H(u-y)\,du
$$

is continuous by compact support and continuity of $H$. Since $H(0)\ne0$, $B(0)>0$. Choose $\delta>0$ such that $B(y)>0$ for $|y|<\delta$.

There are arbitrarily large consecutive primes $p<q$ with $\log(q/p)<\delta$. Otherwise the primes would eventually grow at least geometrically and $\sum_p1/p$ would converge. For completeness, convergence would bound $\prod_{p\le X}(1-1/p)^{-1}$ by $\exp(2\sum_p1/p)$, whereas expanding the finite product of geometric series gives at least $\sum_{k\le X}1/k$ by unique factorization.

Select infinitely many such pairs, starting above log height $2d+h$, with each next pair starting more than $4d+h$ beyond the previous pair's last log height. Keep just these primes, using the **same** subset at every scale. Local finiteness and the termwise triangular identity preserve all successive refinements. At the chosen $d$, no cell meets the supports of two different pairs. For one pair the integral of its ordered cross term over all its cells is

$$
2\frac{\log p\log q}{\sqrt{pq}}B(\log(q/p))>0.
$$

At least one such cell therefore has $L_n>O_n$. This happens arbitrarily far out. The thinning changes prime density, so the example says nothing against eventual dominance for the complete sequence. It shows why an argument must use information about the distribution of the other primes in those cells. One concrete target is to estimate the three translated prime sums in $R_d$ jointly with error measured against $16A_n$.

### Numerical comparison

The script checks the fine residual energy against $16E_n$ for cells 0 through 44. Using all primes, $C_n$ was negative on cells 7 through 44. Keeping only the pairs $(101,103)$, $(10007,10009)$ and $(1000003,1000033)$ gave positive values on cells 13–15, 27–29 and 42–44. The script checks membership against the sieve and verifies the subset by direct pair integration. These are floating-point checks of finite examples.
