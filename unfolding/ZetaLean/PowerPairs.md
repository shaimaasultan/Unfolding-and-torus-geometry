# P1-F and signed correlations of prime powers

[Checklist](LEAN_CHECKLIST.md) · [Lean](PowerPairs.lean) · [Numerical check](check_power_pairs.py) · [Full distribution](FullPowers.md)

## Exact criterion verified in Lean

Fix $d>0$ and let $T=8dn$. For scale $s$ and cell index $l$, write $v_{s,l}(m)$ for the vector of Fourier coefficients at $k=0,1,-1$ of the single summand

$$
4\frac{\Lambda(m)}{\sqrt m}
(K_{2s}-\cosh^2(s/4)K_s)(2s(l+r)-\log m),\qquad
K_s(x)=(s-|x|)_+/s^2,\quad 0\le r\le1.
$$

Only $m=p^a$ with $a\ge1$ contribute, with weight $\Lambda(m)=\log p$. Taking the real part of the Hermitian product, define

$$
Q(i,j)=\frac14\sum_{r=0}^3
\langle v_{d,4n+r}(i),v_{d,4n+r}(j)\rangle_{\mathbb R}
-\langle v_{4d,n}(i),v_{4d,n}(j)\rangle_{\mathbb R}.
$$

The common support lies in $[T-8d,T+16d]$ in log coordinates. The finite expansion in `signed_margin` uses one cutoff for all five cells. Sum **ordered pairs** so both orientations count. Denote the sums on $i=j$, on unequal powers of the same prime, and on different prime bases by $D_n,S_n,C_n$ respectively. The least prime factor identifies each contributing base.

$$
B_n-P_{\rm parent}=D_n+S_n+C_n.
$$

Thus `base_test` gives P1-F exactly when $C_n\ge-D_n-S_n$ eventually. This retains the signs lost by bounding each coefficient separately. The following asymptotic estimates are written mathematics. Lean verifies the implication from the limits and a positive lower bound in `centered_suffices`.

## Same prime and diagonal estimates without RH

Two distinct exponents in the common support require $\log p\le24d$. There are finitely many such primes for fixed $d$, each with at most $1+24d/\log p$ exponents in the window. Each vector for these bases is $O_d(e^{-T/2})$. Consequently $S_n=O_d(e^{-T})$.

For a cell starting at $U=2sl$, put $c_s=\cosh^2(s/4)$ and

$$
\Phi_{s,k}(u)=4\int_0^1(K_2-c_sK_1)(2r-u)e^{-2\pi ikr}\,dr,\quad
f_s=\sum_{k=0,\pm1}|\Phi_{s,k}|^2,\quad J(s)=\int_{-2}^4 f_s(u)\,du.
$$

The cell diagonal is $s^{-2}\sum_m\Lambda(m)^2 f_s((\log m-U)/s)/m$. The function $f_s$ is Lipschitz and supported on $[-2,4]$. Reflection $r\mapsto1-r$ gives $f_s(2-u)=f_s(u)$, so $\int u f_s(u)\,du=J(s)$.

For primes, integrate $g(x)=(\log x)f_s((\log x-U)/s)/x$ against $d\theta(x)$, where $\theta(x)=\sum_{p\le x}\log p$. Use the unconditional [Chebyshev function estimates of Broadbent et al.](https://arxiv.org/abs/2002.11068) with $\theta(x)-x=O(x/\log^3 x)$. On $[e^{U-2s},e^{U+4s}]$, $g$ vanishes at the endpoints and has total variation $O_s(Ue^{-U})$ by the product rule. Partial summation therefore costs $O_s(U^{-2})$. Substituting $x=e^{U+su}$ gives $s^{-2}\int g(x)\,dx=(U+s)J(s)/s$. The $O_s(Ue^{U/2})$ higher powers each contribute $O_s(U^2e^{-U})$, absorbed in the error.

The four fine centers average to the parent center $T+4d$. Hence

$$
D_n=M_n+O_d(T^{-2}),\qquad
M_n=(T+4d)\frac{J(d)-J(4d)/4}{d}.
$$

### Positive diagonal slope at the reference width

For $0<d\le1/6$, including $d=1/(2\pi)$, the slope is positive. In the norm over $u$ and the three modes, $\|\Phi_d/4\|^2\ge1/640$. Indeed on $[-2,-1]$ the zero mode of $\Phi_d/4$ is $(2+u)^2/16$, and reflection supplies a second equal integral. Bessel's inequality in $r$, followed by integration in $u$, bounds the change by

$$
\|(\Phi_{4d}-\Phi_d)/4\|
\le |c_{4d}-c_d|\sqrt{\int K_1^2}
\le \sinh^2(1/6)\sqrt{2/3}
\le (6/35)^2\sqrt{2/3}<1/\sqrt{640}.
$$

Here $\sinh x\le x/(1-x^2)$ follows by comparing series. Thus $\sqrt{J(4d)}<2\sqrt{J(d)}$. This argument makes no slope claim outside the stated range.

## Remaining arithmetic question

The exact margin is $C_n+M_n+O_d(T^{-2})$. A fixed $\delta>0$ with $C_n+M_n\ge\delta$ for every sufficiently large $n$ would suffice. This stronger target is optional. If the centered sum approaches zero, the exact criterion still applies and the sign of the error matters. A negative gap bounded away from zero along an infinite subsequence would refute P1-F.

The one-variable prime estimate controls the diagonal. Applying it to each of the two prime sums separately can leave errors of size $O_d(e^{T/2}T^{-3})$ per weighted sum, far too large for the centered comparison. The outstanding step is a lower bound for the signed sum over **different** bases with the same four fine windows and parent window. No independence assumption or RH input was used. Even a proof of P1-F would leave the omitted modes and scale transfer in P2-F.

## Finite check

Run `python check_power_pairs.py` at $d=1/(2\pi)$. The script checks individual coefficient sums against direct integration and checks ordered products explicitly for windows with fewer than 500 entries. Larger windows use grouped squared norms. The prediction uses numerical quadrature.

| $n$ | $D_n$ | $M_n$ | $S_n$ | $C_n$ | Margin | $C_n+M_n$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 16.448340 | 21.418910 | 0.790042 | −7.224123 | 10.014259 | 14.194787 |
| 5 | 77.850750 | 78.536002 | 0.002665 | −63.926526 | 13.926890 | 14.609476 |
| 10 | 149.865075 | 149.932368 | 0.000006 | −136.559895 | 13.305186 | 13.372473 |

All ten margins were positive and all ten distinct-base terms were negative. These are floating-point checks over a finite range.
