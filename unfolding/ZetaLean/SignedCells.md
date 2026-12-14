# A signed normalization from successive 2a-lattice refinements

We want a single multiplier fixed before any zero heights are read. The construction below solves a **spatial integral** compatibility problem exactly. It also gives an explicit test of whether that compatibility survives the spectral transform. The tests have different answers.

## Design choice and frequency

Let $0<a<\pi/2$, $u=2ax-a$ and $x=1/2+n\pi/(2am)$. Then $u=n\pi/m$. To align two successive levels $m,m+1$, take $L=\operatorname{lcm}(m,m+1)=m(m+1)$. This is the smallest positive integer frequency for which $\sin(Lu)$ vanishes on both grids. For any finite set of levels the same argument works with their least common multiple.

As a new design condition, require zero integral of the normalized spatial kernel on each cell between consecutive nodes of both grids. A derivative of an odd primitive vanishing at every endpoint has precisely that property. This condition does not follow from the paper's zero formula. It is a way to select a candidate by geometry.

## Derivation

Let G be real, even and continuously differentiable with $G(0)=1$. Define

$$
B(u)=\frac{\cos u+\cos a}{1+\cos a},\qquad
W(u)=G(u)B(u)^2,\qquad
J(u)=W(u)\frac{\sin(Lu)}{L}.
$$

One B comes from the cotangent product. Squaring it in W ensures that differentiating still leaves a factor B, avoiding division by its zeros. The resulting two terms are
$$
P(u)=W(u)\cos(Lu),\qquad Q(u)=W'(u)\frac{\sin(Lu)}{L},\qquad J'=P+Q.
$$

Use the following signed envelope and multiplier, with all functions on the right evaluated at $u=2ax-a$,
$$
E(u)=G B\cos(Lu)+(G'B+2GB')\frac{\sin(Lu)}{L},
\qquad B'=-\frac{\sin u}{1+\cos a},
$$
$$
\boxed{N_a(x)=-\frac{\sin(ax)\sin(a(1-x))}{1+\cos a}\,E(2ax-a).}
$$

The [smooth normalization identity](NormalizationDecay.md) gives
$$
K_a(x)=N_a(x)\cot(ax)\cot(a(1-x))=-\frac12 B(u)E(u)=-\frac12 J'(u).
$$
At poles take the continuous extension on the right. The envelope is even with $E(0)=1$, so $K_a(1/2)=-1/2$. At $u=\pi/L$ the correction term vanishes and $E=-GB$. For $G>0$ and $\pi/L<a$, the two sine factors are positive there and B is positive. Thus N itself changes sign inside the spatial window. The example $a=1,L=6$ satisfies this condition. The taper G remains free, so this is a family of solutions to the spatial design condition.

## Compatibility and its limit

For $m\mid L$, $J(n\pi/m)=0$. Thus on every cell, including on the continued lattice,
$$
\int_{x_n}^{x_{n+1}}K_a(x)\,dx=-\frac{J((n+1)\pi/m)-J(n\pi/m)}{4a}=0.
$$
For the first cells of two successive refinements let $(p,q)$ and $(r,s)$ be the integrals of $(P,Q)$ in phase coordinates. Then $p+q=r+s=0$, hence $ps-qr=0$. In the family $P+bQ$ the midpoint is fixed for all b. If $p\ne0$, the equation $p+bq=0$ uniquely sets $b=1$. This coefficient comes from the product rule. The same coefficient works for every cell at every divisor of L.

There is no single continuous primitive J with $J(0)=0$, $J'(0)=1$ and zero values on the grids of **all** positive integer refinements. Their union is dense, so J would be identically zero. This limitation concerns exact cell integrals only. Changing L changes the kernel.

In [Lean](ZetaLean.lean), see **cell_midpoint**, **cell_even**, **cell_sign**, **cell_derivative**, **cell_phase**, **cell_node**, **cell_integral**, **cell_two_three**, **cell_compatibility** and **all_cell_obstruction**. The integral theorem is stated in u for $BE$ and the spatial scaling above is a change of variable.

## What survives in the zero sum?

Use the whole-line extension from the [decay study](NormalizationDecay.md) for this separate test, with $G(u)=\exp(-u^2/(2\sigma^2))$. We do not identify this extension with the finite-window transform in the paper. Write $\widehat W(t)=\int_{\mathbb R}W(u)e^{-itu}\,du$. The spectral weight from the derivative of the spatial kernel is
$$
H(1/2+it)=-i\,\frac{t^2}{4L}\left[\widehat W(t-L)-\widehat W(t+L)\right].
$$
Indeed $F=-J'/2$ in phase coordinates, and two integrations by parts give the displayed result. With $c=\cos a$ and $f(t)=e^{-\sigma^2t^2/2}$,
$$
\widehat W(t)=\frac{\sqrt{2\pi}\sigma}{(1+c)^2}
\left[(c^2+1/2)f(t)+c(f(t-1)+f(t+1))+
\frac{f(t-2)+f(t+2)}4\right].
$$
For $L>2$, the difference of the two shifted transforms is a positive combination of $f(t-d)-f(t+d)$ with $d=L,L\pm1,L\pm2$. All d are positive. At every $t>0$ each difference is positive because $(t-d)^2<(t+d)^2$. **gaussShift_pos** and **signedMass_pos** verify this sign algebra. Thus the physical sign change has left all positive critical-line heights with the same imaginary sign. The earlier **imaginary_pair_real** and **calibrated_gap** show that they all push the real half-angle difference in the same direction when $0<v<\pi-1/2$.

