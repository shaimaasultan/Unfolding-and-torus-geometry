# The offset average and the complete remainder

**Finding.** The phase measurement is a ratio. Adding the remainder changes the numerator and the reference amplitude together. Even a constant, hence even, remainder can cancel a nonzero average of the signal it accompanies. For a real total signal there is an exact target for the correction. Neither the parity assumption nor that target by itself proves individual zero alignment.

## 1. Inputs and scope

Use the decomposition on pp. 22 and 27 of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*, equations (5.3)–(5.4), (4.8)–(4.9) and Theorem 5,

$$
A=Z+E,\qquad E=\eta_a=T_a+P_a+R_a.
$$

Here $Z$ denotes the whole zero sum. The symbol $E$ keeps the remainder separate from the Dirichlet eta function. Proposition 1 on p. 27 describes an even remainder, while Theorem 5 on the same page permits mixed parity. The calculation below uses neither parity claim. The transformation $x\mapsto -x-1$ on p. 30 also differs from $x\mapsto1-x$.

The algebra treats the decomposition as an input. It does not justify the contour shift or identify the proposed terms as actual residues. In particular, p. 26 attributes endpoint poles to $\xi'/\xi$. For the entire xi used in this project, `xi_endpoint_regular` proves $\xi(0)=\xi(1)=1/2$ and regularity of its logarithmic derivative at both endpoints. A singular spectral kernel can introduce its own poles. The [endpoint calculation](EndpointResidues.md) explains this distinction. Replacing $\xi$ by the meromorphic completion $\Lambda$ changes the logarithmic derivative, as detailed in [CompletionCorrection.md](CompletionCorrection.md). The assertions about a real total below require that hypothesis separately from the decomposition.

## 2. Exact interaction at a finite refinement

