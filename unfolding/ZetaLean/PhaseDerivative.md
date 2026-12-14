# The odd derivative on the 2a-lattice

This calculation tests a candidate for the spectral kernel in §§5.1–5.4 of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*, pp. 21–23. The spatial variable is x, the centered phase is u and the complex spectral variable is s.

## Spatial calibration and phase

Let $a>0$, $x=(n+r)/(2a)$, and put $u=2ax-a=n+r-a$. Reflection sends u to $-u$. The interval $[0,1]$ becomes $[-a,a]$. The first positive refinement $x=1/2+\pi/(4a)$ has phase $\pi/2$, so it is outside the open window when $a\le\pi/2$.

For the normalized spatial kernel set

$$
K_a(x)=N_a(x)\cot(ax)\cot(a(1-x)),\qquad
F(u)=K_a\left(\frac12+\frac{u}{2a}\right).
$$

For a symmetric multiplier with the §4 calibration, $F(0)=-1/2$ and $F(-u)=F(u)$. Consequently $G=F'$ satisfies $G(-u)=-G(u)$ and $G(0)=0$. The change of variable gives $G(u)=K_a'(x)/(2a)$ wherever differentiable. The factor $1/(2a)$ cancels the Jacobian $du=2a\,dx$ in the derivative integral. The value at the center calibrates F alone.

The formal results use a differentiable extension of F with continuous derivative for integration by parts. This is a hypothesis about the **product**, including its regularization at cotangent poles. Lean's totalized division at a pole does not establish a smooth extension. A smooth symmetric cutoff supported strictly inside the window and away from poles, equal to one near the midpoint, suffices for a local model. Differentiating the tapered product includes the derivative of the taper.

## A candidate centered transform

Choose the finite transform

$$
T_a[f](s)=\int_{-a}^{a}f(u)e^{(1/2-s)u}\,du,\qquad
H_a=T_a[G],\qquad B_a=T_a[F].
$$

On $s=1/2+it$ this is the Fourier transform in u at frequency t. Equivalently it uses the Mellin variable $y=e^u$ with measure $dy/y$. This choice centers spectral reflection at $1/2$. It is additional structure beyond the lattice definition. The paper uses $e^{isx}$ for synthesis in (5.1) and $e^{-isx}$ for analysis of A in §5.2. An inversion argument connecting those conventions to this centered transform would need separate justification.

Reflection and integration by parts give

$$
H_a(1-s)=-H_a(s),\qquad
H_a(s)=F(a)e^{(1/2-s)a}-F(-a)e^{-(1/2-s)a}+(s-1/2)B_a(s).
$$

Evenness alone gives equal endpoint values. The exponential factors can differ. If both endpoints vanish, then

$$
H_a(s)=(s-1/2)B_a(s),\qquad H_a(1/2+it)=it B_a(1/2+it).
$$

Thus the derivative weights an existing mode by its centered frequency. The spatial calibration survives in F, while the derivative transform vanishes at the spectral midpoint.

## Testing equations (5.1)–(5.9)

Let $L(s)=\xi'(s)/\xi(s)$ for the entire completed xi. The functional equation gives $L(1-s)=-L(s)$ at regular points. Hence $L(s)H_a(s)$ is even under $s\mapsto1-s$. This proves the symmetry required of the proposed product in (5.5) without assuming RH. At a zero, division in Lean is totalized. The value assigned there does not compute a residue.

For a fixed s and constant C, write $W(x)=B_a(s)C e^{isx}$. Under the zero endpoint condition the exact identity is

$$
H_a(s) C e^{isx}=\left(-i\frac{d}{dx}-\frac12\right)W(x).
$$

Choosing $C=L(s)$ gives the equation (5.1) integrand with the proposed weight. Choosing $s=\rho$ and $C=m_\rho$ gives the corresponding term of (5.3) for a zero of multiplicity $m_\rho$, assuming the contour argument supplies that residue. The derivative here acts on one exponential at a time. Passing it through the whole contour or an infinite zero sum would require convergence estimates.

Two separate tests remain.

1. **Equation (5.6).** For a finite nonzero L and vanishing endpoints, matching the paper's ratio is equivalent to
   $$
   \widehat A_a(s)=L(s)(s-1/2)B_a(s).
   $$
   The proof treats the left side as an independently supplied value. Defining it to equal the right side would give no verification of the Fourier inversion step. In particular the vertical contour $s=c+it$ in (5.1) gives $e^{isx}=e^{icx-tx}$, so ordinary real-frequency inversion does not follow directly. The exponential can grow in one direction even when the weight has rapid polynomial decay.
2. **Equation (5.7).** Suppose $A_a(1-\rho)=A_a(\rho)$ at a pair of reflected zeros and both interpolation identities $H_a(\rho)=A_a(\rho)$ and $H_a(1-\rho)=A_a(1-\rho)$ hold. Then $A_a(\rho)=-A_a(\rho)$ and both coefficients vanish. This conclusion is conditional on symmetry at the complex arguments. Real-window symmetry alone does not supply those evaluations. If nonzero coefficients are intended, the interpolated quantity must respect the odd spectral symmetry, or one must justify a different interpretation of the two domains.

The centered derivative therefore supplies a candidate with the correct parity and a precise action on each exponential. Identifying it with the paper's weight needs an independently defined transform of A and a compatible interpolation condition. This calculation makes no inference about the real parts of zeta zeros.

## Lean results

See [ZetaLean.lean](ZetaLean.lean). The spatial results are **phase2_lattice**, **window2_normalized** and **phase_derivative_odd**. The transform calculations are **odd_phase_weight**, **phase_weight_parts** and **derivative_spectral_term**. The explicit formula tests are **xiSlope_reflect**, **phase_xi_even**, **phase_ratio_test** and **phase_interpolation_obstruction**.

## A concrete check

The [numerical check](check_phase.py) uses $a=0.6$ and $F(u)=-\frac12\cos^2(\pi u/(2a))$ on $[-a,a]$ with zero extension. In the open spatial window this is realized by
$$
N_a(x)=-\tfrac12\sin^2(\pi x)\tan(ax)\tan(a(1-x)).
$$
Both cotangents are finite and nonzero inside this window. The extension of F is continuously differentiable, sufficient for the integral calculation. It is not claimed to satisfy every smoothness or contour assumption of the paper. The script computes $H_a$ independently by quadrature and differentiates completed xi numerically at regular points. No zeros are supplied. At $s=1/2+3i$, $0.33+7i$ and $1.2+14i$, all three checks (odd reflection, derivative multiplier, even product) had absolute discrepancies below $10^{-38}$ at 45-digit working precision.
