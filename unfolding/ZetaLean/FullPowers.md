# Complete prime powers and the projected energy test

[Lean source](FullPowers.lean) · [Numerical test](check_full_powers.py) · [Proof checklist](LEAN_CHECKLIST.md) · [Prime-only comparison](PrimeError.md)

**Result.** The restored distribution obeys the same reciprocal and three-scale identities. Restoring all powers removes the specific prime-square subtraction pole. It does not imply a bound on each projected cell. The remaining estimate must use the arithmetic of the actual distribution.

## 1. Restore the measure once

For $0<a<\pi$ take $d=1/(4a)$ from the existing half-angle calibration. Keep $K_d(u)=(d-|u|)_+/d^2$. The project already defines the von Mangoldt weight as the logarithm of the least prime factor on prime powers and zero elsewhere. Thus
$$
S_d(t)=\sum_{p,k\ge1}\frac{\log p}{p^{k/2}} K_d(t-k\log p),
\quad D_d(t)=W_d(1/2)e^{t/2}-S_d(t),
\quad W_d(s)=\left(\frac{\sinh(ds/2)}{ds/2}\right)^2,
$$
where $p$ runs over primes and $W_d(0)=1$. In Lean these are massAt, discrepancy and weight. Theorems restore and split_error add higherPowers exactly once. In particular the weight at 8 is $\log 2$. All calculations use the full prime powers on each window, with the same measure in the parent and the four fine cells.

Set $c_d=\cosh^2(d/4)$. Theorem density_cancel establishes
$$
R_d=4(S_{2d}-c_d S_d)=4(c_dD_d-D_{2d}).
$$
The identity $W_{2d}(1/2)=c_d W_d(1/2)$ cancels the growing density. Theorem residual_restore gives the exact change from the earlier prime-only residual.

## 2. What happens to the square pole

Let $L(w)=-\zeta'(w)/\zeta(w)$. Logarithmically differentiating the [Euler product](https://dlmf.nist.gov/27.4.E3) gives $L(w)=\sum_{p,k\ge1}(\log p)p^{-kw}$ for $\operatorname{Re}w>1$. At $w=1/2+s$ the prime-only expression subtracts $L(1+2s)$ and the odd powers of order at least three. The even-power term has principal part $1/(2s)$, and the odd tail is holomorphic near zero. Reinstating all powers leaves precisely $L(1/2+s)$.

