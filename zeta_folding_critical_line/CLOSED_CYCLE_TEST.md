# Test: does the Z loop meet the teal x = 0 and x = ½ lines only when it closes a cycle, depending on A?

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** CC BY 4.0 (text), MIT (code).
**Cite:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Script: `scripts/test_closed_cycle_hypothesis.py`. Data: `data/closed_cycle_hypothesis.json`.
Figures: `figures/fig11_closed_cycle_flat_torus.png`, `figures/fig12_crossings_vs_closures.png`.

## Set-up

**The trajectory.** This is the trajectory of the model's file
`geogebra_original_formula_torus.ggb`, which is only read here:

  Z = e(A+iB) + exp(π + B sin(Ah)) e^(−iAh),  h = S ln S / π,
  revolution angle **v = h**, meridian angle **q = A·h**.

On the flat torus this is the straight line q = A·h. It winds round the tube A times per
revolution.

**Closed cycles.**
- **Planar cycle:** q passes 2πk. Z itself is 2π-periodic in q, so the planar loop closes, and
  the point is on the outer equator.
- **Half revolution:** h = kπ.
- **Full closure:** the point returns to its start. For A = p/r this happens after r
  revolutions; for irrational A it never happens.

**The teal lines.** They are the model's level curves on the elliptic torus (Section 17.3):
**x = 0 is Re ℘′ = 0** and **x = ½ is Re ℘′ = ½**. The two tori are matched angle for angle:
a = h/2π, and the model's meridian angle is −q. Every crossing was found by bisection with
mpmath and checked to 10⁻⁷. Passages through the pole are excluded, because they are jumps
through ∞, not crossings.

## Results

Crossings over one full closure (3 revolutions when A is irrational), split by where they
fall:

| A | x = 0: total / at h = kπ / at planar closure / mid-cycle | x = ½: total / mid-cycle |
|---|---|---|
| 1 | 3 / 1 / 0 / 2 | 3 / 3 |
| 2 | 3 / 0 / 1 / 2 | 3 / 3 |
| 3 | 5 / 1 / 0 / 4 | 5 / 5 |
| 4 | 7 / 0 / 1 / 6 | 7 / 7 |
| 5 | 9 / 1 / 0 / 8 | 9 / 9 |
| 1/2 | 5 / 3 / 0 / 2 | 5 / 5 |
| 3/2 | 7 / 3 / 0 / 4 | 7 / 7 |
| 5/2 | 9 / 3 / 0 / 6 | 9 / 9 |
| 2/3 | 9 / 4 / 1 / 4 | 7 / 7 |
| √2 | 10 / 4 / 0 / 6 | 10 / 10 |
| golden | 10 / 4 / 0 / 6 | 10 / 10 |
| π | 17 / 3 / 0 / 14 | 17 / 17 |

Over the file's own slider range (S from 1 to 20, h up to 19.07), A = 5 makes 15 planar cycles.
In that range it crosses x = 0 **27 times** and x = ½ **27 times**.

### What is exactly true (and depends on A)

1. **The start, and every full closure, is the pole O of ℘′.** Every teal level Re ℘′ = c runs
   into O. So in that sense a closed cycle does end on all the teal lines at once, for every
   rational A. But this is the pole, where Y = ∞. It is not a crossing of x = 0 or x = ½ in
   particular.
2. **x = 0 contains the two whole meridian circles h = 0 and h = π.** On this rectangular lattice
   ℘′ is purely imaginary there (checked to 10⁻²⁰). So the loop crosses x = 0 at **every half
   revolution**, for every A. That is a closure in h, but it is not a closure of Z.
3. **A planar cycle closure lands on x = 0 only at the fold point ζ = ½.** On the outer equator ℘′
   is real, so this happens exactly when **the numerator of A is even** (A = 2, 4, 2/3, ...).
   For odd numerators (A = 1, 3, 5, 3/2, ...) no planar closure ever touches x = 0.
4. **x = ½ is never met at any closure.** On the outer equator it sits at a = 0.50278, which no
   planar closure (a = k/A) hits for these A.

### What is not true

* **Most crossings are mid-cycle.** For x = 0 that is 2 to 14 per case; for x = ½ it is every
  crossing. These points are neither planar closures nor half revolutions (Figure 12).
* **The count grows with A.** Crossings are about 2A − 1 per revolution for integer A ≥ 2. So the
  loop meets the teal lines more often as it winds faster, not once per closed cycle.
* **x = ½ follows x = 0.** The x = ½ curve runs right beside x = 0 almost everywhere (Figure 11),
  because |℘′| is large on most of the torus. Each x = 0 crossing therefore has an x = ½ partner
  close by.

## GeoGebra

`geogebra/geogebra_closed_cycle_torus.ggb` shows the loop on the torus with the orange x = 0 and
teal x = ½ lines. Slider `j` picks A and slider `S` runs the point. Every crossing reached so far
is marked by kind (half revolution, planar closure, mid-cycle) and counted live. See README.md
for the controls.

## Verdict

| Statement | Result |
|---|---|
| Z keeps looping round the whole torus | **Yes.** A turns of the tube per revolution; it closes only for rational A, after r revolutions for A = p/r |
| It meets teal x = 0 / x = ½ only when it finishes a closed cycle | **No.** Most crossings happen mid-cycle, and every crossing of x = ½ does |
| Meetings at closures depend on A | **Partly yes.** A planar closure hits x = 0 (at the fold point ζ = ½) exactly when the numerator of A is even. Every A crosses x = 0 at each half revolution, and every full closure returns to the pole O |

The correct form of the idea: **the closed cycles of Z meet the x = 0 fold structure at the two
fold meridians (h = 0, π) and, for A with an even numerator, at the fold point ζ = ½.** These
meetings are fixed by the conjugation fold of the rectangular torus, not by zeta. As in the
earlier tests, no zeta zero is involved: the formula and ℘′ contain no information about ζ(s).
