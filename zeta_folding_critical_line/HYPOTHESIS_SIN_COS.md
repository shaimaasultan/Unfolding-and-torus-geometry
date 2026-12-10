# Testing the hypothesis: "zeta zeros are where the sin and cos parts meet, at x = 1/2"

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** CC BY 4.0 (text), MIT (code).
**Cite:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Script: `scripts/test_sin_cos_hypothesis.py`. Data: `data/sin_cos_hypothesis.json`.
Figures: `figures/fig7_sin_cos_factors.png`, `figures/fig8_cos_sin_parts_meet.png`.

---

## Verdict

| Part of the hypothesis | Result |
|---|---|
| The sin and cos parts meet **exactly on x = 1/2** | **Correct**, and exact (H1) |
| Every zeta zero lies where they meet | **Consistent** with every computed zero (649 up to t = 1000), but this is the Riemann hypothesis itself; it is not implied by the meeting |
| The zeros are **at** the meeting points, so the meeting is the reason the zeros land on x = 1/2 | **Not correct as stated.** The parts meet at many points that are not zeros (H1, H2), and a function with the identical sin/cos structure has zeros off x = 1/2 (counterexample) |

In short, the meeting of sin and cos is what makes **x = 1/2 the fold line**. It explains why
x = 1/2 is the only line where the zeros *can* sit symmetrically. It does not by itself make
them *go* there. That extra step is the counting / single-well condition in REPORT.md.

---

## H1: the sin and cos factors of the fold meet exactly on x = 1/2

This reading matches the manuscript's observation "Ci = Si at X = π/4". The functional
equation, the fold, contains sin and cos explicitly:

  ζ(s) = χ(s) ζ(1−s),  χ(s) = 2ˢ π^(s−1) **sin(πs/2)** Γ(1−s),
  ζ(1−s) = 2(2π)^(−s) **cos(πs/2)** Γ(s) ζ(s).

For s = x + it, an exact identity holds:

  **|sin(πs/2)|² − |cos(πs/2)|² = −cos(πx).**

So |sin(πs/2)| = |cos(πs/2)| exactly when cos(πx) = 0. Inside the strip that is exactly
x = 1/2, for every height t, because πx/2 = π/4 is the manuscript's meeting angle.
(Checked at 400 random points; relative error 5·10⁻²⁶.)

The whole fold factor splits into a sin/cos part and a Gamma part:

  **χ(s) = tan(πs/2) · G(s),  G(s) = π^(s−½) Γ(1 − s/2) / Γ((1+s)/2).**

(Checked to 2·10⁻²⁴.) On x = 1/2 both parts have modulus exactly 1.

**But the sin/cos part barely acts off the line.** Away from x = 1/2,

  log|tan(πs/2)| ≈ −cos(πx) / (2 sinh²(πt/2)) ≈ −2 cos(πx) e^(−πt),

which vanishes exponentially fast. The separation of x = 3/4 from x = 1/2 by each part:

| t | sin/cos part, log\|tan\| | Gamma part, log\|G\| |
|---|---|---|
| 1 | 0.061 | 0.438 |
| 5 | 2.1·10⁻⁷ | 0.057 |
| 14.13 (first zero) | **7.4·10⁻²⁰** | −0.203 |
| 30 | 1.7·10⁻⁴¹ | −0.391 |
| 100 | 5·10⁻¹³⁷ | −0.692 |

At the first zero the sin/cos meeting is already unchanged to 19 digits when you move from
x = 1/2 to x = 3/4. What actually distinguishes x = 1/2 at zero heights is the Gamma part,
|G| ≈ (t/2π)^(½−x), the radius balance of REPORT.md §3. (Figure 7.)

## H2: the cos sum and sin sum of ζ are equal

Write ζ(s) = Σ n^(−x) cos(t ln n) − i Σ n^(−x) sin(t ln n). The series converges only for
x > 1; in the strip both sums mean the analytically continued Re ζ and −Im ζ. On the line,
the unfolding of REPORT.md §2 gives exactly

  ζ(1/2+it) = Z(t)·(cos θ(t) − i sin θ(t)),
  so  cos sum = Z cos θ,  sin sum = Z sin θ.

They meet (cos sum = sin sum) exactly when **Z(t) = 0, or θ(t) = π/4 mod π**.

* For 10 ≤ t ≤ 100 there are **58** meeting points on x = 1/2: **29 are zeros and 29 are not**.
  The extra ones are the points where the unfolding phase θ is at π/4 mod π, the
  manuscript's Ci = Si angle again. (Figure 8, right: orange circles.)
* Off the line, the equality curve passes through everywhere: crossings for 10 ≤ t ≤ 60 are
  26 on x = 0.25, 26 on x = 0.5, 16 on x = 0.75 and 6 on x = 0.9.

So "cos = sin" picks out the line together with a second family of points that are not zeros.
At a zero the parts do meet, but only because both are 0.

## H3: both parts vanish together

The curves Re ζ = 0 (cos) and Im ζ = 0 (sin) are drawn over 0 < x < 1, 10 ≤ t ≤ 60.

* They cross at exactly **13** points, which are the 13 known zeros, and every crossing has
  **x = 1/2** (max |x − ½| = 0, after root polishing). (Figure 8, left.)
* Each cos curve forms a loop that dips toward x = 1/2. The sin curve passes through the loop
  exactly on the line.

This reading of the hypothesis is **true** in the tested region, but it is a restatement of
the Riemann hypothesis. Up to t = 1000 it is established by the counting condition of
REPORT.md §5 (649 zeros).

## Why the meeting alone cannot force the zeros: a counterexample

Let ζ_c(s) = (ξ(s) − c·g(s)) / H(s), with H(s) = s(s−1)/2 · π^(−s/2) Γ(s/2), and g, c as in
REPORT.md §7. Then ζ_c satisfies **the same functional equation** ζ_c(s) = χ(s) ζ_c(1−s)
(checked to 4·10⁻²⁵). It has the same sin(πs/2) and cos(πs/2) factors, meeting on the same
line x = 1/2. Yet ζ_c has a zero at

  **s = 1.4673 + 14.8195 i**  (|ζ_c| < 4·10⁻²⁶),

together with its mirror zero at −0.4673 + 14.8195 i.

Whatever forces ζ's zeros onto x = 1/2 must therefore use more than the sin/cos factors: it
must use the specific Dirichlet coefficients (all equal to 1, from the primes). In the
folding language, that extra input is the counting condition N₀(T) = N(T).

## GeoGebra

`geogebra/geogebra_sin_cos_meeting_torus.ggb` shows H1 and H2 on the model's torus. With
u = π(x − ½), the sin/cos imbalance |sin(πs/2)|² − |cos(πs/2)|² equals sin u, the height of the
point on the unit tube. The torus is therefore cut by the fold mirror z = 0 into a sin half and a
cos half, which meet on the outer equator x = ½. The cos and sin parts of ζ are wrapped around
that circle and cross at the zeros and at the θ = π/4 points. See README.md for the controls.

## How to state the hypothesis so it is correct

> The fold s → 1 − s carries the factors sin(πs/2) and cos(πs/2). They meet,
> |sin(πs/2)| = |cos(πs/2)|, exactly on x = 1/2, so x = 1/2 is the unique line on which the
> fold preserves the size of ζ. A zero of ζ lies on x = 1/2 exactly when it is a fixed point
> of this fold. All zeros do so up to height T exactly when the number of sign changes of the
> unfolded line equals the number of zeros: N₀(T) = N(T).

This version is correct. It has been checked to T = 1000. It is equivalent to the Riemann
hypothesis when required for every T.
