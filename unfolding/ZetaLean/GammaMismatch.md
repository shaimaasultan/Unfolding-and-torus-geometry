# Gamma calibration and the joint mismatch budget

[Lean statements](GammaMismatch.lean) · [Numerical test](check_gamma_mismatch.py) · [Support analysis](OuterFold.md) · [Checklist](LEAN_CHECKLIST.md)

## What the calibration fixes

For $0<a<\pi$, the principal inverse of $\Gamma(a)=\cot^2(a/2)+\cot(a/2)$ gives $d=1/(4a)$. This fixes the fine-cell length $2d$ and parent length $8d$. At $a=\pi/2$ we have $\Gamma(a)=2$ and $d=1/(2\pi)$.

For $T=8dn$, split the parent Fourier coefficients of the actual von Mangoldt sum into $A$ from $\log m\in[T-2d,T+10d]$ and $O$ from the complement within the finite parent cutoff. The vectors use modes $(0,1,-1)$ in complex Euclidean space with the real inner product. Theorem `parent_parts` adds their finite sums back to the original parent coefficients.

Write $r=\|A\|$, $s=\|O\|$, $p=rs$ and $h=\operatorname{Re}\sum_k A_k\overline{O_k}$. The two costs are

$$
R=(r-s)^2,\qquad E=2(p+h),\qquad R+E=\|A+O\|^2.
$$

The angular cost $E$ is nonnegative and equals $2p(1+\cos\theta)$ for nonzero vectors. This definition also works at zero. Theorems `gamma_test` and `signed_test` identify the joint budget test with P1-F and the signed pair criterion respectively. The common phase $\exp(i\Gamma(a)/(2a))$ preserves each cost separately by `gamma_rotation`. Changing $a$ also changes the width and therefore the vectors. Common rotation invariance makes no comparison between different widths.

## A sufficient estimate in terms of a Gram determinant

Let $G=p^2-h^2$ be the determinant of the real Gram matrix. The identity $E(p-h)=2G$ gives, when $p>0$ and $h\le0$,

$$
R+\frac{G}{p}\ \le\ \|A+O\|^2\ \le\ R+\frac{2G}{p}.
$$

Thus an eventual **sufficient** estimate is

$$
2G\le (B_n-R)p.
$$

Here $B_n$ is exactly the average of the four three-mode child energies from [FullPowers](FullPowers.md). The theorem `eventual_gram` requires eventual positive $p$, nonpositive $h$ and this inequality. For $p=0$ the exact test reduces to $R\le B_n$. When $h/p\to-1$, $G/p=E(1-h/p)/2$ is asymptotically as accurate as the exact angular cost, while the upper bound can cost a factor of two on that term.

The [written relative alignment result](OuterFold.md) supplies the first two sign conditions at the reference width, outside Lean. It gives no comparison with the remaining budget $B_n-R$. The reweighted example there retains the same calibration and violates contraction. It rules out a proof from those geometric identities alone. The exact arithmetic weights are essential to the outstanding question.

## Reproducible finite test

Run `python check_gamma_mismatch.py`. The script uses the actual prime powers and the stable formula $E=rs\|A/r+O/s\|^2$ when $rs>0$. For real signals the three modes are represented isometrically by $(z_0,\sqrt2\operatorname{Re}z_1,\sqrt2\operatorname{Im}z_1)$. A squared cross product computes $G$ without subtracting nearly equal large numbers. The script checks common phase invariance, the direct parent integral and the Gram bounds.

| $a$ | Cells | Maximum $(R+E)/B_n$ | Maximum $(R+2G/p)/B_n$ |
|---|---:|---:|---:|
| $\pi/2$ | 1–10 | 0.001120148 | 0.001927658 |
| $\pi/4$ | 1–4 | 0.009206535 | 0.016570638 |
| $\pi/6$ | 1–2 | 0.130713570 | 0.238453221 |
| $\pi/8$ | 1 | 0.026290628 | 0.045613987 |

All 17 floating-point comparisons pass. Different widths use different windows and sample sizes. These observations establish neither monotonicity in $a$ nor an eventual inequality.

