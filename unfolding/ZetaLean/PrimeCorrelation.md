# Reciprocal weights and the exact three-point correlation

[Lean file](PrimeCorrelation.lean) · [Finite check](check_prime_correlation.py) · [Earlier joint bound](PrimeJoint.md)

## Two individual pole cancellations

Take $d=1/(4a)>0$ and $h=2d$. The identities involving a cell average also hold for arbitrary $h>0$. Write $p=e^{d/2}$ and $q=e^{-d/2}$ for the two translation factors. Here $p$ denotes a factor, not a prime index. The precise symmetry used is $pq=1$ and reversal of the two outer samples. The calibration gives $4\cosh^2(d/4)-2=p+q$. These facts concern translations of the pole in log coordinates. No heat inversion law or spectral phase identity is assumed for the prime error.

Let $F_d=M_d-P_d$ with the full prime sum and the normalization from [PrimeRefinement.md](PrimeRefinement.md). Set $(x,y,z)=(F_d(t-d),F_d(t),F_d(t+d))$. The **reciprocal_residual**, **edges_prime_only** and **edge_lag** identities give

$$
\begin{aligned}
U(t)&=qy-x=P_d(t-d)-qP_d(t),\\
V(t)&=z-py=pP_d(t)-P_d(t+d),\\
R_d(t)&=U(t)-V(t)=4D_d(t),\qquad U(t)=qV(t-d).
\end{aligned}
$$

Both pole terms vanish separately since $M_d(t\pm d)=e^{\pm d/2}M_d(t)$. This orientation lets us work directly with the prime sums.

## What reverses and what survives

Use $[x,y]=\operatorname{Re}(x\overline y)$ and put $G(x,y,z)=[qy-x,z-py]$. This is a product, with no subtraction of sample means or division by variances. **oriented_expand** gives

$$
G=q[y,z]+p[x,y]-[x,z]-|y|^2.
$$

If $G^*=G(z,y,x)$, Lean verifies

$$
\begin{aligned}
G-G^*&=(q-p)([y,z]-[x,y]),\\
G+G^*&=(p+q)([x,y]+[y,z])-2([x,z]+|y|^2).
\end{aligned}
$$

For any sequence $u_k$, including $u_k=F_d(t+kd)$ at any offset, **reversal_boundary** gives

$$
\sum_{k=0}^{N-1}(G-G^*)(u_k,u_{k+1},u_{k+2})
=(q-p)([u_N,u_{N+1}]-[u_0,u_1]).
$$

This telescoping result alone gives no size bound on the endpoints. The symmetric part still contains the product at distance $2d$. **symmetric_signs** checks that the reversal-invariant triples $(1,1,1)$ and $(-1,1,-1)$ give opposite signs at the same weights. These are algebraic tests of the symmetry. Neither is asserted to be a triple of actual prime errors.

## Exact criterion for the complete prime sequence

Let $\langle\cdot\rangle_n$ denote the mean on $[nh,(n+1)h]$. Define

$$
B_n=\langle |U|^2+|V|^2\rangle_n,\qquad
C_n=\langle [U,V]\rangle_n=q\langle [V(t-d),V(t)]\rangle_n.
$$

Use $A_n$ for the signed diagonal and $L_n,O_n$ for the like-sign and opposite-sign magnitudes of [PrimeCrossTerms.md](PrimeCrossTerms.md). Here $C_n$ is the edge correlation, distinct from the ordered prime cross term $L_n-O_n$. The exact energy and margin are

$$
16\langle |D_d|^2\rangle_n=B_n-2C_n,\qquad
C_n-\frac{B_n-16A_n}{2}=-8(L_n-O_n).
$$

Thus **dominance_iff_corr** requires $C_n\ge(B_n-16A_n)/2$. Negative correlation is compatible with dominance when the threshold is lower. **dominance_of_edges** gives a simpler sufficient test $B_n\le8A_n$, using $|U-V|^2\le2(|U|^2+|V|^2)$ only after the two pole cancellations. The new estimate and the previous joint estimate are separate upper bounds.

## Numerical check

Run the linked Python script with NumPy. At $h=1/\pi$ and $d=h/2$ it sieves the full prime range for cells 0–44, partitions each cell at all translated tent knots, and integrates the affine products by the quadratic formula. It checks the margin and energy against the signed two-scale implementation. Results are floating point.

| Cell | $C_n$ | Threshold | $B_n/8$ | $A_n$ |
|---:|---:|---:|---:|---:|
| 6 | −5.722677 | −3.386796 | 2.137307 | 1.492003 |
| 7 | −0.306771 | −9.726075 | 1.368052 | 1.899785 |
| 10 | −4.801895 | −14.771023 | 1.475926 | 2.584341 |
| 44 | −0.395389 | −116.751237 | 0.594469 | 14.891139 |

The new sufficient test held on cells 7–44, including 7 and 10 where the earlier joint test failed. The exact threshold failed on cells 2–6. Neither the eventual threshold nor the stronger eventual sufficient test has been established.

The next arithmetic question can be posed using only one function. Since $U(t)=qV(t-d)$, it suffices to bound the sum of the mean square of $V$ on the current cell and $q^2$ times its mean square on the cell shifted left by $d$, against $8A_n$. This estimate must retain cancellation inside $pP_d(t)-P_d(t+d)$.
