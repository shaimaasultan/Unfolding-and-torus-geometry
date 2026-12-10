# Folding conditions for Riemann-zeta zeros on x = 1/2

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** CC BY 4.0 (text), MIT (code).
**Builds on:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry. Also: S. S. Soltan, *Unfolding Technique for a Manifold in complex plane* (manuscript).

---

## 0. Summary

In the model, Section 17.3, the zeros of the elliptic map Y = ℘′(ζ) land on
**x = Re Y = 0**. They are forced there by two folds: the odd fold ζ → −ζ and the
conjugation fold of the real lattice. Their zeros are the fixed points of the fold.

The zeta function has **the same two folds**: s → 1 − s, from the functional equation, and
s → s̄, from its real coefficients. Their combined fold s → 1 − s̄ fixes exactly the line
**x = 1/2**. Unfolding by the model's own logarithmic phase turns ζ on that line into a
real function Z(t). Its zeros are the **x = 0 crossings** of the unfolded curve, the
analogue of the teal contour Re Y = 0.

The question becomes: *when is every zero a fixed point of the fold?* The folding method
gives one exact answer, plus one local test and two levels of explanation:

| | Condition | Status |
|---|---|---|
| **Main (counting)** | N₀(T) = N(T) for every T: the number of x = 0 crossings of the unfolded line equals the total winding count θ(T)/π + 1 + S(T) | equivalent to all zeros up to T lying on x = 1/2; **verified to T = 1000** |
| **Fold well** | for every t, σ ↦ \|ξ(σ+it)\| has its single minimum on the fold, i.e. Re ξ′/ξ > 0 for σ > 1/2 | equivalent to RH (Lagarias 1999; Sondow–Dumitrescu 2010); checked on a grid |
| **Fold curvature** | κ(t) = ∂²ₓ log\|ξ\| at x = 1/2 is > 0 (Laguerre inequality) | necessary; checked to T = 1000 |
| Level-1 fold | ζ ≈ 1 + χ(s): \|χ\| = 1 only on x = 1/2 (for t > 6.2898) | exact; explains why zeros start on the line |
| Level-N fold | radius balance \|direct chain\| = \|folded chain\| only on x = 1/2 | sufficient (approximate); holds at most heights |

A counterexample with the same two folds has zeros off x = 1/2. So the folds alone do
**not** force the zeros onto the line. What forces them is the counting / single-well
condition. This work does **not** prove the Riemann hypothesis. It turns "zeros on
x = 1/2" into a condition written in the folding language, shows that the condition is
exactly right, and checks it numerically up to a stated height.

---

## 1. The model's x = 0 mechanism (Section 17.3)

On the torus with τ = i·2^(−1/4), Y = ℘′(ζ):

1. **Odd fold:** ℘′(−ζ) = −℘′(ζ). A half-period ω satisfies −ω ≡ ω (mod Λ), so
   ℘′(ω) = −℘′(ω) = 0. The fixed points of the fold are forced zeros.
2. **Conjugation fold:** the lattice is real, so Y is real on the fixed circle b = 0. A zero
   there is a sign change of a real function, on the line Re Y = x = 0.
3. **Counting closes the argument:** ℘′ has one pole of order 3, so it has exactly 3 zeros.
   There are 3 half-periods, so **all** zeros are fold fixed points.

Recomputed here (`check_elliptic_x0`): |℘′| < 3·10⁻³⁹ at 1/2, τ/2 and (1+τ)/2. Im Y = 0 on
the fixed circle. Y changes sign exactly once on it, between a = 0.5 and 0.525 (a 1/40 grid), at the half-period.

## 2. The same folds for ζ: the dictionary

| model (Soltan) | zeta |
|---|---|
| column A, phase q = A·h, factor exp(−iq) | A_n = ln n, phase q_n = t·ln n, factor n^(−it) |
| radius ρ (attenuation) | ρ_n = exp(−x·A_n) = n^(−x), with s = x + it |
| log phase h(S) = S ln S / π | Riemann–Siegel θ(t) |
| fold ζ → −ζ | fold s → 1−s: ξ(1−s) = ξ(s) |
| conjugation (real lattice) | s → s̄: ξ(s̄) = conj ξ(s) |
| fixed circle, Y real | fixed line x = 1/2, ξ real |
| zero at Re Y = 0 | zero = 0-crossing of Z(t) = e^(iθ(t)) ζ(1/2+it) |
| synchronisation points (manuscript S ≈ 2π, 4π, …) | Gram points θ(gₙ) = nπ |

