# Growth of the normalized prime-power error

The [Lean growth proof](ArithmeticGrowth.lean) uses the [normalized cell development](NormalizedEnergy.lean). The fixed-contour calculation in Section 1 below is on paper. It supplies a hypothesis of the formal result. The uniform and subexponential bounds themselves remain open.

## Scope of the formal proof

* **primeSum_finite** and **continuous_discrepancy** verify that the sum using the actual prime-power coefficients reduces locally to a finite sum and gives a continuous error. **vm** uses the same prime-power and least-prime-factor definition as Mathlib. Lean indexes from zero, with zero contributions at 0 and 1.
* **zeta_log_residue** and **weighted_pole_cancels** use Mathlib's residue of the actual zeta function at 1. They prove cancellation of the principal coefficient independently of RH. They do not identify the Laplace integral with the zeta expression.
* **ContourData** requires positive width, the open strip, positive integer weights, the inverse-square mass estimate and bounded cell energy of the difference between the arithmetic discrepancy and the smoothed zero sum. This last input is much weaker than assuming bounded energy of the discrepancy itself. **contour_of_left** obtains it from continuity of the signal and the fixed-contour decomposition and tail bound in Section 1. The contour shift, strip theorem and zero count remain outside Lean.
* **arithmetic_rate_iff** proves that for each nonnegative $b$, the estimate $E_n=O(e^{2bhn})$ holds exactly when every centered zero has real part at most $b$. The proof dampens by $e^{-bt}$ and translates each exponent by $-b$ while keeping its original coefficient. In particular, shifting the exponent never recalculates the normalization.
* **arithmetic_growth** and **arithmetic_subexp_iff_rh** prove the limsup identity and the equivalence of the requested estimate with Mathlib's Riemann hypothesis under these inputs. To avoid a separate existence assumption, Lean includes 0 in the supremum. This leaves the value unchanged for the actual nonempty reflected spectrum.

## Statement

Fix any $a>0$, put $h=1/(2a)$, and let $\Lambda$ denote the von Mangoldt function. Write

$$
K_h(u)=\frac{(h-|u|)_+}{h^2},\quad
W_h(z)=\int_{\mathbb R}K_h(u)e^{-zu}\,du
=\left(\frac{\sinh(hz/2)}{hz/2}\right)^2,\quad W_h(0)=1.
$$

Define the arithmetic error and normalized cell energy by

$$
F_h(t)=W_h(1/2)e^{t/2}
-\sum_{k\ge2}\frac{\Lambda(k)}{\sqrt{k}}K_h(t-\log k),\qquad
E_n=\int_0^1 |F_h(h(n+r))|^2\,dr .
$$

The sum is locally finite. Let $\theta=\sup_\rho(\Re\rho-1/2)$ over nontrivial zeros. Then

$$
\boxed{\limsup_{n\to\infty}\frac{\log(1+E_n)}{2nh}=\theta.}
$$

Moreover $\sup_{n\ge0}E_n<\infty$ if and only if RH holds. The zero growth exponent implies boundedness here through the zero expansion below. Zero exponential growth alone would not imply boundedness for an arbitrary sequence.

## 1. The unconditional contour calculation

