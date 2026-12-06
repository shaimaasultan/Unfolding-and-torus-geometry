# GeoGebra constructions

Author: Shaimaa Said Soltan. Research constructions: CC BY 4.0; see the repository LICENSE and CITATION.cff. Download a .ggb file and open it in GeoGebra Classic (the torus requires the 3D view).

## Current demonstrations

- `geogebra_exact_return_B_positive.ggb`: revised periodic-radius plane model, A = 9. Adjust B and S, or use k for exact-return checkpoints. The saved h = S ln(S)/pi and q = A h definitions are visible. D measures distance from the starting point.
- `geogebra_section17_torus_3D.ggb`: explicit Section 17 surface with independent angular controls u0/v0; B adjusts the meridian. The positive gap control g keeps R_M above the maximum meridian radius. The point P uses U = 9h(S), V = h(S); k switches between its starting position and first common return, where D = 0. S_path is an optional hidden trajectory.
- `Exact return with a periodic radius.ggb`: author's saved interactive version of the plane construction, preserved separately from the generated demonstration.

## Earlier constructions

These record development of the original model; their varying radii must be distinguished from the revised periodic radius.

| File | Role |
| --- | --- |
| `Page_22_Points.ggb` | Original marked frame with amplitude exp(e). |
| `geogebra-export_pi.ggb` | Amplitude changed to exp(pi). |
| `geogebra-export_pi_ln_S.ggb` | Logarithmic phase h(S) = S ln(S)/pi. |
| `geogebra-export_pi_ln_S2.ggb` | Intermediate frame and shifted-point development. |
| `geogebra-export_pi_ln_S3.ggb` | Corrected +ex frame with Z1-Z5 at A = 9 and different B; off-axis radii vary exponentially. Also the native template for both generators. |

See the companion PDF, Sections 7-17 and Appendix C, for derivations and the screenshot chronology. The two current generated constructions were opened and checked in GeoGebra; the torus's B = 0 case and exact-return jump were verified. Software interface elements remain subject to their own rights.