**Folding circles.** For x > 1, ζ(x+it) = Σ n^(−x) e^(−i t ln n). This is the model's
moving circle with column A_n = ln n, phase q = A_n·t and radius e^(−x·A_n). The
x-coordinate the question is about is the **radial attenuation** of the folding circles.

**The logarithmic phase is the model's h(S).** Exactly,

  θ(t) = π²·e·h(t / 2πe) − π/8 + 1/(48t) + O(t⁻³),  h(S) = S ln S / π.

Checked: (θ − π²e·h − (−π/8))·48t = 1.0000000657 at t = 1000. Gram points satisfy
π·e·h(Sₙ) = n + 1/8. The model's folding phase is the zeta function's own unfolding phase.

**Unfolding.** ζ(1/2+it) = e^(−iθ(t)) Z(t), where Z(t) is real. This is the model's form
exp(−iq)·ρ: a clockwise phase times a signed radius. Removing the phase puts the whole
critical line on the real axis. Checked: |Im e^(iθ)ζ(1/2+it)| < 10⁻²³ on 150 points.

**Fold equation.** ζ(s) = χ(s) ζ(1−s), with |ζ(s) − χ(s)ζ(1−s)| = 5·10⁻²⁵ at s = 0.3+40i.

## 3. Level-1 fold: why zeros start on x = 1/2

Keep one circle on each side of the fold: ζ(s) ≈ 1 + χ(s). A zero needs χ(s) = −1. That is
**radius** |χ| = 1 and **phase** e^(iπ) = −1, the manuscript's "dual state of i at θ = π".

*Radius:* log|χ(x+it)| has the opposite sign to (x − 1/2) for all 0 < x < 1 once t > t*.
Solving ∂ₓ log|χ| = 0 at x = 1/2, i.e. Re ψ(1/4 + it/2) = ln π, gives

  **t\* = 6.28984 (close to but not equal to 2π = 6.28319)**

This lies next to the manuscript's "first synchronization point S = 6.285". Above t*, the
fold preserves radius **only on x = 1/2**, so every Level-1 zero is on the line.

*Phase:* χ(1/2+it) = e^(−2iθ(t)) = −1 ⇔ θ(t) = (k + ½)π, halfway between synchronisation
points. True zeros sit close to these: θ(γₙ)/π = −0.55, 0.57, 1.39, 2.67, 3.32, 4.59, …

## 4. Level-N fold: radius balance

The Riemann–Siegel form keeps N = ⌊√(t/2π)⌋ circles on each side:

  ζ(s) ≈ A_N(s) + χ(s)·A_N(1−s),  A_N(s) = Σ_{n≤N} n^(−s).

The **direct chain** has radii n^(−x). The **folded chain** has radii |χ|·n^(x−1). A zero
needs both chains to have the same length (radius balance) and to point in opposite
directions (phase). On x = 1/2 the radii match automatically: |A_N(1/2−it)| = |A_N(1/2+it)| and
|χ| = 1. Only the phase condition is left, which is one real equation in t, so zeros on the
line are generic. Define

  F_t(x) = log|A_N(x+it)| − log|A_N(1−x+it)| − log|χ(x+it)|,

which is odd about x = 1/2. **Sufficient condition at height t:** F_t has no root in (0,1)
other than x = 1/2. Then every zero of the approximation at that height lies on x = 1/2.
(Figure 1 shows both chains at γ₁₀₀.)

**Result** (heights 10 ≤ t ≤ 1000, step 0.05, x grid 0.01): radius balance occurs only at
x = 1/2 at **94.3%** of the 19800 heights. At the remaining 1138
heights, which form short windows (the first at 59.10–59.95), the two chains also balance
somewhere off the line, but the phases there do not match. Section 5 shows that no zero
leaves the line below T = 1000. So Level-N balance explains most of the picture, but it is
**not** by itself a condition that holds at every height. It is also an approximation: the
Riemann–Siegel remainder is ignored.

## 5. Main condition: the counting fold

The model's Section 17.3 argument closes by counting: 3 zeros and 3 fixed points. The zeta
version is exact:

