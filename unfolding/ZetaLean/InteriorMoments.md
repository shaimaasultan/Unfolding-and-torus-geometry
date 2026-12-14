# What the interior weighted integral can enforce

**Two distinct questions.** There is a finite-window normalization giving $Pf=Re$ identically for every height list, including lists with unknown heights. But the coefficient that cancels its spectral response makes the kernel constant. Midpoint calibration and zero spatial cell integrals by themselves do not imply the determinant equality. A second exact example below shows why.

## 1. Keep both boundary terms

Use the [signed cell construction](SignedCells.md) on $-a\le u\le a$ with $u=2ax-a$. For a real even profile W with $W(0)=1$, write
$$
J(u)=W(u)\frac{\sin Lu}{L},\qquad
C(u)=-\frac12 W(u)\cos Lu,\qquad
D(u)=-\frac{W'(u)}{2L}\sin Lu.
$$
Then $C+D=-J'/2$. When m divides the integer L, the primitive J vanishes at $u=n\pi/m$. Thus $C+D$ has zero unweighted integral on every corresponding cell. Both examples use $a=\pi/3$, $L=30$ and refinements 5 and 6, with both reflected samples strictly inside the spatial window.

Put $k=s-1/2$ and $I_J(s)=\int_{-a}^a J(u)e^{-ku}\,du$. The proposed spectral weight differentiates the profile within the finite window. Twice integrating by parts gives
$$
H_{C+D}(s)=-\frac12\left(
[J'e^{-ku}]_{-a}^{a}+k[Je^{-ku}]_{-a}^{a}+k^2 I_J(s)\right).
$$
With J and its derivative zero at both endpoints, vanishing of the weight is equivalent to $I_J(s)=0$ away from $s=1/2$. At $s=1/2+iL$,
$$
\boxed{\Im I_J(1/2+iL)=-\frac1L\int_{-a}^a W(u)\sin^2(Lu)\,du.}
$$
For $L>0$ and continuous nonnegative W positive at $\pi/(2L)$ inside the window, this is strictly negative. Thus even perfectly matched endpoints can leave an interior contribution. The probe L is a lattice frequency and need not be a zeta height.

Lean verifies **finite_interior_parts**, **finite_interior_zero_iff**, **interior_line_im** and **interior_resonance**. The first two theorems are stated for $J''$ before multiplication by $-1/2$.

## 2. A height-independent determinant solution

Choose $W(u)=\cos(Lu)$. For the earlier notation $W=G B^2$, take $G=\cos(Lu)/B(u)^2$ on this window. Here $B(u)=(\cos u+\cos a)/(1+\cos a)>0$ for $0<a<\pi/2$ and $|u|\le a$. Then
$$
C=-\tfrac12\cos^2(Lu),\quad D=\tfrac12\sin^2(Lu),\quad
C+D=-\tfrac12\cos(2Lu),\quad C-D=-\tfrac12.
$$
In spatial coordinates a corresponding signed multiplier is
$$
\boxed{N_a(x)=-\tfrac12\cos\!\left(2L(2ax-a)\right)\tan(ax)\tan(a(1-x)).}
$$
For $0<x<1$ the two tangents cancel the cotangents. The product extends to the endpoints by continuity. Reflection preserves the product and $K_a(1/2)=-1/2$. The cell integral of the sum is zero at both refinements.

Since $C'=D'$, the derivative weights agree identically **before** any spectral evaluation. Let P and Q denote the real spectral responses of C and D at one offset, R and S those at a second offset. Applying the same response rule within each row gives $P=Q$ and $R=S$. With $e=P+Q$, $f=R+S$, one obtains
$$
\boxed{Pf=2PR=Re.}
$$
This includes any finite cutoff and any common well-defined limit. It assumes no locations of zeros. In particular, the individual weights can be nonzero. At $a=\pi/3,L=30$ the common weight at $s=1/2+2Li$ is $-iLa/2$.

The distinction is decisive. For $C+bD$ spatial cell cancellation requires $b=+1$ since the cell integral of C is strictly negative. For any nonzero response, spectral cancellation requires $b=-1$. Then $C-D=-1/2$ and its derivative is zero. With $b=+1$, the two spectral columns add, giving $2P,2R$. This determinant solution therefore does not prove cancellation with the original geometric coefficient. It is a finite-window construction. It neither asserts convergence of the infinite zero sum nor supplies a globally decaying analytic continuation. Tapering both columns by a nonconstant function generally breaks equality of the derivatives.

See **lock_product**, **lock_components**, **lock_cell_integral**, **lock_derivative**, **lock_spectral_weight**, **lock_Pf_Re**, **lock_mix_value** and **lock_mix_silent** in [Lean](ZetaLean.lean).

## 3. Why a rule valid for arbitrary probe heights is restrictive

Use the [two-height expansion](DeterminantTransfer.md). For positive t let $A(t),B_*(t)$ be the two sampling gaps at levels 5 and 6. Let U be the real amplitude of the derivative weight of C and V the amplitude of the total $C+D$, after factoring out $-i$. For two arbitrary heights t and z, the difference $Pf-Re$ is
$$
[A(t)B_*(z)-A(z)B_*(t)]\,[U(t)V(z)-U(z)V(t)].
$$
If the first factor is nonzero whenever $z\ne t$ and $U(t)\ne0$, the equality for every z is equivalent to $V(z)=(V(t)/U(t))U(z)$ for all z. This is **interior_two_modes** and **universal_transfer_iff** in Lean. The amplitudes can belong to any index set, including positive real frequencies.

For the chosen offsets $v_5=0.3,v_6=0.25$ the two gaps use $(x,y)=(0.8,0.2)$ and $(0.75,0.25)$. To see that their ratio is strictly increasing, expand $\sin(x/2)\sinh(tx)-\sin(y/2)\sinh(ty)$ in odd powers of t. The coefficients before division by $j!$ are $c_j=\sin(x/2)x^j-\sin(y/2)y^j$. For the first pair $c_{j+2}/c_j>0.64$. For the second, the subtracted term relative to the positive term is at most $\sin(1/8)/(3\sin(3/8))<0.115$, using $\sin z\ge z-z^3/6$ at $z=3/8$. Hence $c_{j+2}/c_j<0.75^2/(1-0.115)<0.64$. Pairing unequal powers in the cross-product of the two series proves strict increase.

There is a stronger implication for even, continuously differentiable finite-window profiles. If the weight of D equals a real constant times that of C at all positive frequencies, oddness extends that identity to all real frequencies. The difference of the derivatives then has zero Fourier transform on the window. Indeed, differentiating the transform at zero gives zero integral against every monomial. Polynomial approximation of the continuous difference itself shows that its square has integral zero. So D differs from a multiple of C only by a constant. A common coefficient annihilating that proportional pair makes the combined profile constant. With midpoint value $-1/2$, this contradicts zero integral over a nonempty spatial cell.

This last uniqueness argument is a written proof. Its hypothesis is deliberately strong. Independence of the chosen normalization from zero heights does **not** logically require an identity for every possible list of heights. A theorem using special aggregate properties of the actual zeta spectrum could avoid this obstruction.

## 4. An exact finite-window counterexample to automatic transfer

Keep $a=\pi/3,L=30$ but use $W=(1+\cos(3u))/2$. Both W and its first derivative vanish at the window edges. The midpoint and all grid endpoint identities remain true. The unscaled profiles are
$$
-2C=\tfrac12\cos(30u)+\tfrac14\cos(33u)+\tfrac14\cos(27u),\qquad
-2D=\tfrac1{40}[\cos(33u)-\cos(27u)].
$$
Cosine orthogonality on $[-\pi/3,\pi/3]$ gives the following derivative amplitudes, with the common factor $-i$ removed.

| Probe t | C | D |
|---:|---:|---:|
| 30 | $30a/4$ | 0 |
| 33 | $33a/8$ | $33a/80$ |

Their determinant is strictly positive. The sampling determinant is strictly negative by the gap ratio above. Consequently $Pf-Re<0$ for these two probes despite spatial cancellation. The probes are not asserted to be zeta zeros. This disproves an implication from spatial assumptions alone that would work for arbitrary probe lists.

The [quadrature check](check_interior.py) checks both profiles on the two cell grids, the two integration-by-parts boundary terms and the exact probe amplitudes. It finds a two-probe determinant of about $-2.90823\times10^{19}$ for the tapered example, while the matched example gives identical derivative weights. The exact finite-window computation complements the earlier [whole-line Gaussian counterexample with actual zeta zeros](DeterminantTransfer.md).

## 5. What happens at the actual zeta heights?

For the matched example, the common derivative is $(L/2)\sin(2Lu)$. With $a=\pi/3$, $L=30$ and $s=1/2+iz$ the common weight is
$$
H(s)=-i\,w(z),\qquad w(z)=\frac{2L^2\sin(az)}{z^2-4L^2}
$$
with removable singularities at $z=\pm2L$. This follows by integrating the two sines and using $2La=20\pi$. The first three positive numerical ordinates give $w(t)$ about $-0.416681$, $0.013154$ and $-0.527484$. The [script](check_interior.py) checks those values by direct integration. For the original geometric sum $C+D$, both columns contribute with the same sign.

| Positive heights paired | e at level 5 | f at level 6 |
|---:|---:|---:|
| 1 | 13,216.1 | 6,129.95 |
| 5 | $9.55\times10^9$ | $1.84\times10^9$ |
| 10 | $1.18\times10^{17}$ | $9.24\times10^{15}$ |
| 20 | $1.92\times10^{26}$ | $3.89\times10^{24}$ |

**Ordinary height cutoffs cannot converge for this example.** This is a written argument about the candidate with the paper's $e^{i\rho x}$ synthesis, without RH. It does not apply to an alternative summation rule.

For large integers n, use the shells $T=3n+1/2<t\le T+2$. Throughout each shell $\sin(at)$ has one sign and magnitude at least $1/2$. By [Hasanalizade, Shen and Wong, Corollary 1.2](https://arxiv.org/pdf/2107.06506#page=2),
$$
N(T+2)-N(T)\ \ge\ (1/\pi-2\cdot0.1038)\log T-O(\log\log T).
$$
The coefficient is positive, so every sufficiently large such shell contains zeros. Conjugation gives the matching negative ordinates.

Fix $0<x<1$. At $\rho=1/2+\delta-it$ with $|\delta|\le1/2$, the negative-height contribution for one column, rotated by $-i e^{-ix/2}$, is
$$
2L^2 e^{tx}\frac{e^{i\delta x}\sin(a(t+i\delta))}{(t+i\delta)^2-4L^2}.
$$
The numerator after removing the positive scalar has real part with the sign of $\sin(at)$ and absolute value at least
$$
\tfrac12\cos(1/2)-\sinh(\pi/6)\sin(1/2)>0.17.
$$
Indeed its real part is $\cos(\delta x)\sin(at)\cosh(a\delta)-\sin(\delta x)\cos(at)\sinh(a\delta)$. The denominator divided by $t^2$ tends uniformly to one for these deltas. Thus the rotated real parts have a common sign and magnitude bounded below by a positive constant times $e^{tx}/t^2$. The positive-height partners are $O(e^{-tx}/t^2)$ each. The rotated sum is real because the list is closed under $\rho\mapsto1-\overline\rho$ and the weight has odd reflection and conjugate symmetry. Undoing the rotation multiplies its real component by $-\sin(x/2)\ne0$.

For either sample pair $0<y<x<1$ the contribution at y is exponentially smaller than at x, uniformly over each shell. Hence the real odd projection has nonvanishing, in fact unbounded, shell increments. The raw symmetric cutoffs fail the Cauchy criterion even though their determinants are identically zero. This argument involves no interchange of infinite sums. It establishes a limitation of this finite-window construction and leaves regularized transforms and other normalizations open.
