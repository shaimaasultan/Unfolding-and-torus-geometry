# Does spatial compatibility pass to the zero sum?

**Result.** For the signed cell construction, the spatial determinant alone cannot imply the spectral determinant. For the unmodulated whole-line Gaussian at $a=1$ and levels 4 and 5, the spatial determinant is exactly zero while the spectral determinant is strictly negative. The algebraic transfer conditions and finite determinant identity are formalized in [Lean](ZetaLean.lean). The analytic inequalities and infinite tail estimate below are written proofs.

## 1. The precise transfer condition

Use the two spatial components from [SignedCells](SignedCells.md), with coefficients $(1,b)$. Stack their two spatial cell integrals in X, and their two real spectral odd projections in Y.
$$
X=\begin{pmatrix}p&q\\r&s\end{pmatrix},
\qquad
Y=\begin{pmatrix}P&Q\\R&S\end{pmatrix}.
$$
Spatial endpoint cancellation gives $q=-p$, $s=-r$. The common coefficient is $b=1$. If a single two-by-two matrix T carries the two spatial rows to the two spectral rows, $Y=TX$, then
$$
\det Y=(\det T)\det X=0.
$$
In fact, if $p\ne0$, such a T exists exactly when $P+Q=R+S=0$. Necessity follows from the two column sums. For sufficiency take T with first column $(P/p,R/p)$ and second column zero. This is a statement about the two measured components. The linearity of the transform on functions does not imply that its output depends only on two spatial integrals.

Let $e=P+Q$ and $f=R+S$. If $p\ne0$, use the same T to write
$$
Y=TX+\begin{pmatrix}0&e\\0&f\end{pmatrix},
\qquad
\boxed{\det Y=(\det T)\det X+Pf-Re=Pf-Re.}
$$
The last equality $\det Y=Pf-Re$ holds regardless of p. This is the exact missing term. A zero determinant requires $Pf=Re$. Retaining the **same** geometric coefficient requires both residuals to vanish. For $Q\ne0$, a zero spectral determinant is equivalent to existence of some common coefficient $b=-P/Q$. Even two identical rows $(1,1)$ have zero determinant but require $b=-1$.

Lean results include **exact_row_transfer**, **cell_transfer_defect**, **spatial_kernel_transfer_iff**, **spectral_defect_iff** and **spectral_mix_iff**.

### Where the extra terms come from

Let $J=W\sin(Lu)/L$ and $k=\rho-1/2$. In spatial coordinates the sum of the two **unscaled** profiles is $J'$. The two spatial observations are just endpoint differences of J. In the whole-line derivative model the normalized sum is $-J'/2$. Thus its spectral weight is
$$
H_{P+Q}(\rho)=-\tfrac12\int_{\mathbb R}J''(u)e^{-ku}\,du
=-\tfrac{k^2}{2}\int_{\mathbb R}J(u)e^{-ku}\,du.
$$
Gaussian decay justifies both integrations by parts. Even on a single cell $[b,d]$ the weighted integral satisfies
$$
\int_b^d J'(u)e^{-ku}\,du=k\int_b^d J(u)e^{-ku}\,du
$$
when $J(b)=J(d)=0$. The ordinary cell integral corresponds to $k=0$. This calculation isolates the interior term that endpoints do not measure. For the signed Gaussian, the two entries $(e,f)$ in the transfer formula are exactly the real odd projections at levels 4 and 5 of the sum formed using $H_{P+Q}$. Vanishing at grid endpoints does not annul these weighted moments.

## 2. Expanding the determinant over pairs of heights

Keep the paper's synthesis factor $e^{i\rho x}$ and the proposed whole-line derivative weight. For a finite list of critical-line pairs with positive heights $t_i$, define
$$
A(t)=d_t(x_4)-d_t(y_4),\quad B(t)=d_t(x_5)-d_t(y_5),\qquad
d_t(x)=\sin(x/2)\sinh(tx),
$$
where $x_m=1/2+\pi/(2m)$ and $y_m=1/2-\pi/(2m)$. Both pairs are strictly inside $(0,1)$. Write $-iU(t),-iV(t)$ for the two derivative weights on the positive heights. The real odd projections contribute an overall minus sign to both rows. Removing that common sign preserves the determinant and the fitted coefficient. Thus
$$
-Y=\sum_i \begin{pmatrix}A_i\\B_i\end{pmatrix}
  \begin{pmatrix}U_i&V_i\end{pmatrix}.
