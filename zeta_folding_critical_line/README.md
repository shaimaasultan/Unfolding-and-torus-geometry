# Folding conditions for Riemann-zeta zeros on x = 1/2

**Author:** Shaimaa Said Soltan
**AI assistance:** Claude (Anthropic), for calculations, code and document preparation.
**License:** research content CC BY 4.0; code MIT.
**Cite:** Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry.* GitHub.
https://github.com/shaimaasultan/Unfolding-and-torus-geometry

This folder applies the folding/unfolding method of the model to the Riemann zeta
function. In the model, Section 17.3, the zeros of the elliptic map Y = ℘′(ζ) land on
x = Re Y = 0 because of two folds. This folder asks what condition makes the zeros of
ζ(s) land on x = 1/2. The full argument, results and limits are in **[REPORT.md](REPORT.md)**.

The original research folder `_repo/unfolding` was only read; nothing there was changed.

## Contents

| Path | What it is |
|---|---|
| `ZETA_FOLDING_ALL_RESULTS.pdf` | **All results in one PDF**: overview, the five write-ups as chapters (each naming its Markdown and GeoGebra files), all 14 figures, GeoGebra guide, file index (built by `scripts/make_all_results_pdf.py`) |
| `REPORT.md` | Derivation, the conditions, numerical results, scope |
| `scripts/zeta_fold_core.py` | Folding dictionary: θ(t) from h(S), Hardy Z, ξ, χ, fold curvature |
| `scripts/zeta_fold_conditions.py` | Runs every check, writes `data/` and `figures/` |
| `data/zeta_fold_results.json` | All numerical results (zeros to T = 1000, counts, checks) |
| `data/run_log.txt` | Log of the last run |
| `geogebra/geogebra_fold_well_torus.ggb` | **GeoGebra:** the fold well wrapped on the torus (see below) |
| `scripts/create_fold_well_torus_geogebra.py` | Generates the .ggb and `data/fold_well_torus_verification.json` |
| `HYPOTHESIS_SIN_COS.md` | Test of the hypothesis "zeros are where sin and cos meet, at x = 1/2" |
| `scripts/test_sin_cos_hypothesis.py` | Runs that test; writes `data/sin_cos_hypothesis.json`, `figures/fig7`, `fig8` |
| `geogebra/geogebra_sin_cos_meeting_torus.ggb` | **GeoGebra:** sin and cos meeting on the torus (see below) |
| `scripts/create_sin_cos_torus_geogebra.py` | Generates it and `data/sin_cos_torus_verification.json` |
| `MERIDIAN_PARALLEL_TEST.md` | Test: do meridian (cos) and parallel (sin) meet on the teal x = 1/2 line at the zeros, at π, 2π or 3π? |
| `scripts/test_meridian_parallel_hypothesis.py` | Runs it; writes `data/meridian_parallel_hypothesis.json`, `figures/fig9`, `fig10` |
| `geogebra/geogebra_meridian_parallel_teal_half.ggb` | **GeoGebra:** meridian (cos) and parallel (sin) along the teal x = 1/2 line (see below) |
| `scripts/create_meridian_parallel_torus_geogebra.py` | Generates it and `data/meridian_parallel_torus_verification.json` |
| `CLOSED_CYCLE_TEST.md` | Test: does the Z = e(A+iB) + exp(π+B sin Ah)e^(−iAh) loop meet teal x = 0 / x = 1/2 only at closed cycles, depending on A? |
| `scripts/test_closed_cycle_hypothesis.py` | Runs it; writes `data/closed_cycle_hypothesis.json`, `figures/fig11`, `fig12` |
| `geogebra/geogebra_closed_cycle_torus.ggb` | **GeoGebra:** the Z loop against teal x = 0 / x = 1/2, crossings marked by kind (see below) |
| `scripts/create_closed_cycle_torus_geogebra.py` | Generates it and `data/closed_cycle_torus_verification.json` |
| `RIEMANN_CYCLE_HYPOTHESIS.md` | The Riemann closed-cycle hypothesis: mid-cycle zeros, count follows the winding (proven), pairs collapse on the fold (= RH) |
| `RIEMANN_CYCLE_HYPOTHESIS.pdf` | PDF of the same write-up, with figures 13–14 (built by `scripts/make_riemann_cycle_pdf.py`) |
| `scripts/test_riemann_cycle_hypothesis.py` | Runs it; writes `data/riemann_cycle_hypothesis.json`, `figures/fig13`, `fig14` |
| `figures/fig1…fig6` | Folding circles, unfolded zeros at x = 0, counting, fold well, curvature, dictionary |

## Run

