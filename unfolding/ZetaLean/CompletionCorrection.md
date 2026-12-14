# Where the correction comes from in the completed zeta formula

**Result.** The term $itJ(u)/2$ is exactly the contribution of the polynomial that removes the poles of the completed zeta function, with the half factor from $K=-J'/2$. Isolating this contribution requires separating two logarithmic derivatives. Using the scaled logarithmic derivative of the entire xi alone leaves a generally nonzero term. The correction has a removable extension even at zeros and supplies no new zero residues.

The references below are to Shaimaa Said Soltan, *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*, pp. 21–23, equations (5.1)–(5.9) and the proof of Lemma 17. We use the definition of xi on p. 23. The earlier [signed normalization](SixCellTest.md) and [phase composition](InsidePhase.md) fix the spatial model.

## 1. The two completions

Write $k=s-1/2$ and use $\Gamma_E$ for Euler's gamma function, distinct from the lattice height. Put

$$
\Lambda(s)=\pi^{-s/2}\Gamma_E(s/2)\zeta(s),\qquad
P(s)=\frac{s(s-1)}2,\qquad \xi(s)=P(s)\Lambda(s).
$$

For $s\ne0,1$ with $\xi(s)\ne0$, put $L_\xi=\xi'/\xi$ and $L_\Lambda=\Lambda'/\Lambda$. The product rule yields