### Checking the actual infinite tail in this example

Fix $a=1$, $\sigma=1/3$, $L=6,12,20$ and the associated first two sample offsets $v=\pi/(2m),\pi/(2(m+1))$ for $m=2,3,4$ respectively. For each tested offset, $\pi/10\le v\le\pi/4$. Set $x=1/2+v$ and $y=1/2-v$. The following is a written estimate, separate from the Lean results.

* The [zero count, Corollary 1.2](https://arxiv.org/pdf/2107.06506#page=2), gives at least one pair between 100 and 200, and the [Platt–Trudgian verification](https://doi.org/10.1112/blms.12460) places every zero through 1000 on the critical line. No claim about higher zeros is needed. For $100<t\le200$ even the central difference with $d=L$ exceeds $e^{-200^2/18}/2$, since the second exponential is smaller by the factor $e^{-2tL/9}$. Including the positive prefactors gives $|H|>e^{-2300}$. Also $x>0.8$, $|y|<0.3$, so $D_t(x)-D_t(y)>1$ with $D_t$ as in the decay study. The real subtotal $\Re Z(y)-\Re Z(x)$ through 1000 exceeds $e^{-2300}$.
* For a possibly off-line zero put $k=\rho-1/2$, $|\Re k|\le1/2$. In the Gaussian formula substitute $t=-ik$. All frequency shifts have magnitude at most 22. The normalized coefficients in the brackets for W sum to one after dividing by $(1+c)^2$. Thus in $n<|\Im\rho|\le n+1$ the modulus of H is at most $(n+2)^2\exp(1/72-(n-22)^2/18)$. Including both exponentials and at most $2(n+1)^2$ zeros, the shell error is at most
$$
4(n+1)^2(n+2)^2\exp(1/72-(n-22)^2/18+2(n+1))<e^{-n^2/20}
$$
for $n\ge1000$ (take logs and compare derivatives). These bounds sum to less than $2e^{-50000}$. They give absolute convergence and exclude a tail large enough to restore balance.

Consequently the unit correction chosen by the spatial compatibility condition fails the real spectral balance in these whole-line Gaussian examples. This is a statement about the specific family and synthesis factor, not a general impossibility result for signed normalizations.

### Reproduction and determinant test

Run [check_signed_cells.py](check_signed_cells.py) with Python and mpmath. It fixes a, the width and the frequencies before computing numerical zeta zeros. The first spatial cells at levels 2 and 3 have $(p,q)$ about $(0.06820447,-0.06820447)$ and $(r,s)$ about $(0.06797913,-0.06797913)$. Their determinant vanishes exactly by the cell integral theorem.

The spectral test uses the real odd projections of the two separate terms $-P/2$ and $-Q/2$ after the derivative transform, with the same positive and negative zero heights for both levels. The required coefficients for $P+bQ$ are $-p/q$ and $-r/s$, now using the **spectral** responses. The relative determinant is $(ps-qr)/(|ps|+|qr|)$. The 40-pair results are

| Levels | L | b for first level | b for second level | Relative determinant |
|---|---:|---:|---:|---:|
| 2, 3 | 6 | −0.416234 | −0.542534 | −0.131731 |
| 3, 4 | 12 | −1.084563 | −1.175118 | −0.040074 |
| 4, 5 | 20 | −1.987754 | −2.162644 | −0.042138 |

These fitted values are diagnostic only. The determinant table is numerical, while the tail argument above concerns the geometrically selected $b=1$. At $a=1$ the levels 2 and 3 use continued samples outside $(0,1)$. Both levels 4 and 5 lie inside it.

A useful next constraint on the taper is that $\widehat W(t-L)-\widehat W(t+L)$ should take both signs at positive heights if critical-line pairs are to compensate one another in this range. A spatial change of sign alone does not enforce that condition.

## A geometry-only variation with both spectral signs

Replace G by $G(u)\cos(2Lu)$ before differentiating, including the derivative of the cosine. This keeps the midpoint and every cell identity, and uses no zero heights to select the modulation. The primitive becomes
$$
J_{\rm mod}(u)=W(u)\frac{\sin(3Lu)-\sin(Lu)}{2L}.
$$
Accordingly the spectral difference above is replaced by $(\Delta_{3L}-\Delta_L)/2$, where $\Delta_d=\widehat W(t-d)-\widehat W(t+d)$. This is a difference of two positive quantities. The general Lean cell theorems apply because the new taper is even, smooth and takes value one at zero. The following spectral results are numerical.

| Levels | L | Negative / positive weights among 40 positive heights | Relative determinant |
|---|---:|---:|---:|
| 2, 3 | 6 | 0 / 40 | −0.0452132 |
| 3, 4 | 12 | 2 / 38 | −0.0227746 |
| 4, 5 | 20 | 6 / 34 | −0.0069283 |

Here the weight means the real w in $H(1/2+it)=-iw$. For levels 4 and 5, both inside the spatial window, the two spectral coefficients required were approximately −0.407444 and −0.413129. Neither is the geometric coefficient 1. A smaller relative determinant does not establish a smaller absolute residual. The signed modulation achieves both signs in two trials, while exact spectral compatibility remains unproved.