```powershell
pip install numpy mpmath matplotlib
python scripts/zeta_fold_conditions.py
```

The run takes a few minutes and uses mpmath at 25 digits.

The GeoGebra generators and the model-data tests (`create_*_geogebra.py`,
`test_meridian_parallel_hypothesis.py`, `test_closed_cycle_hypothesis.py`) also **read** the model
repository [Unfolding-and-torus-geometry](https://github.com/shaimaasultan/Unfolding-and-torus-geometry)
(its GeoGebra layout template and contour data). They expect it at `C:\Gravity\_repo\unfolding`;
change the `MODEL` / `TEMPLATE` path at the top of those scripts if your clone is elsewhere. The
generated `.ggb`, data and figures are already included, so nothing needs to be rerun to use them.

License: research content CC BY 4.0, code MIT (see `LICENSE.md`).

## GeoGebra: the fold well on the torus

Open `geogebra/geogebra_fold_well_torus.ggb` in GeoGebra Classic.

* **Lift.** The meridian angle is u = π(x − ½) for x from −½ to 3/2. The revolution angle is
  v = 2π(t − 10)/40 for heights 10 ≤ t ≤ 50. The tube radius is 1 and R = 3.
* **The fold x → 1 − x becomes the mirror z → −z.** Its fixed line x = ½ is the **gold outer
  equator**, the same circle as the x = 0 zero of ℘′ in Section 17.3.
* **The well.** For each height t, the depth d = max log|f| − log|f(x+it)| pulls the tube radius
  inward (r = 1 − 0.85(1 − e^(−d/1.5))). The bottom of the well is the deepest point.
* **Controls.**
  * `height`: picks the highlighted slice. The left panel draws the same slice flat.
  * `mode`: 0 = ζ, 1 = the counterexample ξ − c·g, which has the same two folds.
  * *Show all slices*: draws the whole well sleeve.
  * *Show the fold mirror*: draws the equatorial plane.
* **What it shows.** In mode 0 the bottom is on the gold circle at every one of the 161
  heights, and the red zeros γ₁ … γ₁₀ sit on it. In mode 1, for heights 14 ≤ t ≤ 15.5, the
  bottom leaves the fold. The well becomes a double well, and the orange mirror pair
  x = −0.467 and x = 1.467 appears near the inner equator.
* The rim x = −½ and x = 3/2 is identified on the inner equator: both lie at u = ±π.

```powershell
python scripts/create_fold_well_torus_geogebra.py
```
The 2D/3D layout template `geogebra_complex_line_to_torus.ggb` is **read** from
`_repo/unfolding/geogebra` and is not modified. 52,658 mirror, in-tube and bottom-location
checks pass. The file was test-loaded in the GeoGebra web applet: 1,000 objects, and both modes work.

## GeoGebra: sin and cos meeting on the torus

Open `geogebra/geogebra_sin_cos_meeting_torus.ggb`. It uses the same lift as the fold-well
file: u = π(x − ½), v = 2π(t − 10)/40.

* **Exact fact shown.** |sin(πs/2)|² − |cos(πs/2)|² = −cos(πx) = sin u, which is the **height z**
  of the point on the unit tube. So the torus splits along the mirror plane z = 0:
  * **red sin half** (z > 0, ½ < x < 3/2), where |sin| > |cos|;
  * **blue cos half** (z < 0, −½ < x < ½), where |cos| > |sin|.
* **Where they meet.** They meet on the **gold outer equator, x = ½** (the fold line). They also
  meet on the inner equator, x = −½ ≡ 3/2, the identified rim of the strip.
* **Sliders.**
  * `xs`, `height`: place the black point s = x + it. Its dashed bar is its height
    z = |sin|² − |cos|². The readouts give |sin|², |cos|² and the relative gap −cos(πx)/cosh(πt).
  * `tview`: the left panel plots the **shares** |sin|²/cosh(πt) and |cos|²/cosh(πt) at a small
    height, where the gap is visible. The two curves always cross at share ½ at x = ½. At
    zero heights the gap is tiny, for example 8.4·10⁻²⁰ at x = 0.8, t = 14.13.
* **Ribbons.** *Show the cos part and sin part* wraps Z cos θ = Re ζ(½+it) (blue) and
  Z sin θ = −Im ζ(½+it) (red) around the gold circle. They cross 20 times for 10 ≤ t ≤ 50:
  * at the **10 zeros** (black, both parts 0);
  * at **10 points where θ = π/4 mod π** that are not zeros (orange).
* **Checks.** 998 pass: the identities on a grid, the shares meeting only at x = ½, every ribbon
  crossing matched to a zero or a θ = π/4 point, and the XML parses. The file was test-loaded in
  the GeoGebra web applet, and its readouts were checked against the formulas.

```powershell
python scripts/create_sin_cos_torus_geogebra.py
```

## GeoGebra: meridian (cos) and parallel (sin) on the teal x = 1/2 line

Open `geogebra/geogebra_meridian_parallel_teal_half.ggb`. It shows the result of
`MERIDIAN_PARALLEL_TEST.md` on the model's elliptic torus: circular tube,
R = √(1+√2), τ = i·2^(−1/4).

* **`mode = 0`, the model torus.**
  * The **teal** curve is the x = ½ line ℘′(ζ) = ½ + iT for T from 0 to 10⁶, on the branch
    through Z₁–Z₆.
  * The slider **`k`** walks along it, evenly in log(1+T).
  * Through the moving point, the **blue meridian circle** (angle u, the cos part) and the
    **red parallel circle** (angle v, the sin part) are drawn. The dashed gold diagonal is
    u = v, where the two parts meet.
  * The orange and teal markers are the fold points for x = 0 (℘′ = 0) and x = ½ (T = 0).
  * Red dots mark the first 30 zeta zeros on the line. **Gold** marks the only two meetings
    u − v ∈ πℤ (T = 0.903 and 50.715); **purple** marks the only cos u = sin v (T = 1140).
  * The 2D panel plots u/π, v/π and (u − v)/π against log(1+T). Both angles turn less than half
    a turn in total, so the zeros cannot all be meetings.
* **`mode = 1`, zeta's own phase.**
  * Each of the 649 zeros up to t = 1000 sits on the fold circle x = ½ at the parallel angle
    θ(γ), the model's h(S) phase.
  * The red **rose** counts zeros in 36 phase sectors; the dashed circle is the level with no
    preference.
  * It bulges at the green half-way phases θ = π/2 (mod π) and dips at the purple Gram phases
    θ = 0 (mod π).
  * The 2D panel is the histogram of the steps Δθ between zeros. Their mean is π (one zero per
    π), but they spread from 0.24π to 2.2π, so there is no exact π, 2π or 3π rhythm.
* **Checks.** 8,270 pass: Z₁–Z₆ match the model's own positions, every teal point lies on the
  torus, the meetings really satisfy u = v and cos u = sin v, the total turning is below half a
  turn, the mean step is π, and the expressions are balanced. The file was test-loaded in the
  GeoGebra web applet in both modes. The model's folder is only read.

```powershell
python scripts/create_meridian_parallel_torus_geogebra.py
```

## GeoGebra: the Z loop and the teal x = 0, x = 1/2 lines (closed cycles)

Open `geogebra/geogebra_closed_cycle_torus.ggb`. It shows the result of `CLOSED_CYCLE_TEST.md`.

* **Torus and teal lines.** The model's elliptic torus (circular tube, R = √(1+√2)) carries:
  * the **orange x = 0** lines, Re ℘′ = 0, which include the whole fold meridians h = 0 and h = π;
  * the **teal x = ½** lines, Re ℘′ = ½.
* **The loop.** The blue curve is the model's
  Z = e(A+iB) + exp(π + B sin Ah) e^(−iAh), with the same lift as
  `geogebra_original_formula_torus.ggb`: revolution h = S ln S/π, tube angle q = A·h.
* **Sliders.**
  * **`j`** picks A from 1, 2, 3, 4, 5, 1/2, 3/2, 5/2, 2/3, √2, golden ratio and π.
  * **`S`** runs from 1 to 20, as in the model's file; Play / Pause / Restart animate it.
* **Markers.** Every crossing reached so far is shown on the torus and on the flat square
  (a = h/2π, b):
  * grey: x = 0 at a half revolution;
  * red: x = 0 at a planar-cycle closure (only for even-numerator A, at the fold point ζ = ½);
  * orange: x = 0 mid-cycle;
  * teal: x = ½, always mid-cycle.

  Black squares mark each closure of the planar loop of Z. The red star marks the start and full
  closure, the pole O.
* **Readouts.** They count each kind as S moves. At A = 5 over the whole slider: 15 closed loops,
  27 crossings of x = 0 (3 at h = kπ, 24 mid-cycle) and 27 of x = ½ (all mid-cycle).
* **Checks.** 1,159 pass: the drawn path matches the model-torus lift, every marker lies on its
  teal level (mpmath, 10⁻⁷), the contour lines lie on their levels, and the expressions are
  balanced. The file was test-loaded in the GeoGebra web applet. The model's folder is only read.

```powershell
python scripts/create_closed_cycle_torus_geogebra.py
```