Use the [translated measurement](IndependentNormalization.md#8-translated-lattice-and-simultaneous-offsets). Fix $a>0$, cell $n$, refinement $m\ge1$, $x=(n+r)/(2a)$ and $h=1/(2am)$. Define

$$
L_m[F](x)=m\,\Im\left(e^{-ih/2}\frac{F(x+h)}{F(x)}\right),\qquad
B_m[F]=\int_0^1 L_m[F](x_{n,r})\,dr.
$$

For $A(x)Z(x)\ne0$ subtract the two ratios before integrating,

$$
\begin{aligned}
L_m[A](x)-L_m[Z](x)&=\Delta_m(E;x),\\
\Delta_m(U;x)&=m\,\Im\left[
e^{-ih/2}\frac{U(x+h)Z(x)-Z(x+h)U(x)}{A(x)Z(x)}
\right].
\end{aligned}
$$

For fixed $A,Z$ the map in $U$ is real-linear. In particular,

$$
B_m[A]-B_m[Z]
=\int_0^1\bigl(\Delta_m(T_a;x)+\Delta_m(P_a;x)+\Delta_m(R_a;x)\bigr)\,dr.
$$

All three terms use the **same full denominator**. One cannot substitute independently normalized averages of the three parts. The integral identity requires integrability and nonzero reference values throughout the cell. Continuity and nonvanishing on the closed cell suffice for continuous signals defined on the real line. No exchange of an infinite zero sum with a limit or integral is used.

A remainder $E=cZ$ contributes zero wherever the ratios are defined. A constant $E=c$ instead gives a numerator $c[Z(x)-Z(x+h)]$, which generally survives. For differentiable signals the pointwise first-order expression is

$$
\lim_{m\to\infty}\Delta_m(E;x)=
\frac1{2a}\Im\left(\frac{E'Z-Z'E}{AZ}\right)
=\frac1{2a}\Im\left(\frac{A'}A-\frac{Z'}Z\right).
$$

Section 7 proves the integrated derivative formula in Lean for continuously differentiable signals with nonvanishing reference values on the cell.

## 3. A zero total test can hide a nonzero component

Let $Z(x)=e^{ix}$, $E(x)=1$. Then $A(x)=2\cos(x/2)e^{ix/2}$. The centered forward product of $A$ is real for every step. On a cell such as $a=\pi/2,n=0$, $A$ has no zeros, so its local average is unambiguously zero. Meanwhile $B_m[Z]\to1/(4a)$. This example disproves an inference from evenness and cancellation of the full measurement alone. It is a model using the constant slot of $P_a$, with no claim that the frequency is a zeta zero or that these are the paper's actual coefficients.

## 4. Target on cells without zeros

For real continuous $A$, the finite measurement is

$$
L_m[A](x)=-m\sin(h/2)\frac{A(x+h)}{A(x)}.
$$

When $A$ never vanishes on the closed cell, the ratio approaches 1 uniformly, so $B_m[A]\to-1/(4a)$. For a continuous zero sum $Z$ also nonvanishing on the cell, `complete_offset_criterion` proves

$$
\boxed{B_m[Z]\to0\quad\Longleftrightarrow\quad
\int_0^1\Delta_m(T_a+P_a+R_a;x_{n,r})\,dr\to-\frac1{4a}.}
$$

Thus a vanishing correction would give the wrong limit in this setting. If one isolates only $M=b e^{i\rho x}$ instead of $Z$, the complement becomes $A-M=E+(Z-M)$. For $b\ne0$, `real_mode_correction` gives the limit $-\Re\rho/(2a)$ for this larger correction. The difference between $E$ and $A-M$ is essential. A result about the entire zero sum cannot be applied to each zero without separating the other modes.

## 5. Handling zeros in the reference sample

For a real signal with a simple zero $x_0$ the ratio $A(x+h)/A(x)$ can have a nonintegrable singularity if $A(x_0+h)\ne0$. Lean's totalized division at zero does not repair this. The local theorems above explicitly require nonzero samples. No principal value is assumed.

A second measurement integrates before dividing. Define

$$
W[F]=\int_0^1|F(x)|^2\,dr,\quad
C_m[F]=\int_0^1 m\,\Im(e^{-ih/2}F(x+h)\overline{F(x)})\,dr.
$$

For continuous real $F$, `real_cell_response` proves $C_m[F]\to-W[F]/(4a)$ without a nonvanishing assumption. This follows by continuity of the integrated product $F(x+h)F(x)$ at $h=0$. If $W[F]>0$, divide by the single cell energy to obtain $-1/(4a)$. For an isolated nonzero exponential mode, `mode_energy_ratio` gives the original normalized measurement exactly at each step, with limit $(\Re\rho-1/2)/(2a)$. For a general sum this energy-weighted average differs from the unweighted local average.

The numerator for $A=Z+E$ contains the two separate contributions and the mixed term

$$
m\,\Im\left(e^{-ih/2}
[Z(x+h)\overline{E(x)}+E(x+h)\overline{Z(x)}]\right).
$$

`complete_response_split` verifies this expansion under the integral. The energy denominator also contains $2\Re(Z\bar E)$. These mixed terms remain relevant where the individual ratios cannot be used.

For the [signed level-six input](SixCellTest.md), $a=\pi/2$. Its signs at the endpoints of each bracket below are opposite by the explicit trigonometric formula. These brackets lie inside the three whole lattice cells in the window. The [numerical check](check_remainder_offsets.py) gives one root per bracket and the energy ratios at $m=10^9$.

| Cell | Bracket in $x$ | Approximate root | $C_m/W$ |
|---:|---|---:|---:|
| 0 | $[1/6,5/18]$ | 0.2655702551 | −0.1591549437 |
| 1 | $[1/3,1/2]$ | 0.4211297183 | −0.1591549431 |
| 2 | $[2/3,5/6]$ | 0.7344297449 | −0.1591549428 |

The limit is $-1/(2\pi)$. The test uses the continued signed profile on the real line. The root computations are numerical, separate from the Lean limit proof.

## 6. Reproduction and remaining question

Run `python -B ZetaLean/check_remainder_offsets.py` with mpmath. The script also tests the three contributions separately using illustrative harmonic coefficients and a smooth tail. They are test functions, not fitted zeta data. See [ZetaLean.lean](ZetaLean.lean) for `remainder_offset_identity`, `remainder_three_parts`, `constant_remainder_example` and the limit results above.

To use the full explicit formula, first establish the correct spectral kernel and residue terms for the chosen completion. Then estimate the mixed terms with the actual coefficients, including the other zero modes when testing one zero. The offset identities alone do not establish RH.

## 7. Theorem 5 and the sign of the combined correction

**The parity conditions alone do not give the proposed constant.** The limit changes sign between reflected cells. A cell centered at $1/2$ therefore has zero limiting correction when the local ratios are regular there. For two real continuous nonvanishing signals the correction tends to zero on every cell, even without parity.

### Which assumptions enter?

On pp. 27–28 the paper's Theorem 5 includes the critical-line assertion among its claimed equivalences. To test the argument independently of RH we use only the following spatial conditions, with the midpoint projection written on p. 28:

$$
A=Z+E,\quad E=T_a+P_a+R_a,\quad
A(1-x)=A(x),\qquad \frac{E(x)-E(1-x)}{2}=0.
$$

Subtracting shows that $Z(1-x)=Z(x)$. The Lean statements `oddPart5_zero_iff` and `parity_sum5` verify this. These assumptions are on the full signal and the sum of the three remainder terms. They do not impose this parity on every summand. The companion under $x\mapsto -x-1$ on p. 30 concerns a different reflection. Applying the argument to that companion would require an additional relation.

### A height-independent reflection law

Take $a>0$ and allow a real cell start $u$, with $x_u(r)=(u+r)/(2a)$ and $0\le r\le1$. For integer $u=n$ this is precisely the earlier offset average. Define

$$
C_m(u)=\int_0^1\Delta_m(E;x_u(r))\,dr.
$$

Assume $A$ is continuous, $Z,E$ are continuously differentiable on the real line and $A,Z$ are nonzero throughout this closed cell. The theorem `shiftedMean5_limit` proves

$$
C(u)=\lim_{m\to\infty} C_m(u)
=\int_0^1 g(x_u(r))\,dr,\quad
g(x)=\frac1{2a}\Im\frac{E'(x)Z(x)-Z'(x)E(x)}{A(x)Z(x)}.
$$

Lean obtains a continuous extension of each difference quotient using $\int_0^1 F'(x+th)\,dt$. This justifies passing to the limit under the finite offset integral without assuming convergence of any differentiated series of zeros.

Differentiating the midpoint identities gives $E'(1-x)=-E'(x)$ and $Z'(1-x)=-Z'(x)$. The numerator of $g$ changes sign and its denominator stays fixed. The mirrored cell starts at $v=2a-1-u$ because $x_v(1-r)=1-x_u(r)$. Thus

$$
\boxed{C(2a-1-u)=-C(u)},\qquad
\boxed{C(a-1/2)=0}.
$$

See `correctionSlope5_odd`, `mirror_cells5`, `parity_pair_limit` and `parity_centered_limit` in [Lean](ZetaLean.lean). The two measurements use the same positive refinement step. The sign law holds in the limit. Finite-step values need not be opposite.

Since $-1/(4a)\ne0$, `parity_excludes_common_target` rules out this value on both members of a reflected pair under these assumptions. For $2a=\pi$ the mirror of integer cell $n$ starts at $\pi-1-n$, generally a shifted cell. The reflection proof alone does not rule out a prescribed value on one particular unpaired integer cell. A separate example below tests that stronger inference.

### Real signals and an explicit counterexample

If $A,Z$ are real and continuous and both are nonzero on a closed cell, `real_correction_zero` gives

$$
C(n)=\lim_m\big(B_m[A]-B_m[Z]\big)
=-1/(4a)-(-1/(4a))=0.
$$

This applies if $A$ and all three remainder terms are real and continuous with the required nonvanishing of $A$ and $Z=A-E$. Real-valuedness does not follow from evenness for complex functions.

For an explicit test of the spatial assumptions, `parity_slots_probe` takes

$$
T_a(x)=\cos(2ax),\quad P_a(x)=1/2,\quad R_a(x)=-\cos(2ax),
\qquad Z(x)=-1,\qquad A(x)=-1/2.
$$

The combined remainder is $1/2$, its odd projection vanishes, and the total is calibrated at every lattice node. All three slots are nonzero functions. The interaction determinant vanishes identically, for every cell and refinement and every $a>0$. This counterexample addresses only the parity, calibration and lattice inference. It does not realize a zeta zero sum or the contour-defined tail, or claim that these model coefficients come from the paper's kernel.

If signals have zeros inside a cell, apply neither the local reflection result nor the local real-signal result there without further analysis. For the separate energy-normalized comparison in §5, `real_energy_difference5` gives zero limiting difference for continuous real signals with nonzero cell energies. This does not assign a value to a singular local ratio.

### Numerical test at the half-angle calibration

The [numerical script](check_remainder_offsets.py) tests a nonconstant real model and a complex model at $a=\pi/2$. Both take $A=-1/2$, $T=\cos(2ax)/6$, $P=1/8$, and $R=A-Z-T-P$. The real model has $Z=-1+\cos(2\pi x)/5$. For the complex model choose

$$
Z(x)=-\exp(i\lambda\cos(2\pi x)),\quad
\lambda=\frac{-1/(4a)}{1-\cos(\pi/a)}.
$$

The coefficient is deliberately chosen to hit the target on cell zero. The integrated slope there equals $\lambda(1-\cos(\pi/a))$. This illustrates the freedom left by parity. It supplies no independent derivation of the target.

| Model and subdivisions | First cell $u=0$ | Center $u=a-1/2$ | Mirror $u=2a-1$ |
|---|---:|---:|---:|
| Real, $10^{10}$ | $4.82\cdot10^{-12}$ | $-4.57\cdot10^{-22}$ | $-4.82\cdot10^{-12}$ |
| Complex, $6$ | −0.17308038 | 0.03118469 | 0.13921846 |
| Complex, $10^{10}$ | −0.15915494 | $1.89\cdot10^{-11}$ | 0.15915494 |

### What the actual explicit formula would need

On a regular cell, $C(u)$ is the continuous change of argument of $A/Z$ from the left endpoint to the right endpoint. This follows from $g=(2a)^{-1}\Im(A'/A-Z'/Z)$ and $dr=2a\,dx$. The phase must be followed continuously to account for winding. This interpretation is a written consequence of the integral formula. Parity relates the changes on two cells but does not fix the phase change on one of them. A proof for a specific cell would need independent arithmetic information fixing that phase change, together with justification of the decomposition and regularity there. Even then, the conclusion concerns the full sum $Z$, not each individual zero.

## 8. Gamma calibration, integer cycles and the minus pi term

**Result.** The signed midpoint value in the screenshot equals the imaginary part of the first full resonance at $a=\pi/2$. The normalized cycle statistic gives exactly $-1/(4a)$. Fixing the height calibration, the cycle equations and midpoint parity still leaves the relative phase of $A/Z$ undetermined.

### The signed midpoint value and the critical line

Use $\Gamma_E$ for Euler's Gamma function and $\Gamma(a)=\cot^2(a/2)+\cot(a/2)$ for the lattice height. Write $K_\pi(s)=\cot(\pi s)\cot(\pi(1-s))$. The [reflection calculation](EndpointResidues.md) gives the exact relation

$$
K_\pi(s)=1-\left(\frac{\Gamma_E(s)\Gamma_E(1-s)}{\pi}\right)^2.
$$

At $s=1/2$, $K_\pi=0$, so $K_\pi-\pi=-\pi$ **before** taking the magnitude. The magnitude is $\pi$. The screenshot's equality at the midpoint does not extend up the critical line. Set $s=1/2+it$ and $u=1/\cosh(\pi t)$. Then

$$
|\Gamma_E(s)\Gamma_E(1-s)|=\pi u,\qquad
|K_\pi(s)-\pi|=\pi-1+u^2.
$$

The second magnitude exceeds the first by $(1-u)(\pi-1-u)>0$ whenever $t\ne0$. See `screenshot_midpoint5` and `screenshot_strict5` in [Lean](ZetaLean.lean). For example, $\Gamma(\pi/2)=2$, but at $s=1/2+2i$ the magnitudes are about $0.01173345$ and $2.14160660$. The equality at the real midpoint alone cannot identify nontrivial zero heights.

### An exact cycle normalization

The [integer cycle calculation](IntegerPiCycles.md) uses the derivative transform at frequency $2L$. When $L>0$, $a>0$ and $La=n\pi$,

$$
W_L(a)=-in\pi=-iLa,\qquad
\frac{\Im W_L(a)}{2aL}=-\frac12,\qquad
\boxed{\frac{\Im W_L(a)}{2aL}\frac1{2a}=-\frac1{4a}.}
$$

Here the first normalization divides by the window length $2a$ and the amplitude parameter $L$. The last factor is the spacing of adjacent lattice points. This is the mean of the negative squared sine over a complete cycle multiplied by the spacing. It is a statistic of the resonance, independent of the zero heights. See `calibrated_resonance_scale5`.

At $a=\pi/2$, taking $L=2$ gives the exact signed match proved by `midpoint_resonance_match5`,

$$
\Im W_2(\pi/2)=-\pi=K_\pi(1/2)-\pi.
$$

The resonance weight itself is $-i\pi$. The first consecutive-product order $L=m(m+1)$ with $m=2$ instead gives $L=6$ and $-3i\pi$. Both yield $-1/(2\pi)$ after the two scalings. The phase of a complex number, its imaginary part and its magnitude are different measurements. In particular, multiplying an entire signal by a constant phase does not change its phase increment.

### What the cycle does and does not fix

By §4 the same $-1/(4a)$ is already the forward average limit for a real nonvanishing total $A$. The desired correction is the **difference** between this limit and the forward average of $Z$. The resonance calculation alone supplies no identity that sets the latter average to zero.

To test uniqueness, fix $a=\pi/2$ so the lattice height is 2 and every $L=2n$ gives $La=n\pi$. Keep $A=-1/2$ and for any real $q$ put

$$
Z_q(x)=\exp(iq\cos(2\pi x)),\qquad E_q=A-Z_q.
$$

These smooth nonvanishing $Z_q$ have unit magnitude and period one. The total, $Z_q$ and $E_q$ are symmetric under $x\mapsto1-x$. The same three slots as in §7 can be used by setting $T=\cos(2ax)/6$, $P=1/8$ and $R=E_q-T-P$. Changing $q$ leaves the lattice, height and resonance data unchanged. The phase of $A/Z_q$ has continuous representative $\pi-q\cos(2\pi x)$. The first cell runs from 0 to $1/\pi$, giving

$$
C_q(0)=q(1-\cos 2).
$$

Lean proves the limit from the integrated correction formula in `modelMean5_limit`. Because $1-\cos 2>0$, `same_gamma_any_phase5` proves that every real correction is possible under these independent constraints. The mirror has the opposite sign by §7. The model is a test of the stated calibration and symmetry constraints. It does not realize the arithmetic zeta sum or its contour tail.

The [numerical check](check_remainder_offsets.py) tests $q=0,1,-1$ and a coefficient chosen to attain the proposed target. Their corrections are $0$, $1.41614684$, $-1.41614684$ and $-0.15915494$. The last value requires $q=-1/[2\pi(1-\cos 2)]$ within this family. Imposing it would encode the desired answer.

For the actual spectrum the missing result is an independent identity between the continuous phase increment of $A/Z$ and the normalized cycle statistic. A modulus identity cannot by itself measure that signed increment or its winding. The local ratio also requires nonvanishing on the cell, as discussed in §5.