$$
L_\xi-L_\Lambda=\frac{P'}{P}=\frac1s+\frac1{s-1}.
$$

The scale $P/2$ in the next expression clears the denominator and includes the signed primitive's factor $1/2$. It is a derived choice for extracting the polynomial contribution. Equation (5.1) does not insert it as an extra contour factor.

$$
\boxed{
C(s)=\frac{s(s-1)}4\left(L_\xi(s)-L_\Lambda(s)\right)
=\frac{P'(s)}2=\frac{s-1/2}{2}.}
$$

On the critical line $C(1/2+it)J(u)=itJ(u)/2$. This is exactly the coefficient previously obtained by differentiating the centered phase. The terms containing Euler gamma and ordinary zeta have cancelled. This also explains why the coefficient is independent of the zero heights.

The Lean declarations are `pole_factor_deriv`, `xi_product_deriv`, `completion_pole_pair`, `completion_correction_eq`, `completion_correction_line` and `completion_split`.

## 2. Singular points and residues

The entire xi has value $1/2$ at 0 and 1. The pole terms in the displayed difference belong to the split between the two completions. They do not give poles of $L_\xi$ at those endpoints. The joint expression has the limits

$$
\lim_{s\to w} C(s)=\frac{w-1/2}{2},\qquad
\lim_{s\to w}(s-w)C(s)=0
$$

for every complex $w$, including the values $-1/4$ and $1/4$ for the first limit at 0 and 1. To justify the limits Lean uses analyticity and the nonzero endpoint value to exclude a neighborhood of identically zero xi. At a zero of multiplicity greater than one the combined limit still holds. At a simple zero $\rho$, Lean additionally proves that $L_\xi$ has residue 1 and $(P/2)L_\xi$ has nonzero residue $P(\rho)/2$. It therefore cannot equal $C$ near such a zero. No assumption that all zeros are simple is needed.

See `xi_punctured_nonzero`, `completion_correction_limit`, `correction_no_residue`, `xi_simple_pole_limit`, `scaled_xi_residue` and `xi_only_endpoint`. In Lean division at zero is totalized. Use the punctured limits for the analytic extension.

## 3. The signed normalization and the remaining term

At $a=\pi/2$, $L=6$, $G=1$, write $u=2ax-a$, $J=\cos^2(u)\sin(6u)/6$ and $K=-J'/2$. This is the continued normalized spatial product used in the preceding test. With $\phi_s=e^{-ku}$,

$$
[K+C(s)J]\phi_s=-\frac12\frac{d}{du}(J\phi_s).
$$

Hence integration between successive grid zeros of $J$ gives zero for every regular $s$. The extension works at the excluded points by using $k/2$. Lean proves the identity from zero to every grid node at levels dividing six with any positive number of phase subdivisions in `correction_grid_from_slopes`.

Write $T_s f=\int_{-a}^{a}f(u)e^{-ku}\,du$. Both $J$ and $K$ vanish at the window endpoints. Integration by parts twice gives

$$
T_s K=-\frac{k}{2}T_s J,\qquad
H(s)=T_s K'=-\frac{k^2}{2}T_s J.
$$

If only $L_\xi$ is used in the proposed correction, the result is precisely

$$
\boxed{
T_s K+\frac{P(s)}2 L_\xi(s)T_s J
=\frac{P(s)}2 L_\Lambda(s)T_s J.}
$$

This is a finite-window residual for this substitution. It has not been identified with the entire remainder in equation (5.4). At $s=1/2+6i$ the correction is exactly $3i$. The previous harmonic calculation gives $T_s J=-i\pi/24$ and $T_s K=-\pi/8$, so the two corrected terms cancel. The right side with only the scaled xi substitution is numerically about $-0.74385019907908$.

See `six_primitive_transform`, `six_derivative_transform` and `xi_only_transform_remainder`.

## 4. Keeping the paper's exponential

For the candidate spectral kernel $H$ above, the integrand in the convention of (5.1), before the common contour constant, is

$$
L_\xi(s)H(s)e^{isx}=-L_\xi(s)\,k\,C(s)\,T_s J\,e^{isx}.
$$

Alternatively, for a single mode $A(x)=L_\xi(s)v e^{isx}$, with $s$ and $v$ fixed,

$$
\left(-\frac i2\partial_x-\frac14\right)A(x)=\frac{k}{2}A(x).
$$

Choosing $v=J(u)$ gives a direct realization of the desired correction in a synthesis mode. The derivative acts on the exponential. This mode identity does not exchange a derivative and an infinite contour integral.

Section 5.2 also uses a Fourier analysis factor. To avoid conflating two variables denote its real frequency by $\nu$. Substitution of $x=1/2+u/(2a)$ gives

$$
e^{-i\nu x}=e^{-i\nu/2}e^{-i\nu u/(2a)}.
$$

The product-rule coefficient in $u$ is $i\nu/(4a)$. It equals $it/2$ precisely when $\nu=2at$. The constant phase becomes $e^{-iat}$ and the integration measure changes by $dx=du/(2a)$. Simply setting $\nu=s=1/2+it$ fails. This distinction matters if the centered transform is to be identified with the paper's Fourier transform.

See `six_explicit_integrand`, `corrected_synthesis_mode`, `centered_fourier_analysis`, `analysis_frequency_iff` and `same_variable_obstruction`.

## 5. What remains for equation (5.6)

For finite nonzero $L_\xi(s)$ at a regular point, identifying $H$ with the ratio in (5.6) requires an independent verification of

$$
\widehat A_a(s)=-\frac12 L_\xi(s)(s-1/2)^2 T_s J.
$$

Lean proves the equivalence in `six_formula_ratio_iff`. Defining $\widehat A_a$ by this expression would make the test circular. The analysis does not establish Fourier inversion on the vertical contour, the interpolation in (5.7), or cancellation of the full zero sum. A correction valid at every frequency cannot distinguish zeta zeros on its own.

## Checks

All named results are in [ZetaLean.lean](ZetaLean.lean). The [numerical check](check_completion_correction.py) uses 65-digit arithmetic and the [signed kernel](check_six_cells.py). It differentiates both completions numerically, integrates the spatial profiles, tests the three cell endpoints and checks the derivative of the synthesis exponential. The maximum discrepancy in these identities was below $2\times10^{-64}$ at the three regular probes $1/2+6i$, $0.33+7i$ and $1.2+14i$. These numerical checks concern individual modes. The full contour remains unevaluated.

    python -B ZetaLean/check_completion_correction.py
