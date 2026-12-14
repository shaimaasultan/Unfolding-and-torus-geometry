# Normalized energy and the complete remainder

The [fixed-contour calculation](ArithmeticEnergy.md) now establishes the arithmetic connection with a decaying left-line integral and gives the exact cell-energy growth exponent. It avoids the infinite contour shift discussed below.

The [Lean module](NormalizedEnergy.lean) proves an equivalence to Mathlib's `RiemannHypothesis` under the inputs below. The bound for the actual zeta signal remains open. The numerical and contour calculations in this note are separate from the Lean proof.

## What Lean proves

Fix $h=1/(2a)>0$. For the distinct nontrivial zeros of zeta put $z_\rho=\rho-1/2$. Use positive integer weights $m_\rho$ and set

$$
W_h(z)=\left(\frac{\sinh(hz/2)}{hz/2}\right)^2,\quad W_h(0)=1,\qquad
S_h(t)=\sum_\rho m_\rho W_h(z_\rho)e^{z_\rho t}.
$$

The theorem **rh_iff_energy** uses two analytic inputs.

* **Strip** places the nontrivial zeros in $0<\Re\rho<1$.
* **Mass** requires $\sum_\rho m_\rho/\max(1,|z_\rho|)^2<\infty$. For actual multiplicities the zero count recalled on p. 73 of the kernel–lattice draft gives this by dyadic summation. The contribution at heights in $[2^j,2^{j+1})$ is $O((j+1)2^{-j})$. This zero-count estimate and the strip theorem are external inputs to the Lean theorem.

For any such weights, RH is equivalent to continuity of $S_h$ and

$$
\exists B\ge0\quad\forall n\in\mathbb N,\qquad
E_n=\int_0^1 |S_h(h(n+r))|^2\,dr\le B .
$$

Continuity is bundled into **Controlled** to rule out Lean's default integral value for nonintegrable functions. It is automatic for the signal on paper by locally uniform convergence. The formal forward proof establishes it under RH. The subexponential variant is treated in [ArithmeticGrowth.lean](ArithmeticGrowth.lean) with additional arithmetic inputs.

The smoothing is a triangular average from the width of a cell. Its multiplier only has zeros on the imaginary axis. Lean proves the following steps.

1. **mass_escape**, **mass_separated** and **mass_coeff** give local isolation and absolute summability. **modes_control** proves the forward direction.
2. **wave_laplace** and **initial_of_strip** integrate a single exponential on a cell, sum the geometric series, and justify the exchange of integrals and sums near $w=1$. The factor $h$ converts $dr$ to $dt$.
3. **block_bound** uses $u\le u^2+1$ for $u\ge0$. On $\Re w>d>0$ the norm of the offset integral of $S_h(t)e^{-wt}$ is at most $(B+1)e^{-dhn}$. **transform_analytic** sums these holomorphic cell integrals.
4. **local_poles**, **continue_poles** and **no_right_pole** continue the partial fraction identity through the right half-plane. Near a candidate pole $x$ they multiply by $w-x$ and compare the limiting values. A nonzero residue at $x$ cannot be canceled by any other distinct point. **weight_ne** excludes a zero of the multiplier there. **reflect_point** uses the zeta functional equation to exclude the other half.

Thus no spectral interpolation, simplicity of the zeros, equality of individual phases, or prior assumption of RH is needed for the reverse implication.

## What the complete remainder must supply

For one fixed smoothing and the same centered transform, suppose

$$A=S_h+(T+P+R).$$

If $A$ has bounded energy, **rh_iff_complete** gives RH exactly when $T+P+R$ has bounded energy. **rh_iff_tail** reduces this to $R$ if $T$ and $P$ are separately controlled. This follows from $|F-G|^2\le2|F|^2+2|G|^2$. **even_uncontrolled** checks the even counterexample $F(t)=|t|$. Evenness by itself supplies no bound.

The main explicit formula on pp. 51–54 uses $e^{isx}$. At $s=c+iv$ this factor has modulus $e^{-vx}$. Polynomial vertical decay alone cannot justify an absolute bound when $v\to-\infty$ and $x>0$. The present signal instead uses the centered exponential from the appendix convention. Its modulus on a left line $\Re(s-1/2)=-d$ is $e^{-dt}$. For an absolutely integrable vertical amplitude with integral norm $M$, the resulting tail satisfies $|R(t)|\le M e^{-dt}$ for $t\ge0$. **control_left** proves the implication from this estimate and continuity to bounded energy.