* **Fixed-point zeros:** N₀(T) = number of sign changes of the unfolded Z(t) on (0, T].
  Each one is a zero on x = 1/2 by the intermediate value theorem.
* **All zeros:** N(T) = θ(T)/π + 1 + S(T), with S(T) = (1/π) arg ζ(1/2+iT) taken by
  continuous variation (argument principle). This is the folding winding count and does
  not depend on where the zeros are.

**Condition:** *All zeros with 0 < Im s ≤ T lie on x = 1/2, and are simple, if and only if
N₀(T) = N(T).* Off-line zeros come in mirror pairs ρ, 1 − ρ̄ under the fold. They add 2 to N(T)
and nothing to N₀(T).

**Result** (`check_counting`): Z(t) was scanned on 10 ≤ t ≤ 1000 at step 0.002 with a fast
Riemann–Siegel formula. Every sign change was re-confirmed and located with mpmath's exact
Hardy Z. N(T) comes from an independent argument-principle calculation along
2 → 2+iT → 1/2+iT.

| T | N(T) (argument principle) | N₀(T) (x = 0 crossings) | N₀ = N |
|---|---|---|---|
| 100.0 | 29.000000 | 29 | yes |
| 200.0 | 79.000000 | 79 | yes |
| 300.0 | 138.000000 | 138 | yes |
| 400.1 | 202.000000 | 202 | yes |
| 500.0 | 269.000000 | 269 | yes |
| 600.0 | 341.000000 | 341 | yes |
| 700.0 | 414.000000 | 414 | yes |
| 800.0 | 491.000000 | 491 | yes |
| 900.0 | 569.000000 | 569 | yes |
| 1000.0 | 649.000000 | 649 | yes |

**All 649 zeros with 0 < t ≤ 1000 lie on x = 1/2 and are simple.** (Figure 3)

*Synchronisation points.* Gram's law, the "sign flip at every synchronisation point"
(−1)ⁿ Z(gₙ) > 0, holds at 626 of the 648 Gram points below 1000. It fails at 22, the first at
g₁₂₆ = 282.4547. The sign flip is therefore **not** the condition: the zeros only need to be
*counted* correctly, not to sit one per synchronisation interval. This answers the
manuscript's sign-flip observation directly.

## 6. The fold-well condition (exact, equivalent to RH)

Fold symmetry makes |ξ(x+it)| even about x = 1/2 for each fixed t. Then:

  **RH ⇔ for every t, x ↦ |ξ(x+it)| is strictly increasing for x > 1/2**
  **⇔ Re ξ′/ξ(s) > 0 for Re s > 1/2**

(Lagarias 1999; Sondow & Dumitrescu 2010.) Pictorially, every horizontal slice is a
**single well whose bottom is the fold**. A zero is a point where the well reaches −∞, and
it can only sit at the bottom, x = 1/2. An off-line pair would make a **double well**
(Figure 4, right).

**Local test (fold curvature).** log|ξ| is harmonic, so at x = 1/2

  κ(t) = ∂²ₓ log|ξ(x+it)| = −(log|Ξ(t)|)″ = (Ξ′² − ΞΞ″)/Ξ²,  Ξ(t) = ξ(1/2+it).

The bottom of the well is on the fold iff κ(t) > 0, which is the Laguerre inequality. It is a
**necessary** condition: under RH, Ξ is in the Laguerre–Pólya class and κ > 0 everywhere.
It fails exactly when Ξ has a positive local minimum or a negative local maximum. That is
the moment two line-zeros are about to **collide** and leave the line as a mirror pair.

**Results.**
* Re ξ′/ξ(s) > 0 at all 8000 grid points (σ from 0.55 to 1.5 in steps of 0.05,
  t from 0.25 to 100 in steps of 0.25). The minimum is 0.0023, at σ = 0.55, t = 0.25.
  This is a grid check, not a proof.
* Fold curvature κ(t) > 0 in all 648 lobes between consecutive zeros up to t = 1000.
  The fast formula jumps where the Riemann–Siegel term count changes (t = 2πN²), so the
  16 lobes whose fast minimum was below 1 were recomputed exactly. The smallest exact
  value is κ = 0.2301, at t ≈ 17.5, in the lobe between γ₁ and γ₂. (Figure 5)

## 7. Counterexample: the folds alone are not enough

