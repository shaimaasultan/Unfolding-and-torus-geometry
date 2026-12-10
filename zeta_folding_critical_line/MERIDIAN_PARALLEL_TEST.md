# Test: do the meridian (cos) and parallel (sin) parts meet on the teal x = 1/2 line at the zeta zeros, with rhythm π, 2π or 3π?

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** CC BY 4.0 (text), MIT (code).
**Cite:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry

Script: `scripts/test_meridian_parallel_hypothesis.py`. Data: `data/meridian_parallel_hypothesis.json`.
Figures: `figures/fig9_meridian_parallel_on_teal_half.png`, `figures/fig10_theta_steps_between_zeros.png`.

## The hypothesis, as tested

The model's elliptic torus (Sections 17.3 and 21.5–21.7) uses a circular tube, R = √(1+√2),
τ = i·2^(−1/4) and Y = ℘′(ζ), with ζ = a + bτ, and

  P = ((R + cos u) cos v, (R + cos u) sin v, sin u),
  **meridian** angle u = 2 arctan(K tan πb), the **cos** part;
  **parallel** angle v = 2πa, the **sin** part.

* **x = 0 (Section 17.3).** The teal contour Re Y = 0 meets the outer equator at the fold
  point ζ = ½, where Y = 0.
* **x = ½, the same fold.** The teal contour Re Y = ½ is the line Y = ½ + iT that carries the
  fitted zeros Z₁–Z₆. The conjugation fold maps it to itself (T → −T). Its fold point is
  T = 0, at **a = 0.49592, b = ½, on the inner equator** (u = π, v = 0.992π). This is the
  x = ½ counterpart of the x = 0 fold point.
* **Question.** Walking along this teal line, do u and v "meet", and are the meeting points
  the zeta zeros, spaced by π, 2π or 3π?

The contour (branch 2, the one holding Z₁–Z₆) was followed **continuously** from T = 0 to
T = 10⁶, at 8,009 points including all 649 zero heights up to 1000. Angles were not reduced
modulo 2π, so every turn counts. Check: it reproduces the model's Z₁–Z₆ to 4·10⁻¹², and the
end of the stored branch at T = 10⁶.

## Result 1: on the model torus the two parts do not meet at the zeros

| Meeting condition | Meetings for T > 0 (whole line, to 10⁶) | At a zero? |
|---|---|---|
| u − v = multiple of **π** | 2 (T = 0.903, 50.715) | no |
| u − v = multiple of **2π** | the same 2 | no |
| u − v = multiple of **3π** | the same 2 | no |
| cos u = sin v | 1 (T = 1140.3) | no |
| u + v = multiple of π | 1 (T = 109.4) | no |

At the 649 zeros up to height 1000, u − v ranges only from −0.227π to +0.095π. The value of
cos u − sin v is never 0; its smallest size is 0.052.

**Why.** Along the whole teal line, from the fold point to T = 10⁶, the meridian turns by
−0.484 of a turn and the parallel by −0.485 of a turn. **Neither completes even half a turn**
(Figure 9). As T grows the point slides into the pole, where ℘′ ≈ −2/ζ³, so both angles go to
0 at a fixed ratio u/v → 1.47. An angle that turns less than half a turn in total cannot pass a
π, 2π or 3π mark more than a couple of times. The zeros, however, are infinitely many: 649
already below 1000. So on this torus, the meetings of meridian and parallel **cannot** be the
zeta zeros.

The two angles stay close together (u ≈ v): the teal line runs nearly along the diagonal of
the torus. The one sharp feature, a cusp at **T = 20.167**, is where the line passes the
critical value ℘′ = 20.167i of the elliptic function. It comes from the lattice (g₂), not from
zeta. The nearest zero, γ₂ = 21.022, does not sit on it.

**Root cause.** The teal contour is Re ℘′ = ½. Every height T has a point on it, and the zero
heights were *placed* on it by fitting: the known zeros were inverted through ℘′, as the
model's Section 21.9 already notes. Nothing in ℘′ knows about ζ, so the torus angles along it
carry no information about where the zeros are.

## Result 2: zeta's own parallel phase does carry π, on average

The hypothesis has a correct counterpart when the parallel angle is zeta's **own** folding
phase: θ(t) = π²e·h(t/2πe) − π/8 + …, the model's h(S). The meridian is then fixed at the fold
(x = ½, cos u = 1).

* **Average rhythm π, exactly.** Between consecutive zeros (649 zeros, t ≤ 1000), the
  parallel phase advances on average by **Δθ = 0.99999π**. This is the counting law
  N(T) ≈ θ(T)/π + 1: one zero per π of parallel phase.
* **Zeros sit near the half-way phase.** θ at a zero, taken mod π, averages 0.494π. Its spread
  is 0.243π, against 0.289π for no preference. This is the Level-1 fold rule θ ≈ π/2 (mod π)
  from REPORT.md §3, the e^(iπ) = −1 condition.
* **But not quantised.** Individual steps range from 0.24π to 2.20π, with spread 0.37π.
  Only 22% of steps lie within 0.1π of π, 1.4% within 0.1π of 2π, and none near 3π
  (Figure 10). Steps of 2π occur where a zero is "late", as in the Gram-law failures.

## GeoGebra

`geogebra/geogebra_meridian_parallel_teal_half.ggb` shows both results on the torus:
* **mode 0:** the teal x = ½ line, with the moving meridian and parallel circles, the diagonal
  u = v, the zeros and the two meeting points;
* **mode 1:** zeta's own phase θ on the fold circle, with a rose diagram of zeros per phase
  sector and the histogram of Δθ steps.

See README.md for the controls.

## Verdict

| Statement | Result |
|---|---|
| On the model's elliptic torus, the meridian (cos) and parallel (sin) parts meet on the teal x = ½ line at the zeta zeros | **No.** Only 2 meetings on the whole line, neither at a zero. The angles turn less than half a turn in total, so this cannot happen for infinitely many zeros |
| The meetings repeat with frequency π, 2π or 3π | **No** on the elliptic torus (no repetition at all) |
| Using zeta's own parallel phase θ (your h(S)), zeros come once per π | **Yes, on average** (mean 0.99999π), with zeros preferring the half-way phase π/2 |
| ...and exactly at π, 2π or 3π steps | **No.** The steps vary continuously from 0.24π to 2.2π |

To carry the zeros, the torus must wind with zeta's own phase θ(t), as in the fold-well and
sin/cos GeoGebra files (v ∝ t, phase θ). The fitted elliptic map ℘′ does not wind that way.
Even with the right phase, "one zero per π" holds as an average, which is the counting
condition N₀(T) = N(T). It is not an exact rhythm.