The other side of the contour still needs control. The endpoint and trivial-zero poles of $\zeta'/\zeta$ have different bookkeeping from those of the entire $\xi$ in [CompletionCorrection.md](CompletionCorrection.md). One cannot import a bounded spatial $A$ from a different transform and retain the same spectral sum.

## Arithmetic form of the remaining estimate

Here is a way to test the cancellation without reading zero heights into the normalization. In this calculation take $m_\rho$ to be the actual orders of the zeros. Let

$$K_h(u)=\frac{(h-|u|)_+}{h^2},\qquad
Q_h(t)=\sum_{k\ge2}\frac{\Lambda_{\rm vM}(k)}{\sqrt{k}} K_h(t-\log k),$$

where $\Lambda_{\rm vM}(p^j)=\log p$ and it vanishes elsewhere. Only $e^{t-h}<k<e^{t+h}$ contribute. The bilateral Laplace transform of $K_h$ is $W_h$.

To see the signs, integrate $(\zeta'/\zeta)(s) W_h(s-1/2)e^{(s-1/2)t}$ on a vertical line to the right of 1 with measure $ds/(2\pi i)$. Inserting the logarithmic derivative Dirichlet series gives $-Q_h(t)$. On shifting left, the nontrivial zeros give $S_h$, the pole at 1 gives $-M_h$, and the trivial zeros give $D_h$, with

$$
M_h(t)=W_h(1/2)e^{t/2},\qquad
D_h(t)=\sum_{j\ge1}W_h(2j+1/2)e^{-(2j+1/2)t}.
$$

Consequently the identity to justify for $t>h$ after passing to the contour limit is

$$S_h(t)=M_h(t)-Q_h(t)-D_h(t).$$

This derivation is conditional on the contour shift, including avoidance of poles and vanishing horizontal integrals. It gives a specific target for the centered transform. It does not certify the draft's decomposition. For $t\ge2h$, positivity and unit mass of $K_h$ give $W_h(u)\le e^{hu}$ for $u\ge0$, so

$$0\le D_h(t)\le \frac{e^{-5(t-h)/2}}{1-e^{-2(t-h)}}.$$

The first two compact cells can be handled directly from continuity of $S_h$. Hence, once the arithmetic identity holds, the outstanding estimate is precisely

$$
\sup_{n\ge2}\int_0^1\left|M_h(h(n+r))-Q_h(h(n+r))\right|^2\,dr<\infty .
$$

The pole term grows exponentially. Bounding the prime sum and pole term separately by their sizes loses the needed cancellation. The error between them has to be estimated **before squaring**. The triangle weight also fixes the normalization of the main term exactly, since replacing the prime-power measure by $dx$ gives $\int_0^\infty x^{-1/2}K_h(t-\log x)\,dx=M_h(t)$ by substitution. This is a centering calculation, not an estimate of the prime-power error.

## Finite diagnostic

Run **python check_energy.py** with NumPy and mpmath. At $a=\pi/2$ and $h=1/\pi$, the code evaluates the arithmetic side at 1024 midpoint offsets per cell and includes 40 trivial zeros. The comparison uses conjugate pairs at the first 25 or 100 computed critical-line heights. The arithmetic side uses no nontrivial zero heights.

| Cell | RMS of main | RMS of prime sum | Energy of arithmetic side | RMS error, 25 pairs | RMS error, 100 pairs |
|---:|---:|---:|---:|---:|---:|
| 6 | 2.825617 | 2.891938 | 0.025701 | 0.012660 | 0.002485 |
| 16 | 13.877600 | 13.824890 | 0.043949 | 0.015689 | 0.003839 |
| 28 | 93.703484 | 93.798644 | 0.024835 | 0.017083 | 0.004209 |
| 36 | 334.746963 | 334.699756 | 0.048232 | 0.016379 | 0.003622 |

Changing from 512 to 1024 offsets changed the estimated energies by less than $8\cdot10^{-7}$ on these cells. This checks the scaling and signs numerically. The comparison is neither a certified error estimate nor a bound uniform in $n$.