The [alternating series for zeta](https://dlmf.nist.gov/25.2.E3) shows $\zeta(1/2)\ne0$ because the alternating numerator is positive by pairing consecutive terms and $1-\sqrt2\ne0$. Consequently $sL(1/2+s)\to0$. Theorem full_log_regular formalizes this last step given nonvanishing. The Euler product differentiation, alternating-series argument and identification with the continued transform are written mathematics here.

For the full endpoint gap the continued expression is
$$
(e^{4ds}-e^{-2d})(e^{d/2}-e^{ds}) W_d(s)L(1/2+s).
$$
The formula follows first in $\operatorname{Re}s>1/2$ by translating the triangle integral. Regularity at zero removes the prior residue argument for a positive lower bound. It does not prove that the original Laplace integral converges at zero or that the gap tends to zero.

## 3. The same reciprocal fold and projection

Write $V_d(t)=e^{d/2}S_d(t)-S_d(t+d)$, $b=e^{-d/2}$ and $q=b^4$. Theorems edge_discrepancy and reciprocal give
$$
V_d(t)=D_d(t+d)-e^{d/2}D_d(t),\qquad
R_d(t)=b V_d(t-d)-V_d(t).
$$
Theorem weighted telescopes the four reciprocal weights exactly. The original unweighted block is $Q_d=\tfrac14\sum_{j=0}^3 R_d(t+jd)$. Theorem unweighted splits it into
$$
X_{\rm in}=\tfrac14(qV_{-1}-V_3),\qquad
Y_{\rm in}=\tfrac14[(b-q)V_{-1}+(b-1)(V_0+V_1+V_2)].
$$
Here $V_j=V_d(t+jd)$. Theorems five_step and compose prove the full version of the [two successive refinement steps](PrimeError.md#exact-composition-before-integration). They use the existing operators, with no new overall scale.

Apply the two operators to each input before projection onto the parent window of length $8d$. Write the two resulting coefficient vectors as $X,Y$ and $P(Z)=\sum_{k=-1}^1|Z_k|^2$. Theorem projected identifies the parent coefficients with $X+Y$. The budget $B_n$ averages the corresponding three-mode energies of $R_d$ on the four fine cells of length $2d$.

Theorem exact_test reduces nonincrease to
$$
P(X)+P(Y)+2\operatorname{Re}\sum_{k=-1}^1 X_k\overline{Y_k}\le B_n.
$$
Theorem sufficient gives eventual nonincrease **if** $2(P(X)+P(Y))\le B_n$ eventually. Neither numerical tests nor the disappearance of a single pole prove this premise. Strict uniform contraction would require a fixed factor below one.

## 4. Why the geometry needs arithmetic input

There is a smooth counterexample to a proof using only the normalization and convolution identities. This is a comparison measure, not a counterexample for von Mangoldt weights. For $x\ge1$ use the positive density
$$
1+\tfrac12 x^{-1/2}\cos(\omega\log x),\qquad \omega d=\pi/16.
$$
On sufficiently late cells every kernel lies above 1. The same change to log coordinates gives the original continuous main term and an oscillatory error $\tfrac12 W_d(i\omega)\cos(\omega t)$, with no constant error. The residual amplitude is nonzero since $W_d(i\omega)>0$ and $W_{2d}(i\omega)/W_d(i\omega)=\cos^2(\omega d/2)<c_d$.

For a shift eigenmode the gain is $g_d(c)=(1+c)(2\cosh(d/2)+2c)/2$, with $c=\cos(\omega d)$. Theorem slow_mode_growth verifies growth for two positive successive cosines. In this example both exceed $1/2$, so each gain exceeds $9/4$. For every sufficiently large parent index divisible by four the parent phase starts at a multiple of $2\pi$ and traverses $\pi/2$. Its normalized mean is $2/\pi$ times its amplitude. The parent mean power alone exceeds the original squared amplitude since $(2/\pi)(9/4)^2>1$. Each fine three-mode energy is bounded by that original squared amplitude by Bessel's inequality. Thus the same geometry permits increases infinitely often even with zero constant error. This last example is analytical, with its gain inequality checked in Lean.

## 5. Actual prime-power comparison

Run python check_full_powers.py with NumPy. It sieves through $\lceil e^{99d}\rceil$, including the support required by all displacements, and checks selected prime powers explicitly. One calculation integrates each triangle analytically via positive-part linear functions. The other uses piecewise quadrature on the outgoing signal and then the folded endpoint and interior operators. The script compares the complex coefficients for modes 0 and 1. Negative mode 1 is the conjugate because the signal is real.

| Parent | Full parent power | Full fine average | Sufficient upper bound | Bound / average |
|---|---:|---:|---:|---:|
| 1 | 0.01123004 | 10.02548900 | 0.01650293 | 0.00164610 |
| 2 | 0.00035686 | 15.49832325 | 0.00057452 | 0.00003707 |
| 7 | 0.00108839 | 15.95969704 | 0.00177107 | 0.00011097 |
| 10 | 0.00094424 | 13.30613068 | 0.00155799 | 0.00011709 |

All ten cells at $d=1/(2\pi)$ satisfied the sufficient estimate in floating point. The maximum ratio was about **0.165%** versus **3.32%** for the matching prime-only test. Both numerator and denominator change. This sample does not determine the asymptotic rate.

## 6. Path to the growth criterion

With the project's explicit ContourData hypothesis, edge_subexp_iff proves that subexponential translated mean square of the full outgoing signal is equivalent to RH. Its proof uses the same nonzero spectral coefficients as the earlier single-function test. The all-power route no longer needs the separate bound on higherPowers. The remaining tasks are to supply the contour inputs, establish arithmetic control for all sufficiently large windows and link any projected comparison to the fixed-width full energy. The three-mode test is not itself an RH equivalence.
