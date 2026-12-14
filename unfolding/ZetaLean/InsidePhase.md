# Successive phase composition before integration

**Main result.** Composing centered phases at one spatial point gives exactly the same full-window response at every refinement. The old signed row cancels when both entries are multiplied by that common response. The integral of the signed kernel against the phase on a cell is a different quantity and can remain nonzero. The second spatial derivative of the recombined phase gives the square of the frequency.

## 1. The order of operations

For a fixed spatial profile $G$ and a fixed window $[-a,a]$, write

$$
\phi_s(u)=e^{(1/2-s)u},\qquad s_m=\frac12+\frac{s-1/2}{m}.
$$

Divide the displacement from $1/2$ by $m$, keeping the center fixed. At $s=1/2+it$ this simply replaces $t$ by $t/m$. For all complex $s$ and positive integers $m,n$,

$$
\left(\phi_{s_{mn}}(u)^n\right)^m
=\phi_{s_{mn}}(u)^{mn}=\phi_s(u).
$$

For example, at $t=6$ the elementary phase for six subdivisions is $e^{-iu}$. Cubing and then squaring it gives $e^{-6iu}$, just as squaring and then cubing does.

The new measurement uses one copy of the spatial profile,

$$
I_m\{G\}(s)=\int_{-a}^{a}G(u)\phi_{s_m}(u)^m\,du=I_1\{G\}(s).
$$

This identity also holds with any common integration interval. The old operation $I_1\{G\}(s_m)^m$ multiplies integrals and generally involves $m$ independent spatial variables. Any use of the new formula requires a common profile and window. Varying either can still change the answer. See `inside_phase_eq`, `inside_nested` and `inside_weight_eq` in the [Lean file](ZetaLean.lean).

## 2. A nonzero signal with a balanced row

Keep the [previous example](SixCellTest.md) at $a=\pi/2$, so the half-angle is $\pi/4$, $\Gamma(a)=2$ and $J=\cos^2(u)\sin(6u)/6$. Put $K=-J'/2=P+Q$ and define $H_m(t)=-\operatorname{Im} I_m\{K'\}(1/2+it)$. All harmonics enter the same integral through

$$
K'(u)=\frac13\sin(4u)+\frac32\sin(6u)+\frac43\sin(8u).
$$

| Frequency $t$ | $H_2(t)$ | $H_3(t)$ | $H_6(t)$ | Phase curvature at zero |
|---:|---:|---:|---:|---:|
| 4 | $\pi/6$ | $\pi/6$ | $\pi/6$ | 16 |
| 6 | $3\pi/4$ | $3\pi/4$ | $3\pi/4$ | 36 |
| 8 | $2\pi/3$ | $2\pi/3$ | $2\pi/3$ | 64 |

The two spatial masses on the first level-3 cell are $p_3=\sqrt3/128$ and $q_3=-p_3$. For every frequency we now have

$$
p_3H_3(t)+q_3H_4(t)=(p_3+q_3)H_1(t)=0.
$$

At $t=6$ the two terms are $+3\pi\sqrt3/512$ and $-3\pi\sqrt3/512$. The common signal survives separately. At the previous probe $t=24$ the new common signal itself vanishes, so that probe alone would miss the distinction. The identities `inside_shared_row`, `inside_three_row`, `inside_harmonics` and `inside_nontrivial` establish the general balance and the nonzero example.

This cancellation holds even at frequencies unrelated to any zeta zero. Further, equality of these integrated phase products does not imply the [equal-piece hypothesis](SuccessiveCompatibility.md) for the integrated function. For example $H_m(2)=0$ while $H_m(2+2)=\pi/6$. Thus $H_m(2+2)\ne H_m(2)^2$.

## 3. What happens inside a cell?

Applying different subdivision counts to the two spatial functions at the same $u$ gives

$$
P(u)\phi_{s_m}(u)^m+Q(u)\phi_{s_n}(u)^n
= K(u)\phi_s(u).
$$

The phase still varies with $u$. At $t=6$ the first three cell tests therefore retain their previous strictly negative real parts.

| Endpoint | Real part of the weighted integral, approximately |
|---|---:|
| $\pi/2$ | −0.196349540849362 |
| $\pi/3$ | −0.186572755571432 |
| $\pi/6$ | −0.121122908621644 |

The signs hold for every positive subdivision count by `inside_cell_negative`. This is why multiplying a pair of previously integrated masses by a common scalar cannot establish actual weighted cell cancellation.

### A separate product-rule identity

If the intended operation is to phase the **primitive** before differentiating, the product rule requires a second term,

$$
-\frac12\frac{d}{du}\big[J(u)\phi_s(u)\big]
=\left[K(u)+\frac{s-1/2}{2}J(u)\right]\phi_s(u).
$$

The right side integrates to zero between any two zeros of $J$. At $t=6$ the correction is $3iJ(u)$ inside the bracket. Lean proves the integral from zero to each grid endpoint in `phased_primitive_cell` and `phased_primitive_grid`. Subtracting two such identities gives the result between endpoints. This changes the integrand. It cancels for every $s$ and hence cannot serve as a zero discriminator by itself.

## 4. Where quadratic scaling holds

Let $C_m(t)$ be minus the real part of the second spatial derivative of $\phi_{s_m}^m$ at zero on the critical line. Direct differentiation gives

$$
C_m(t)=t^2,\qquad C_{mn}(rt)=r^2 C_m(t).
$$

Subdividing the phase keeps the curvature fixed. Changing the physical frequency by $r$ multiplies the curvature by $r^2$. The raw spectral output fails this scaling as a candidate for the time law $E_k(x)=H_m(kx)$, since $E_4(1)=\pi/6$ and $E_2(4)=2\pi/3$. See `inside_curvature`, `inside_curvature_scale` and `inside_scaling_failure`.

Applying the [previously calibrated heat rule](RefinementUniqueness.md) at the **integer-$\pi$ frequencies** gives

$$
D_m(k,x)=\exp\left(-\frac{x}{\pi}C_m(k\pi)\right)
=e^{-\pi k^2 x},\qquad D_m(rk,x)=D_n(k,r^2x).
$$

For $x>0$ the sum over integer $k$ is the earlier [heat kernel](HeatCycles.md). The formal results `phase_damping_eq`, `phase_damping_scale`, `phase_damping_limit` and `phase_damping_sum` connect this formula to the repeated curvature steps. Exponentiating with the factor $1/\pi$ is an additional operation. Phase composition alone does not force heat evolution or the Mellin measure, and this calculation does not address off-line zeros.

## Reproduction

Run the [quadrature check](check_inside_phase.py) with Python and mpmath from the workspace root.

    python -B ZetaLean/check_inside_phase.py

The program computes the powers before integration for both orders of 2 and 3, checks one off-line complex probe, compares the two cell operations, and differentiates the recombined phases numerically. It imports the spatial profiles from [the earlier check](check_six_cells.py). The table decimals are numerical. The sign and balance statements are exact.
