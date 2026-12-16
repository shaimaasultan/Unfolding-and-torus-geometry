# What the reciprocal fold controls in the signed correlation

[Pair decomposition](PowerPairs.md) · [Composition](FullPowers.md) · [Reproduce the test](check_outer_fold.py)

**Written analysis.** The true prime-power vectors become opposite in relative terms without RH. This leaves an absolute error that can exceed the fine budget. A comparison distribution on exactly the same prime-power support shows why an argument using only the fold, calibration and the two previously estimated pair terms cannot settle P1-F.

## The part of the parent outside all four children

Fix $d>0$, $T=8dn$ and use the three modes of [PowerPairs](PowerPairs.md). The composed operator $L_{2d}L_dQ_d$ equals the parent residual $R_{4d}$ before Fourier projection. Splitting the input measure is therefore exact by linearity. The four fine cells together see only

$$
I=[T-2d,T+10d].
$$

The parent sees $H=[T-8d,T+16d]$. Let $A$ and $O$ be its projected vectors from log locations inside $I$ and in $H\setminus I$, respectively. These support pieces differ from the earlier endpoint and interior vectors $X,Y$. Write $P(v)=\|v\|^2$ with the real Hermitian inner product on modes $0,\pm1$. Then

$$
C_n+M_n=B_n-P(A+O)-(D_n-M_n)-S_n .
$$

This is the signed distinct-base sum with its linear term restored. To see its dependence on the omitted locations directly, let $O_p$ be the outer vector of all powers of base $p$ and similarly define $A_p$. The part of $C_n$ containing at least one outer entry is exactly

$$
-\sum_{p\ne q}\big(\langle O_p,O_q\rangle+2\langle A_p,O_q\rangle\big).
$$

The sum uses ordered bases. All corresponding child entries vanish. Reciprocal telescoping removes the internal translates in a weighted block, but it leaves these parent products in the original comparison.

## An unconditional form of alignment for actual prime powers

Replace $d\psi(x)$ by $dx$ in the two vectors, retaining the factor $x^{-1/2}$, where $\psi(x)=\sum_{m\le x}\Lambda(m)$. For sufficiently large $T$, the smooth vectors are $-e^{T/2}v_d$ and $e^{T/2}v_d$. Indeed translation by $T$ gives the common factor and the calibrated density cancels exactly at every point of the parent. The vector $v_d$ is independent of $n$.

We can verify nonvanishing of its zero mode over a range of widths. Set $s=4d$, $c=\cosh^2(s/4)$. At distance $z$ outside either end of the parent ($s/2\le z\le2s$), the mean coefficient per unit weighted atom is

$$
h(z)=\frac1s\left[(1-z/(2s))^2-c(1-z/s)_+^2\right].
$$

This follows by integrating the two triangles along the parent. For $c\le 9/4$ the mean is nonnegative throughout this range, since $(1-y/2)/(1-y)\ge3/2$ on $1/2\le y<1$. It is strictly positive for $s<z<2s$. Hence $v_d\ne0$ at the reference width $d=1/(2\pi)$ and throughout this calibration range. The estimates below that divide by $\|v_d\|$ assume this nonvanishing.

The [unconditional Chebyshev estimates of Broadbent et al.](https://arxiv.org/abs/2002.11068) give $\theta(x)-x=O(x/\log^5 x)$. Higher powers contribute $O(\sqrt x\log^2 x)$ by counting exponents, so the same logarithmic error holds for $\psi$. Each restricted mode kernel including $x^{-1/2}$ has supremum and total variation $O_d(e^{-T/2})$ on the original $x$ interval. This follows from the fixed Lipschitz profile in $\log x-T$ and finitely many boundary jumps. Partial summation, including the endpoints, gives

$$
A=-e^{T/2}v_d+O_d(e^{T/2}T^{-5}),\qquad
O=e^{T/2}v_d+O_d(e^{T/2}T^{-5}).
$$

Thus $\|A\|/\|O\|=1+O_d(T^{-5})$ and $1+\cos\angle(A,O)=O_d(T^{-10})$ by squaring the sum of the normalized unit vectors. The same density cancellation on each child gives $B_n=O_d(e^T T^{-10})$. Using the written diagonal and same-base estimates,

$$
\frac{|C_n+M_n|}{P(O)}=O_d(T^{-10}).
$$

This controls relative size without fixing the sign. For the exact margin, the necessary and sufficient comparison is

$$
(\|A\|-\|O\|)^2+2\|A\|\|O\|(1+\cos\angle(A,O))\le B_n .
$$

The vector expression $P(A+O)$ also covers vanishing vectors. A useful next estimate must compare both errors to the actual $B_n$, which has no lower bound from the preceding argument.

## Why the fold alone cannot give the sign

Here is a single comparison distribution for any fixed $d>0$. Select every fourth sufficiently large parent index, so their $H$ windows are disjoint. In each selected window multiply only the weights at primes with $\log p\in[T-7d,T-6d]$ by $1+T^{-3}$. Keep all higher powers unchanged. This preserves positive weights, exact prime-power support, the same calibration, reciprocal folding and both refinement identities. It changes the von Mangoldt weights and therefore cannot refute P1-F for the original distribution.

On every selected parent, all four fine signals stay unchanged. On the added strip $z\in[6d,7d]$, $h(z)$ is bounded below by a positive constant depending on $d$. The prime number estimate above gives $\sum_{\rm strip}\log p/\sqrt p\asymp_d e^{T/2}$. The parent mean therefore increases by at least $c_d' e^{T/2}T^{-3}$ for a constant $c_d'>0$, overwhelming the original $O_d(e^{T/2}T^{-5})$ mean. Its energy is at least a positive multiple of $e^T T^{-6}$ eventually, while the unchanged fine budget is $O_d(e^T T^{-10})$.

Even the pair estimates survive. On any late window all weight multipliers are $1+O_d(T^{-3})$. Each separate cell diagonal is $O_d(T)$, so its change is $O_d(T^{-2})$. The same-base bound survives bounded multipliers. Consequently the modified $C_n+M_n$ tends to minus infinity along the selected subsequence despite the same diagonal main term. This example preserves the order-three Chebyshev error used for the diagonal. It does not assert preservation of the order-five estimate.

## Finite sensitivity check

Run `python check_outer_fold.py`. The last column gives the positive relative increase $\epsilon$ in **all** outer weights for that individual cell which makes $P(A+(1+\epsilon)O)=B_n$. This test is separate from the sparse comparison construction. It verifies the threshold by recomputing the modified parent and all four children.

| $n$ | $\|A\|$ | $\|O\|$ | $\|A+O\|$ | $B_n$ | $C_n+M_n$ | $\epsilon$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.62798 | 1.57211 | 0.10597 | 10.02549 | 14.19479 | 2.04710 |
| 5 | 21.73055 | 21.72522 | 0.00959 | 13.92698 | 14.60948 | 0.17202 |
| 10 | 529.57274 | 529.59606 | 0.03073 | 13.30613 | 13.37247 | 0.006844 |

These are floating-point measurements for $d=1/(2\pi)$, not bounds for later cells.