$$
Expanding the products and pairing the two orders of each pair gives
$$
\boxed{\det Y=\sum_{i<j}(A_iB_j-A_jB_i)(U_iV_j-U_jV_i).}
$$
One height alone always gives zero determinant. Distinct heights can break it. If $B_i,U_i>0$ and both ratios $A/B$ and $V/U$ are strictly increasing in height, each distinct-height term is negative. Repeated heights contribute zero. Lean verifies **spectral_minor_sum** in the equivalent doubled-sum form, **crossMode_negative** and **spectral_det_negative**.

## 3. The two ratios for the Gaussian example

Fix $a=1$, $L=20$, $\sigma=1/3$, $c=\cos 1$, $G(u)=e^{-u^2/(2\sigma^2)}$, $W(u)=G(u)(\cos u+c)^2/(1+c)^2$. Take the spatial profiles $W(u)\cos(Lu)$ and $W'(u)\sin(Lu)/L$, with the common factor $-1/2$ used in the normalized kernel. The sum is the derivative of $W(u)\sin(Lu)/L$ before scaling. Its primitive is zero at every endpoint of both grids. In particular $\det X=0$.

**Spatial sampling ratio.** For $x=x_m$, $y=y_m$ and odd positive integer j put $C_j(m)=\sin(x/2)x^j-\sin(y/2)y^j>0$. These are the coefficients of $t^j/j!$ in the corresponding gap. We have
$$
\frac{C_{j+2}(4)}{C_j(4)}>x_4^2>0.89^2.
$$
For level 5, $0.81<x_5<0.82$, $0<y_5<0.19$. Since $\sin(x_5/2)>0.9x_5/2$ and $\sin(y_5/2)\le y_5/2$, the ratio of the subtracted term to the positive term is below $0.19^2/(0.9\cdot0.81^2)<0.062$. Therefore
$$
\frac{C_{j+2}(5)}{C_j(5)}<\frac{0.82^2}{1-0.062}<0.72.
$$
So $C_j(4)/C_j(5)$ increases strictly with odd j. For $0<t<T$, expand $A(T)B(t)-A(t)B(T)$. Pairing powers $j>k$ yields positive factors $C_j(4)C_k(5)-C_k(4)C_j(5)$ and $T^jt^k-t^jT^k$, divided by $j!k!$. Absolute convergence permits pairing. This proves strict increase of $A/B$.

**Weight ratio.** Set $l(t)=\widehat W(t-L)$ and $r(t)=\widehat W(t+L)$. By integration by parts as in [SignedCells](SignedCells.md),
$$
U(t)=t(l+r)/4,\qquad V(t)=t^2(l-r)/(4L)-U(t).
$$
The function l is a positive mixture of Gaussians $e^{-(t-d)^2/18}$ with $18\le d\le22$. By evenness $r(t)=l(-t)$. The logarithmic derivative of l is a weighted mean of $(d-t)/9$, and that of r a weighted mean of $(-d-t)/9$. Hence $(\log(l/r))'\ge4$. Since $l(0)=r(0)$, $l/r\ge e^{4t}$ at positive t. It follows that
$$
V/U=\frac{t}{20}\frac{l/r-1}{l/r+1}-1
$$
is strictly increasing. This establishes the negative sign of every distinct-height minor in a critical-line cutoff.

## 4. From the cutoff to the actual nontrivial zeros

