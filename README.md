# Unfolding and torus geometry

**Author: Shaimaa Said Soltan**

This project explores a complex-plane transformation as circular motion with a translating center, and explains its relationship to the side projection and central sections of a torus. It includes an illustrated mathematical note, an interactive HTML site, animated videos, the source manuscript, and reproduction scripts.

## Start here

- The Lean 4 project now lives in its own repository, [ZetaLean](https://github.com/shaimaasultan/ZetaLean); the links below point to a frozen snapshot. [Lean 4 proofs and verification instructions](unfolding/ZetaLean/README.md) cover the lattice map and the [zeta functional equation](unfolding/ZetaLean/FunctionalKernel.md). The [odd derivative on the 2a-lattice](unfolding/ZetaLean/PhaseDerivative.md) gives a [conditional remainder cancellation result](unfolding/ZetaLean/XiCancellation.md). The [collective cancellation analysis](unfolding/ZetaLean/CollectiveCancellation.md) tests symmetric sums at a fixed scale. [Normalization and decay](unfolding/ZetaLean/NormalizationDecay.md) compares finite windows with a Gaussian extension.
- [Signed cell normalization](unfolding/ZetaLean/SignedCells.md) and the [determinant transfer analysis](unfolding/ZetaLean/DeterminantTransfer.md) show where spatial and spectral cancellation differ. [Download the Lean source ZIP](unfolding/ZetaLean-source.zip).
- [Session screenshots and recordings](unfolding/images). PNGs are available in the folder. MP4 recordings and the original ZIP use Git Large File Storage.

- [Read the expanded 102-page illustrated PDF](unfolding/pdf/Unfolding_and_Torus_Geometry.pdf). Sections 17.10–17.14 connect the live signed squeeze to the fixed fold, odd remainder projection, and shifted sampling lattice used with Theorems 10–14.
- [Read the source manuscript](unfolding/papers/Unfolding_Technique_Manuscript.pdf).
- [Open the HTML site files](unfolding/html). Download or clone the repository, then open `unfolding/html/index.html` in a modern browser.
- [Download the standalone HTML torus model](unfolding/html/torus-loop.html) and open it in a browser to explore the original Z trajectory and critical-line crossings.
- [Download the lattice and zeta balance demo](unfolding/html/torus-lattice-balance.html) and open it in a browser to animate the breathing torus, inspect the cosine and sine sums, and scan for the first critical-line zero from height 0.
- [Download the side-by-side fold well and zeta balance demo](unfolding/html/torus-fold-well-balance.html) and open it in a browser to compare the well and balance at height 14 and at the zero found by the scan.
- [Download the Theorem 11 HTML demo](unfolding/html/theorem-11-lattice-map.html) to explore both directions of the lattice map, scan from height 0, and compare the periodic roots. The [Python companion](unfolding/scripts/theorem11_lattice_map.py) uses mpmath and supports the same operations.
- [Download the prime lattice color-scan demo](unfolding/html/torus-color-scan.html) and open it in a browser. Choose Refine 37–41 with a 1/16 scan step to see the two sign changes between prime heights of the same color. Choose **Zero folds** to compare the first three colored torus surfaces and their sign flips. Choose **Live signed squeeze** to scan from height 0, then select a detected height to inspect its pinch with the a slider. Choose **Centered lattice** to compare reflected samples and see when the lattice hides an odd harmonic.
- [Download the complete video with paper pages](unfolding/videos/unfolding-complete-with-paper-pages.mp4).

GitHub may offer a download instead of an inline preview for larger video files. All videos are silent MP4 files at 24 frames per second.

## Exact returns and the Section 17 torus

The expanded note retains the original real-input projection argument and adds the complex frame of reference, logarithmic wrapping, synchronization conditions, and the revised periodic-radius model:

```text
h(S) = S ln(S) / pi, S > 0
Z*_(A,B)(S) = e(A + iB) + exp(pi + B sin(A h(S))) exp(-i A h(S))
```

For fixed real A, all B share exact returns when `A delta-h = 2 pi k`; A = 0 is stationary. The earlier exponential-radius model shares angular motion but generally changes radius. Arbitrary real columns do not have one common nonzero phase period for the entire continuous grid. The revised model and its torus lift are explicit additional constructions.

Section 17 uses two independent angles:

```text
rho(u) = exp(pi + B sin(u))
T(u,v) = ((R_M + rho(u) cos(u)) cos(v),
          (R_M + rho(u) cos(u)) sin(v), rho(u) sin(u))
R_M > exp(pi + abs(B))
```

- [Exact-return GeoGebra simulation](unfolding/geogebra/geogebra_exact_return_B_positive.ggb): A = 9, B slider, visible h and q definitions, return jump k, and distance from the starting point.
- [Section 17 native GeoGebra 3D torus](unfolding/geogebra/geogebra_section17_torus_3D.ggb): independent u0/v0 controls, meridian and parallel, moving point driven by S, and exact-return jump. B = 0 gives the standard circular tube; nonzero B deforms the meridian.
- [GeoGebra file guide and development history](unfolding/geogebra/README.md).
- [Part Three chapter list](unfolding/videos/part-3-chapters.txt).

![Exact returns and torus preview](unfolding/assets/part-3-exact-return-torus-preview.jpg)

Sections 17.1-17.2 (PDF pages 17-18) explain A-dependent winding, half-meridian steps pi/A, full-meridian steps 2pi/A, and the additional revolution-angle condition for an exact torus return. Figure 8a and Appendix C.17-C.21 preserve the author screenshots for A=5,4,3,2,1; S=9 is distinguished from the exact common integer-A return near 8.988796730153.

Section 17.3 (PDF page 19) compares the blue outer equator at A=0 with the teal Re Y=0 contour. Identifying the two tori by their angles gives one finite intersection at h=pi, where the elliptic coordinate is the half-period 1/2 and wp prime vanishes.

- [Original formula and torus trajectory](unfolding/geogebra/geogebra_original_formula_torus.ggb) shows the S-driven point on the circular or radius-deformed torus.
- [Complex line to torus](unfolding/geogebra/geogebra_complex_line_to_torus.ggb) links a vertical line in the Y plane to its numerical torus preimage.
- [Quadrants on the torus](unfolding/geogebra/geogebra_quadrants_to_torus.ggb) colors the preimages of the four open quadrants.
- [Independent torus loops](unfolding/geogebra/geogebra_independent_torus_loops.ggb) computes critical-line crossings before comparing their heights with known zeros.

## Time as stacked torus surfaces

Section 18 (PDF pages 20-32) adds a time-indexed torus family, eight cases for fixed or varying A, B, and R, and three geometric figures. It distinguishes A(t)'s effect on the tracked trajectory from B(t)'s deformation of the tube, and gives fixed, independent, and coupled choices for R(t). It derives the prescribed stack metric and the metric inherited from the evolving embedding separately, with their speed/signature conditions. Return conditions, a constructed endpoint return, and stereographic/branched mappings to the Riemann sphere are included with their limits. The construction is a 2+1-dimensional mathematical model; no physical field equations or identification of a torus with a sphere are asserted.

## Proposed classical string extension

Section 19 (PDF pages 33-41) introduces closed loops with integer winding numbers, derives their induced worldsheet metric and timelike condition, and states the Nambu-Goto action as the dynamical next step. It distinguishes the spatial torus background from a toroidal string worldsheet and geometric morphs from physical string processes. Subsections 19.3-19.4 also follow a parallel circle through time, deriving its ambient-induced worldsheet metric, timelike condition, and circular-string action. Subsection 19.5 proposes the coupling T_s=T_0(1-m), explains constant versus time-dependent tension, and distinguishes the m=1 endpoint from a complete tensionless-string formulation. Subsections 19.6-19.8 add alternative tension laws, derive the free circular-loop equation, and compare positive-floor and periodic tension against a constant control. The numerical examples contract to a specified stopping radius; they do not establish recurrence or synchronization. Sample data are in `unfolding/data/`. The construction is a candidate classical embedding; quantum consistency and the torus-constrained dynamics remain unestablished.

## Unified torus, sphere and cone geometry

Section 21 (PDF pages 51-61) derives the elliptic curve from the regular torus metric and its two periods, constructs lattice-wrapping divisors on E squared, and gives the non-CM spanning proof plus the CM graph extension. These illustrate known Hodge results, with cited assumptions and sources. Subsections 21.5-21.7 add the fitted zero contour and its projected-loop explanation (Figure 18 and Appendix C.15). Subsections 21.8-21.10 distinguish the earlier near-height screenshot from the fitted full first-zero preimage, record the precision limits, and derive its conformal and geometric torus angles (Figure 19 and Appendix C.16).

Section 20 (PDF pages 42-50) combines the two morph families with deformation progress m and blend eta. It gives exact torus/sphere/cone endpoints, a prescribed time cycle, and the ambient-induced metric with local regularity and Lorentzian-signature conditions. Subsections 20.3-20.5 document the near-sphere screenshot sequence, the exact driven-control relation m=(1-2eta)^2, quantitative coordinate closeness, and the inner-branch separation/contact/flip at the saved geometry defaults. Subsections 20.6-20.7 give explicit meridian and parallel formulas, their dependence on m and eta, and illustrated torus/sphere/cone cases (Figure 17). Subsection 20.8 explains the reverse sphere-to-torus deformation and the distinction between endpoint states and regular topology change. Four added screenshots are preserved in Appendix C. The construction describes 2+1-dimensional geometric histories and does not establish a general physical spacetime or regular topology change. Open [the unified GeoGebra file](unfolding/geogebra/geogebra_torus_sphere_cone_time_3D.ggb) and its [equations/control guide](unfolding/geogebra/geogebra_torus_sphere_cone_time_README.txt).

## Videos

| Video | Content | Duration | Resolution |
| --- | --- | --- | --- |
| [Part 3: exact returns and torus](unfolding/videos/unfolding-part-3-exact-returns-and-torus.mp4) | Original spiral versus revised closed cycle, nonlinear S phase, torus revolution, two angular directions, and the moving point returning. | 2:31 | 1280 × 720 |
| [Part 1](unfolding/videos/unfolding-transformations-01-22.mp4) | Animated transformations 1-22, with formulas, changing parameters, and manuscript references. | 3:03 | 1280 × 720 |
| [Part 2 with paper pages](unfolding/videos/unfolding-part-2-with-paper-pages-22-33.mp4) | Folding from pages 22-33, the donut interpretation and cutaway, followed by readable full pages and enlarged details. The paper appendix starts at 2:26. | 5:41 | 1920 × 1080 |
| [Complete video with paper pages](unfolding/videos/unfolding-complete-with-paper-pages.mp4) | Both animated parts and the paper appendix. The appendix starts at 5:29. | 8:44 | 1920 × 1080 |

[Earlier edits without the paper appendix](unfolding/videos/earlier-edits) are preserved separately: the original Part 2 and the original combined video.

![Folding and donut cutaway preview](unfolding/assets/part-2-donut-cutaway-preview.jpg)

## Interactive HTML site

The site covers **steps 1-22**. Each step has its implemented formula, parameter sliders, animation controls, and the corresponding manuscript images. It also supports pan and zoom, point tracking, saving a plot image, and recording a short animated-plane clip in supported browsers. Formula interpretation notes are included in the relevant steps.

No build or package installation is needed to open the site. For a local HTTP preview, run this command from the repository root:

```powershell
python -m http.server 8000 --directory unfolding/html
```

Then visit `http://localhost:8000`. The pages 22-33 folding sequence is provided in Part 2 of the videos and in the companion PDF.

## Mathematical scope

For real input `x`, Part 2 uses:

```text
w(x, S) = -e x + exp(e - i S x)
```

Its generating circle has radius `r = exp(e)` and center `-e x`. For the illustrated input interval `[-10, 10]`, the center interval has half-length `R = 10e`. Allowing the circle phase to vary independently produces a capsule-shaped region equal to the side projection of a ring torus with these radii.

The PDF derives this projection relationship and distinguishes a projected envelope, a surface section consisting of two circles, and a solid section consisting of two disks. A fixed-parameter planar trajectory is not itself a complete torus surface. The note explains the additional mapping and closure conditions that would be needed. The constant-radius argument is restricted to real input; it does not automatically describe the full complex-input map.

## Folder organization

The repository root contains the README, citation metadata, license notices, and the project folder:

```text
README.md
CITATION.cff
LICENSE
LICENSES/
unfolding/
  pdf/                  Illustrated companion note
  papers/               Source manuscript for the project
  geogebra/             Exact-return, torus, and historical constructions
  html/                 Buildless interactive site and manuscript images
  videos/               Current MP4 exports
    earlier-edits/      Previous exports without the paper appendix
  assets/               Reference image, previews, data, and session-screenshots/
  scripts/              PDF and video generation scripts and map checks
  requirements.txt      Python rendering dependencies
  .gitignore            Excludes generated caches and temporary renders
```

The source manuscript's administrative contact sheet has been replaced with a public title page. Its research pages and original PDF page numbering are retained. The manuscript's displayed mathematical claims are source material; the companion note states which geometric relationships it derives.

## Reproduce the files

The rendering scripts currently use Windows fonts (Segoe UI and Times New Roman). Use Python on Windows with these fonts installed. Node.js is needed for the JavaScript map checks and transformation-data export. The HTML site itself has no Node.js dependency.

From the repository root:

```powershell
python -m pip install -r unfolding/requirements.txt
node unfolding/scripts/export_steps.cjs
node unfolding/scripts/check_maps.cjs
python unfolding/scripts/render_part2.py --check
python unfolding/scripts/verify_unfolding_models.py
python unfolding/scripts/verify_time_torus.py
python unfolding/scripts/verify_string_model.py
python unfolding/scripts/compare_tension_dynamics.py
python unfolding/scripts/create_torus_note.py
python unfolding/scripts/create_exact_return_geogebra.py
python unfolding/scripts/create_section17_torus_geogebra.py
python unfolding/scripts/render_part3.py --check
```

To rebuild the videos, run the following in order. Rendering can take several minutes and replaces the corresponding generated files:

```powershell
python unfolding/scripts/render_video.py
python unfolding/scripts/render_part2.py
python unfolding/scripts/append_paper_pages.py
python unfolding/scripts/render_part3.py
```

The scripts use paths relative to their project folder. Intermediate images and encoder files are generated under `unfolding/tmp/`, which is excluded from Git. FFmpeg is supplied by the `imageio-ffmpeg` dependency.

The PDF builder uses the twenty-one preserved files in `unfolding/assets/session-screenshots/`; no clipboard or user-specific temporary files are needed. The GeoGebra generators use `geogebra-export_pi_ln_S3.ggb` in `unfolding/geogebra/` as their native-file template. Run `render_part3.py --preview` to generate chapter previews without encoding the full video.

## License and citation

**Author and copyright holder: Shaimaa Said Soltan.**

Research documents, figures, videos, and GeoGebra constructions are **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**: reuse requires appropriate credit, a license link, and an indication of changes. Source scripts and site code use **[MIT](LICENSES/MIT.txt)**: retain the copyright and permission notice. See [LICENSE](LICENSE) for exact scope and third-party exceptions. GeoGebra itself and interface artwork are not relicensed.

Please cite the research as:

> Soltan, Shaimaa Said. (2026). *Unfolding and torus geometry*. GitHub. https://github.com/shaimaasultan/Unfolding-and-torus-geometry

For a particular result or figure, also identify the PDF section/page and the commit used. [CITATION.cff](CITATION.cff) enables GitHub's “Cite this repository” feature. The licenses do not impose exclusive rights on mathematical facts or ideas.

```bibtex
@misc{soltan2026unfolding,
  author = {Soltan, Shaimaa Said},
  title = {Unfolding and torus geometry},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/shaimaasultan/Unfolding-and-torus-geometry},
  note = {Research content: CC BY 4.0; software: MIT}
}
```

## Credits and reference

**Author:** Shaimaa Said Soltan.

**AI assistance:** OpenAI ChatGPT (Codex), for mathematical exposition, calculations, figures, document preparation, the interactive visualization, and video production.

The standard torus construction is referenced in Peter Perry's [Math 213 lecture on parametrized surfaces](https://www.ms.uky.edu/~perry/213-f23-perry/Lecture-33-Parametrized-Surfaces.pdf), University of Kentucky, PDF pages 12-14. The companion PDF contains the source references and derivations.
