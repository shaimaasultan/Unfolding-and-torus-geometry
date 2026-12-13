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

This last differential interpretation follows by taking differences at a fixed point. Integrating this limit requires additional control, for example continuous derivatives and nonvanishing on a neighborhood of the cell. The Lean results use the finite-step identity directly.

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