Take ξ_c(s) = ξ(s) − c·g(s), with g(s) = exp(−β((s−½)² + 17²)²), β = 1/(40·17²),
c = 2·Ξ(t₀) < 0, and t₀ = 15.586 the bottom of the negative lobe between γ₁ and γ₂.
g is entire, g(1−s) = g(s), and g is real on the line. So ξ_c has **both folds** of ξ. It
only lifts that one lobe above 0.

| | ξ | ξ_c |
|---|---|---|
| zeros in rectangle [−1,2]×[10,24] (argument principle) | 2 | 2 |
| sign changes on x = 1/2, 10 ≤ t ≤ 24 | 2 | 0 |
| fold curvature κ(t₀) | +0.560 | **-0.229** |

ξ_c has the mirror pair **-0.4673 + 14.8195i** and **1.4673 + 14.8195i**
(residual < 10⁻²⁸). They are symmetric about x = 1/2, exactly as the fold requires, but
they are not on it. All three tests detect the failure: N₀ < N, κ < 0, and the slice at that
height becomes a **double well** (Figure 4, right). In this toy the pair moves far from the
line, even outside 0 < x < 1. Nothing about the folds keeps it close.

So the functional equation (the fold) makes the line *available*, but it does not make it
*compulsory*. The extra content of RH is exactly the counting / single-well condition.

## 8. What is and is not established

* **Exact:** the dictionary (θ = π²e·h − π/8 + …), the unfolding, the Level-1 radius rule,
  the equivalence N₀ = N ⇔ zeros on x = 1/2 up to T, and the fold-well equivalence (cited).
* **Numerical (stated precision, not a certified interval computation):** zeros up to
  T = 1000 all on x = 1/2; κ > 0 up to T = 1000; Re ξ′/ξ > 0 on the stated grid.
  These reproduce known results (Turing's method; zeros have been verified far beyond this).
* **Not established:** the condition for **all** T. That is the Riemann hypothesis. The
  folding picture explains what must be shown. It does not show it.

## GeoGebra construction

`geogebra/geogebra_fold_well_torus.ggb` wraps Section 6 onto the model's torus. The fold
x → 1 − x is the mirror z → −z. The fold line x = ½ is the outer equator, the circle on
which ℘′ has its x = 0 zero in Section 17.3. For ζ, the well slice hangs from the tube with its
deepest point on that circle at every height 10 ≤ t ≤ 50. In the counterexample the deepest
point moves to the mirror pair near the inner equator. See README.md for the controls.

## Figures

1. ![Level-N folding circles](figures/fig1_folding_circles_level_N.png)
   Direct and folded circle chains at γ₁₀₀. On x = 1/2 their end-lengths are equal (1.370 = 1.370); at x = 0.75 they are not.
2. ![Unfolded zeros at x = 0](figures/fig2_unfolded_zeros_at_x0.png)
   The folded image ζ(1/2+it), and the unfolded real line Z(t). Zeros are its 0-crossings; Gram (synchronisation) points are marked.
3. ![Counting condition](figures/fig3_counting_condition.png)
4. ![Fold well](figures/fig4_fold_well.png)
   Left: zeta's single well with its bottom on the fold. Right: the counterexample's double well.
5. ![Fold curvature](figures/fig5_fold_curvature.png)
6. ![Dictionary](figures/fig6_dictionary.png)

## References

* Soltan, S. S. (2026). *Unfolding and torus geometry.* GitHub. https://github.com/shaimaasultan/Unfolding-and-torus-geometry
* Soltan, S. S. *Unfolding Technique for a Manifold in complex plane* (manuscript).
* Lagarias, J. C. (1999). On a positivity property of the Riemann ξ-function. *Acta Arith.* 89, 217–234.
* Sondow, J., Dumitrescu, C. (2010). A monotonicity property of Riemann's xi function and a reformulation of the Riemann hypothesis. *Period. Math. Hungar.* 60, 37–40.
* Csordas, G., Varga, R. S. (1990). Necessary and sufficient conditions and the Riemann hypothesis. *Adv. Appl. Math.* 11, 328–357.
* Turing, A. M. (1953). Some calculations of the Riemann zeta-function. *Proc. LMS* 3, 99–117.
* Edwards, H. M. (1974). *Riemann's Zeta Function.* Academic Press (Riemann–Siegel formula, Gram points).