This step avoids assuming RH. By [Platt and Trudgian](https://arxiv.org/abs/2004.09765), all nontrivial zeros through height 1000 lie on the critical line. By [Hasanalizade, Shen and Wong, Corollary 1.2](https://arxiv.org/pdf/2107.06506#page=2), $N(100)<39$, $N(200)>67$, $N(300)<148$, and $N(400)>190$. There are heights $100<t\le200$ and $300<T\le400$. All terms in the cutoff determinant have the same weak sign. It suffices to bound the magnitude of the one minor for this pair.

* For $100\le z\le400$ and $m=4,5$, the gap $d_z(x_m)-d_z(y_m)$ lies between $0.1 e^{zx_m}$ and $e^{zx_m}$. This follows from $x_m>0.81$, $0<y_m<0.19$ and the exponential formula for sinh. Hence
  $$
  A(T)B(t)-A(t)B(T)>
  e^{Tx_4+tx_5}(0.01-e^{-(T-t)(x_4-x_5)})>1,
  $$
  since $x_4-x_5=\pi/40$.
* For those heights $U(z)>e^{-9000}$ by the central term of l alone. Its Gaussian coefficient is $\sqrt{2\pi}(c^2+1/2)/(3(1+c)^2)>0.1$ and $(z-20)^2/18<9000$. The bound $l/r\ge e^{4z}$ gives $(V/U)(T)-(V/U)(t)>1$. Consequently $U(t)V(T)-U(T)V(t)>e^{-18000}$.

The determinant of the cutoff matrix is therefore below $-e^{-18000}$.

For the rest of the spectrum take $z=-i(\rho-1/2)$, so $|\Im z|\le1/2$. The expressions for $-iU(z)$ and $-iV(z)$ extend to complex z by the same Gaussian integration. In a shell $n<|\Im\rho|\le n+1$, $n\ge1000$, each shifted Gaussian has modulus at most $\exp(1/72-(n-22)^2/18)$. Its mixture coefficients sum to $\sqrt{2\pi}/3<1$ in each of l and r. Thus both weight magnitudes are at most $(n+2)^2$ times this bound. The real odd projection costs at most $e^{n+1}$ since both samples lie in $(0,1)$. Using $2(n+1)^2$ as an upper bound on the shell count from the same zero-count estimate gives an entrywise shell bound
$$
2(n+1)^2(n+2)^2\exp(1/72-(n-22)^2/18+n+1)<e^{-n^2/20}.
$$
Taking logarithms verifies the inequality at 1000 and its margin increases thereafter. The sum is below $\epsilon=2e^{-50000}$. This proves absolute convergence even if higher zeros occur off the line.

Each cutoff entry has magnitude less than $M=e^{1100}$, since there are at most $2\cdot1000^2$ zeros and each term is bounded by $1002^2 e^{1000}$. The Lean lemma **determinant_tail_bound** shows that perturbing each entry by at most $\epsilon$ changes the determinant by at most $4M\epsilon+2\epsilon^2<e^{-18000}$. Therefore
$$
\boxed{\det X=0,\qquad \det Y_{\rm all\ zeros}<0.}
$$

This counterexample uses the specified whole-line extension and the zero-sum synthesis factor $e^{i\rho x}$. It does not identify this extension with the paper's finite-window transform, disprove other normalizations, or decide RH. It rules out a universal implication based on the spatial determinant and linearity alone.

## 5. Numerical cross-check

Run [check_transfer.py](check_transfer.py) with Python and mpmath. It computes the determinant directly, via the two residuals and via the unordered minors, independently of the sign estimates.

| Positive heights | Distinct pairs | Determinant | Relative determinant |
|---:|---:|---:|---:|
| 1 | 0 | 0 exactly | 0 |
| 2 | 1 | −1.75463 × 10¹¹ | −0.000692 |
| 5 | 10 | −2.12804 × 10¹⁷ | −0.039704 |
| 10 | 45 | −2.34437 × 10¹⁷ | −0.042138 |
| 40 | 780 | −2.34437 × 10¹⁷ | −0.042138 |

The relative determinant is $\det Y/(|PS|+|QR|)$. The 40-height estimates of $-P/Q$ and $-R/S$ are −1.98775447 and −2.16264416. The printed one-height roundoff in the direct calculation has relative size below $10^{-75}$. These are cutoff calculations. The written bound above proves the infinite determinant's sign, not its displayed decimal value.
