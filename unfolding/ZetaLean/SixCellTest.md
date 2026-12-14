# Weighted cancellation on the 2, 3 and 6 grids

**Result.** The spatial cancellation survives all three subdivisions. A cosine weight at frequency 6 makes each first-cell integral strictly negative. The normalized Fourier response of the odd derivative also fails the consecutive-level test. This is an exact counterexample to inferring either kind of weighted cancellation from the signed spatial construction alone.

## The half-angle and the window

Use $a=\pi/2$, the common order $L=6$ and the constant taper $G=1$. The half-angle is $\pi/4$, so $\cot(a/2)=1$ and $\Gamma(a)=2$. The phase is $u=2ax-a$ with $-\pi/2\le u\le\pi/2$. The first positive level-2 node is exactly the boundary $x=1$. All endpoint evaluations use the continued product. We make no evaluation of a singular cotangent there. Frequency 6 and the probe values below are independent of the height 2.

The [signed normalization](SignedCells.md) has $B(u)=\cos u$ here. Its primitive and product are

$$
J(u)=\cos^2u\,\frac{\sin 6u}{6},\qquad
K(u)=-\frac12 J'(u)=P(u)+Q(u),
$$

$$
P=-\tfrac12\cos^2u\cos6u,\qquad Q=\tfrac16\cos u\sin u\sin6u.
$$

Lean proves `six_normalized` for $0<x<1$ using the existing `signedN` and `normalized2`. This tests one permitted normalization. It does not assume that the paper forces this choice of taper.

## Three different tests

### 1. Unweighted cells

For $m=2,3,6$, the endpoints $u=i\pi/m$ are zeros of $J$. Thus every complete cell has zero integral of $K$. On the first cell let $p_m=\int_0^{\pi/m}P$ and $q_m=\int_0^{\pi/m}Q$. Lean evaluates the carrier primitive as

$$
\int_0^b P(u)\,du=-\frac{\sin4b}{32}-\frac{\sin6b}{24}-\frac{\sin8b}{64}.
$$

| Level $m$ | $p_m$ | $q_m$ | $\int_0^{\pi/m}K(u)\cos(6u)\,du$ approximately |
|---:|---:|---:|---:|
| 2 | 0 | 0 | −0.196349540849362 |
| 3 | $\sqrt3/128$ | $-\sqrt3/128$ | −0.186572755571431 |
| 6 | $-\sqrt3/128$ | $\sqrt3/128$ | −0.121122908621644 |

The level-2 row is zero in both columns. No scalar weights on those two integrals can determine compatibility there. This differs from weighting the integrands inside the integral, as the last column shows.

### 2. Weighting inside the cell

For any $J=W\sin(6u)/6$, $K=-J'/2$ and $J(b)=0$, integration by parts gives

$$
\operatorname{Re}\int_0^b K(u)e^{-6iu}\,du
= -\frac12\int_0^b W(u)\sin^2(6u)\,du.
$$

All three cells include $u=\pi/12$, where the sine square is one. With continuous $W\ge0$ and $W(\pi/12)>0$ the integral is strictly negative. The Lean result `six_weighted_cell` assumes continuous $K$ and the stated derivative relation. The specialization `six_weighted_236` covers the three cells for $W=\cos^2u$. A taper may change this conclusion if the hypotheses fail. In particular, the sign that matters here is the sign of $W$, even when the normalized product $K$ changes sign.

### 3. Weighting the two cell totals after transformation

Following the [odd derivative prescription](PhaseDerivative.md), measure the full-window signal

$$
H(t)=-\operatorname{Im}\int_{-\pi/2}^{\pi/2} K'(u)e^{-itu}\,du.
$$

The derivative is odd, so the real part of this transform is zero. The finite harmonic expansion is exact,

$$
K=-\frac{\cos4u}{12}-\frac{\cos6u}{4}-\frac{\cos8u}{6},
\qquad K'=\frac{\sin4u}{3}+\frac32\sin6u+\frac43\sin8u.
$$

Orthogonality on this window gives the following values at even frequencies. No zeta values enter.

| $t$ | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| $H(t)$ | 0 | $\pi/6$ | $3\pi/4$ | $2\pi/3$ | 0 | 0 |
| $F(t)=H(t)/H(6)$ | 0 | $2/9$ | 1 | $8/9$ | 0 | 0 |

The [successive compatibility condition](SuccessiveCompatibility.md) uses $B_mF(z)=F(z/m)^m$. Choose $z=24$ so levels $2,3,4,6$ probe the even frequencies $12,8,6,4$. Level 4 appears because it is the successor to the nonzero level-3 row. Then

$$
B_2=0,\quad B_3=(8/9)^3,\quad B_4=1,\quad B_6=(2/9)^6.
$$

The actual level-3 transfer defect is

$$
p_3 B_3+q_3 B_4=\frac{\sqrt3}{128}\left[(8/9)^3-1\right]
\approx-0.0040279387993232\ne0.
$$

This failure is formalized in `six_actual_row`. There is no claim that $F$ is the only possible spectral observable. To test whether the failure is just due to $F(0)=0$, also use $A(t)=F(6+t)$, so $A(0)=1$. At $z=12$ we have $B_3 A=0$ and $B_6 A=(8/9)^6>0$. Consequently the chain of adjacent agreements from 3 to 6 cannot hold. These calculations use the exact integral before forming the powers.

## Where composition holds and where scaling fails

The pointwise phase satisfies $(e^{-i(t/m)u})^m=e^{-itu}$ for every positive $m$. Lean proves this in `six_phase_fixed`. Taking a power of an integrated response mixes different integration points. Pointwise agreement therefore does not guarantee agreement of the fold totals.

For the direct frequency substitution $E_k(t)=F(kt)$, the proposed quadratic scaling would require $E_4(1)=E_2(4)$, whereas the values are $2/9$ and $8/9$. Even with $E_k(t)=A(kt)$ the comparison $E_2(1)=E_1(4)$ fails with $8/9$ versus 0. The theorem `six_mode_failure` proves these specific obstructions. A Fourier frequency and a heat evolution time have different definitions. This computation rules out identifying them by the two substitutions above. It leaves the conditional heat theorem intact.

The direct phase test suggests a different operation to investigate. Compose multipliers at the same spatial point before integration, or evolve the mode coefficients by a separately justified operator. Either proposal still needs a proof connecting its output to the desired spectral expression. An individual lattice-frequency defect says nothing by itself about collective cancellation at zeta zeros or the location of off-line zeros.

## Verification

The [Lean source](ZetaLean.lean) includes the exact identities and inequalities above. Run the [independent quadrature check](check_six_cells.py) with Python and mpmath. It computes the spatial columns separately and differentiates the primitive twice for the spectral check at 60-digit precision. The numbers in the final column of the first table are numerical. Their strict sign is proved in Lean.
