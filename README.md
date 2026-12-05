# Unfolding and torus geometry

**Author: Shaimaa Said Soltan**

This project explores a complex-plane transformation as circular motion with a translating center, and explains its relationship to the side projection and central sections of a torus. It includes an illustrated mathematical note, an interactive HTML site, animated videos, the source manuscript, and reproduction scripts.

## Start here

- [Read the illustrated PDF](unfolding/pdf/Unfolding_and_Torus_Geometry.pdf), including the author and AI assistance credit.
- [Read the source manuscript](unfolding/papers/Unfolding_Technique_Manuscript.pdf).
- [Open the HTML site files](unfolding/html). Download or clone the repository, then open `unfolding/html/index.html` in a modern browser.
- [Download the complete video with paper pages](unfolding/videos/unfolding-complete-with-paper-pages.mp4).

GitHub may offer a download instead of an inline preview for larger video files. All videos are silent MP4 files at 24 frames per second.

## Videos

| Video | Content | Duration | Resolution |
| --- | --- | --- | --- |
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

The repository root contains this README and a single project folder:

```text
README.md
unfolding/
  pdf/                  Illustrated companion note
  papers/               Source manuscript for the project
  html/                 Buildless interactive site and manuscript images
  videos/               Current MP4 exports
    earlier-edits/      Previous exports without the paper appendix
  assets/               Reference image, previews, and transformation data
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
python unfolding/scripts/create_torus_note.py
```

To rebuild the videos, run the following in order. Rendering can take several minutes and replaces the corresponding generated files:

```powershell
python unfolding/scripts/render_video.py
python unfolding/scripts/render_part2.py
python unfolding/scripts/append_paper_pages.py
```

The scripts use paths relative to their project folder. Intermediate images and encoder files are generated under `unfolding/tmp/`, which is excluded from Git. FFmpeg is supplied by the `imageio-ffmpeg` dependency.

## Credits and reference

**Author:** Shaimaa Said Soltan.

**AI assistance:** OpenAI ChatGPT (Codex), for mathematical exposition, calculations, figures, document preparation, the interactive visualization, and video production.

The standard torus construction is referenced in Peter Perry's [Math 213 lecture on parametrized surfaces](https://www.ms.uky.edu/~perry/213-f23-perry/Lecture-33-Parametrized-Surfaces.pdf), University of Kentucky, PDF pages 12-14. The companion PDF contains the source references and derivations.