Use the [Dirichlet series for the logarithmic derivative](https://people.math.harvard.edu/~elkies/M229.09/psi.pdf) and the [contour estimates of Elkies, pp. 1–2](https://people.math.harvard.edu/~elkies/M229.09/pnt.pdf). The estimates used are $O(\log(2+|v|))$ for $\zeta'/\zeta$ on $\Re s=-1$, $O(\log^2 T)$ on $-1\le\Re s\le2$ along suitable heights $\pm T\to\infty$, and $O(\log T)$ zeros per unit height at large $T$, counting multiplicity.

Let $I_c(t)$ be the integral on $\Re s=c$, oriented upward, of

$$\frac{\zeta'}{\zeta}(s)\,W_h(s-1/2)e^{(s-1/2)t}\,\frac{ds}{2\pi i}.$$

Throughout the closed strip $-1\le\Re s\le2$, $|W_h(s-1/2)|\le C_h/(1+|\Im s|^2)$ by the displayed hyperbolic sine formula and continuity at zero. At $c=2$ the Dirichlet series is absolutely summable, so exchange it with the integral. Fourier inversion of $e^{-3u/2}K_h(u)$ is valid everywhere by continuity and integrability of its transform. The result is $I_2=-Q_h$, where $Q_h$ is the prime-power sum in $F_h$.

Shift to $c=-1$. For fixed $t\ge0$ the two horizontal integrals are $O_h(e^{3t/2}\log^2(T)/T^2)$ along the chosen heights. They vanish as $T\to\infty$. The only poles crossed are the nontrivial zeros with multiplicities $m_\rho$ and the pole at 1 with logarithmic residue $-1$. No trivial zero is crossed. The zero sum converges absolutely by the unit-height count. Thus for all $t\ge0$,

$$
F_h(t)=S_h(t)+I_{-1}(t),\qquad
S_h(t)=\sum_\rho m_\rho W_h(z_\rho)e^{z_\rho t},\quad z_\rho=\rho-1/2 .
$$

The line integral satisfies

$$
|I_{-1}(t)|\le C'_h e^{-3t/2},\qquad
C'_h=\frac1{2\pi}\int_\mathbb R
\left|\frac{\zeta'}{\zeta}(-1+iv)W_h(-3/2+iv)\right|dv<\infty .
$$

This closes the tail estimate for the centered triangular smoothing. It bypasses the further shift to minus infinity in the earlier note.

## 2. Upper bound and the exact obstruction

By reflection $\theta\ge0$. Put $B_h=\sum_\rho m_\rho |W_h(z_\rho)|<\infty$. Then

$$E_n\le (B_h+C'_h)^2 e^{2\theta h(n+1)}.$$

This proves the upper estimate for the growth exponent and gives a uniform bound under RH.

For the reverse estimate let $b$ be the displayed limsup. Cauchy–Schwarz on each cell gives, for $\sigma=\Re w>b$,

$$
\int_{nh}^{(n+1)h}|F_h(t)e^{-wt}|dt
\le h e^{-\sigma nh}\sqrt{E_n}.
$$

For any $b<d<\sigma$, eventually $\sqrt{E_n}\le e^{dnh}$. The resulting geometric majorant works locally uniformly in $w$. Thus $G(w)=\int_0^\infty F_h(t)e^{-wt}dt$ is holomorphic for $\Re w>b$.

There is a direct arithmetic evaluation, independent of the contour shift. For $\Re w>1/2$, integrate each translated kernel over the full real line and correct for the omitted negative half-line. Then

$$
G(w)=\frac{W_h(1/2)}{w-1/2}
+W_h(w)\frac{\zeta'}{\zeta}(1/2+w)
+\int_{-h}^0 Q_h(t)e^{-wt}dt.
$$

The correction is entire because it has compact integration range and finitely many contributing prime powers. The pole at $w=1/2$ cancels exactly. At $w=z_\rho$ with positive real part the residue is $m_\rho W_h(z_\rho)\ne0$, since the only zeros of $W_h$ are nonzero imaginary multiples of $2\pi/h$. Uniqueness of meromorphic continuation therefore forces $\Re z_\rho\le b$. This proves the lower estimate, including the case of a supremum that is never attained.

In particular if the energies were uniformly bounded then $b=0$, so reflection forces RH. Even the weaker estimate $E_n=O_\epsilon(e^{\epsilon nh})$ for every $\epsilon>0$ would suffice.

## 3. Which part is forced by normalization?

The coefficient of the pole at $w=1/2$ cancels unconditionally. This is exactly the part determined by $W_h(1/2)$. The smoothed measure retains all right-half-plane zero residues. No fixed positive width can erase one.

For a check on the geometry alone, replace counting prime powers by the positive comparison measure $(1+x^{-1/4})\,dx$ on $x\ge1$. Its cumulative mass is $X+O(X^{3/4})$, with the same leading density. For $t>h$ substitute $x=e^{t-u}$ in the smoothed integral. Its error against the same main term is exactly $-W_h(1/4)e^{t/4}$. Its cell energy grows like $e^{nh/2}$ for every fixed width, despite exact leading-term cancellation. This example only tests normalization. It makes no assertion about the actual primes.

Finally, any interval of length $h$ starting at $t\ge0$ is covered by two consecutive grid cells, so a grid bound $B$ gives a bound $2B$ for **every** translated cell of that width. All constants above may depend on $h$.

## 4. Removing the higher prime powers unconditionally

For $t\ge0$ put $X=e^{t+h}$, $Y=e^{t-h}$. Let $H_h(t)$ be the part of $Q_h(t)$ from $p^j$ with $j\ge2$. Since the triangular kernel is nonnegative and bounded by $1/h$, only $Y<p^j<X$ can contribute, and

$$
0\le H_h(t)\le\frac{1}{h\sqrt Y}
\sum_{j=2}^{\lfloor\log X/\log 2\rfloor}\vartheta(X^{1/j}),
\qquad \vartheta(x)=\sum_{p\le x}\log p.
$$

For every integer $k\ge1$ the product of primes in $(k,2k]$ divides $\binom{2k}{k}\le4^k$. Hence $\vartheta(2k)-\vartheta(k)\le k\log4$. Summing over powers of two and rounding up to the next power gives $\vartheta(x)\le2x\log4$ for $x\ge1$.

The squares therefore contribute at most $2e^h\log4/h$. All the remaining powers together contribute at most

$$
\frac{2e^h\log4}{h\log 2}\,(\log X)X^{-1/6}.
$$

Since $u e^{-u/6}\le6/e$ for $u\ge0$, this gives a uniform pointwise bound for fixed $h$. No prime number theorem, RH, or information about zero heights is used. The bound holds on all cells, including the first. Local finiteness gives continuity.

**What remains.** Define $P_h(t)=\sum_p(\log p)/\sqrt p\,K_h(t-\log p)$. The discrepancy $M_h-P_h$ equals $F_h+H_h$. Adding or subtracting a uniformly bounded function preserves subexponential cell energy by $|u+v|^2\le2|u|^2+2|v|^2$. Thus only the estimate for the sum over primes remains. An upper bound on the size of $P_h$ alone does not estimate its difference from $M_h$ to the required accuracy.

Lean verifies **primeOnly_finite** and the reduction **primeOnly_subexp_iff_rh** given controlled higher powers and the contour inputs. The elementary uniform bound just proved is on paper.
