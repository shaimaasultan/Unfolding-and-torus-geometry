# Lean proof checklist

[Project README](README.md) · [Open proof obligations](#open-proof-obligations) · [Completed stages](#completed-stages) · [Verification](#verification) · [Declaration index](#declaration-index)

**Status on 16 December 2026 — RH remains open.** The project has proved several reductions to arithmetic bounds. The missing step is an unconditional estimate for the actual arithmetic signal, together with the analytic inputs needed to apply the chosen reduction.

A checked box records the statement described beside it. **Conditional** means Lean proves an implication or equivalence with explicit hypotheses. The hypotheses may still be open. **Written** and **numerical** results are tracked separately. Unchecked boxes describe work still to do. The different routes are alternatives.

## Open proof obligations

### Next comparison to settle

- [ ] **P1-F. Full prime powers.** For a fixed calibrated $d>0$, prove the eventual inequality in [FullPowers.exact_test](FullPowers.lean) for the actual von Mangoldt distribution. The sufficient test is $2(P(X)+P(Y))\le B_n$ with the full-power vectors and budget in [the analysis](FullPowers.md). Here $P$ sums squared magnitudes at $0,\pm1$. Establish the bound beyond a threshold for all parent indices or exhibit a sequence of actual violations. The ten checks are finite evidence.
- [ ] **P1-F signed correlations.** Prove $C_n\ge -D_n-S_n$ eventually for distinct prime bases. A sufficient target is $C_n+M_n\ge\delta>0$ eventually with the [linear main term](PowerPairs.md). Keep P1-F open until the arithmetic inequality is proved.
- [ ] Formalize the written diagonal and shared-base estimates to supply the two limit hypotheses of `centered_suffices`.
- [ ] **P1-F joint bound.** Prove $R+E\le B_n$ eventually for the actual weights. One sufficient estimate is $2G\le(B_n-R)p$ when $p>0$ and $h\le0$. [Gram determinant test](GammaMismatch.md)
- [ ] Formalize the eventual nonvanishing and opposite alignment at the reference width. [Written relative alignment and support obstruction](OuterFold.md)
- [ ] **P2-F. From three modes to full energy.** Control the omitted frequencies and the change of cell and kernel widths. Derive `Subexp d (FullPowers.edge d)`, or prove that estimate directly. A contraction as the kernel widens does not by itself bound the finer scale.
- [ ] **P3-F. Formalize the remaining pole argument.** Supply `riemannZeta (1/2) ≠ 0` to `full_log_regular` and formalize the Euler product differentiation and identification of the continued transform. This checks removal of a specific pole, not contraction.
- [ ] **P4-F. Complete the all-power implication.** With A1–A3 and the subexponential edge estimate, apply `FullPowers.edge_implies_rh`. A4 is unnecessary on this route.

### Alternative prime-only route

- [ ] **P1. Bound the projected endpoint and interior terms together.** Fix a calibrated width $d=1/(4a)$, $0<a<\pi$. Use the actual prime sums and keep the signs through both refinement steps. In [PrimeError.lean](PrimeError.lean), let $X$ and $Y$ be the two vectors from `gap_projected`. Write $P(Z)=\sum_{k=-1}^{1}|Z_k|^2$ and let $B_n$ be `fourBudget d n`. Prove there is an $N$ such that for every $n\ge N$,

$$
P(X)+P(Y)+2\operatorname{Re}\sum_{k=-1}^{1}X_k\overline{Y_k}\le B_n.
$$

  The stronger condition $2(P(X)+P(Y))\le B_n$ is sufficient by `projected_gap_suffices`. If that stronger bound fails, retain the exact cross term. A proof of the weak inequality gives nonincrease. A uniform contraction factor would require a fixed factor strictly below one. [Detailed analysis](PrimeError.md) · [Numerical check](check_prime_endpoint.py)

- [ ] **P2. Control omitted frequencies.** Bound the energy outside $0,\pm1$ on the same cells. If using `finite_reduction`, prove its `JumpComparison` hypotheses and control the whole finite band through $2M$ and its remainder, with a choice of $M$ valid for large cells. [Cycle estimates](PrimeCycles.md)
- [ ] **P3. Connect the quantities.** Prove a comparison from the two-step residual at widths $d,2d,4d$ to the fixed-width outgoing energy in `fresh` or `vTest`. Account for the four fine cells, offsets, frequency rescaling and the shifted support. The three-mode parent comparison alone gives no such implication. [Signed residual](PrimeError.md) · [Successive cells](GammaCells.md)
- [ ] **P4. Close one arithmetic route.** For example, prove `GammaDrift t` at a fixed $t>0$ with $d=\mathrm{gammaWidth}(t)$ and $A_n=\mathrm{cellA}(d,n)$. Find one $\delta>0$ and $N$ such that for every $n\ge N$,

$$
\mathrm{fresh}(d,n+1)+\delta\le 8\bigl(A_{n+1}-e^{-d}A_n\bigr).
$$

  This uses a different budget from P1. Lean already proves `gamma_drift_suffices` and `gamma_drift_implies_rh`. A direct proof of `vTest d` or `Subexp d (outgoing d)` could bypass P1–P4. [Gamma cells](GammaCells.lean) · [Single-function route](PrimeSingle.md)

### Analytic inputs for the arithmetic route

These items can proceed independently of P1–P4. See [ArithmeticEnergy.md](ArithmeticEnergy.md) and the structure `ContourData` in [ArithmeticGrowth.lean](ArithmeticGrowth.lean).

- [ ] **A1. Actual zeros and multiplicities.** Instantiate `ZeroPoint` with its actual multiplicity function $m$, prove positivity, and supply `Strip` for the nontrivial zeros. The width is already positive by `gamma_width_pos`.
- [ ] **A2. Summability.** Prove `Mass center m`, the convergence of $\sum_\rho m_\rho/\max(1,|\rho-1/2|)^2$, from a zero-count estimate.
- [ ] **A3. Contour remainder.** Formalize the transform, contour shift, residues and uniform tail estimate. Supply the hypotheses of `contour_of_left` or prove `Controlled d (discrepancy d - signal d m)` directly.
- [ ] **A4. Higher prime powers.** Formalize the written prime-power estimate as `Controlled d (higherPowers d)`. This separate input is needed for the prime-only route. FullPowers.edge_subexp_iff bypasses it.
- [ ] **A5. Assemble the final theorem.** Apply one proved implication using verified inputs and an unconditional arithmetic bound. Check the final theorem has type `RiemannHypothesis` with no remaining premises. Audit its axioms and run the full check script.

**Dependency check.** The forward direction from `GammaDrift` to RH needs A1–A4, positive height and the drift bound. The extra diagonal growth assumptions in `gamma_drift_iff_rh` and `v_test_iff_rh` are for the converse. Proving every converse is optional.

### Other investigations and formalization gaps

- [ ] **O1. Direct coverage.** Prove the coverage statement of `rh_iff_coverage` for every nontrivial zero, including the sign and real-axis cases, or discharge the actual horizontal sign hypotheses. The height bijection alone leaves the real part undetermined. [Original proof](ZetaLean.lean) · [Theta well](ThetaWell.md)
- [ ] **O2. Complete remainder.** Derive the required harmonic coefficients, convergence and centered odd cancellation from the actual zeta remainder. Separate cancellation in a model from an identity on the true contour. [Complete cancellation](CompleteCancellation.md) · [Collective cancellation](CollectiveCancellation.md)
- [ ] **O3. Normalization and residues.** Establish the spatial-to-spectral compatibility and individual residue alignment for the independent transform in (5.6), with nonzero channels retained. [Determinant](DeterminantTransfer.md) · [Residue test](ResidueLock.md) · [Independent normalization](IndependentNormalization.md)
- [ ] **O4. Offsets and parity.** Derive the needed correction magnitude from the actual $T_a,P_a,R_a$ terms. Parity fixes the reflected sign. The offset average still needs an argument controlling the individual coefficients. [Remainder offsets](RemainderOffsets.md)
- [ ] **O5. Zero selection.** Justify any extra curvature, time, heat and Mellin rules used for selection. Prove both necessity and sufficiency for the actual zeros. Candidate lists and sign scans do not prove completeness. [Heat cycles](HeatCycles.md) · [Uniqueness](RefinementUniqueness.md)
- [ ] **O6. Numerical certification.** If relying on scanned heights, prove the series and test-function links, certify intervals and address missed or even-multiplicity zeros. [Theorem 11 notes](README.md)
- [ ] **O7. Relative alignment.** Formalize the written prime number theorem estimate, partial summation, weighted integral and nonvanishing of the incoming leading coefficients. Instantiate `alignment_limit`. Separately establish the quantitative error rate if using `rate_suffices`. [Alignment analysis](PrimeFold.md)
- [ ] **O8. Prime-square obstruction.** Formalize the Laplace continuation and lower bound for the unprojected prime-only gap. The full-power residual and local regularity step are now separate results in FullPowers.lean. [Endpoint analysis](PrimeError.md)

## Completed stages

### Theorem 11, geometry and functional identities

Source for this section and the next two sections is [ZetaLean.lean](ZetaLean.lean). The links below give the derivations and limits of the corresponding claims.

- [x] Establish the principal half-angle bijection, stable root, periodic branches and unique parameter for each positive height. [Project overview](README.md)
- [x] Establish the strip product test, real and imaginary balance, critical-line equivalence and conditional bracket test. Prove `rh_iff_coverage`. [Source](ZetaLean.lean)
- [x] Derive midpoint locking, horizontal sign reductions and theta moment tests. **Conditional** on the stated sign or positivity inputs. [Theta well](ThetaWell.md)
- [x] Relate the Section 17.14 integral to lattice coordinates and distinguish total cancellation from odd vanishing. [Integral link](IntegralLink.md)
- [x] Derive the torus sine quotient and normalization on its stated domain. [Torus and sine](TorusSine.md)
- [x] Establish integer half-turns, even returns and changes of scale. [Even cycles](EvenCycles.md)
- [x] Connect Theorem 5 coefficients to the scaled lattice under the series hypotheses. [Theorem 5](Theorem5Cycles.md)
- [x] Check symmetric pair cancellation and compatibility of the k-sum equations. [Pairing](PairingCheck.md)
- [x] Match the half-angle units and isolate the coefficient detected by a half-turn. [Half-angle](HalfAngle.md)
- [x] Prove the normalized balance criterion and completed-function identities. [Balance](NormalizedBalance.md)
- [x] Compute endpoint residues and distinguish the bare cotangent pair from the reflected gamma factors. [Residues](EndpointResidues.md)
- [x] Prove the conditional odd cancellation and dense-refinement implications. [Cancellation](CompleteCancellation.md) · [Refined lattice](RefinedLattice.md)
- [x] Identify $m=2$ and the $\pi/4$ bisection in each harmonic cycle. Check the remaining conditions for the complete remainder. [Quarter cycles](QuarterCycles.md) · [Quarter cancellation](QuarterCancellation.md)
- [x] Derive the complementary kernel identities on their valid domain using the functional equation. [Functional kernel](FunctionalKernel.md)

### Spatial normalization, spectral transfer and cycle selection

- [x] Separate the spatial $2a$-lattice from its spectral transform. Calculate the derivative weight and reflected exponential. [Phase derivative](PhaseDerivative.md) · [Xi cancellation](XiCancellation.md)
- [x] Establish reflected pairing, collective phase identities and calibration conditions for a decaying multiplier. [Collective pairing](CollectiveCancellation.md) · [Decay](NormalizationDecay.md)
- [x] Construct signed cell rules and identify when spatial compatibility transfers to the spectral determinant. [Signed cells](SignedCells.md) · [Determinant transfer](DeterminantTransfer.md)
- [x] Reduce the interior moment condition and examine the relative quarter-turn. [Interior moments](InteriorMoments.md) · [Phase reconciliation](PhaseReconciliation.md)
- [x] Derive integer-$\pi$ resonances and the successive heat-cycle tests with their extra assumptions. [Integer cycles](IntegerPiCycles.md) · [Heat cycles](HeatCycles.md)
- [x] Prove conditional uniqueness under extra composition and scaling hypotheses. Distinguish separate refinements from the combined refinement. [Uniqueness](RefinementUniqueness.md) · [Composition](SuccessiveCompatibility.md)
- [x] Test the laws at levels 2, 3 and 6 and compose phases before integration. [Six cells](SixCellTest.md) · [Inside the integral](InsidePhase.md)

### Completion, Lemma 19 and translated offsets

- [x] Derive the polynomial completion correction and isolate the remaining logarithmic derivative residue condition. [Completion](CompletionCorrection.md) · [Residue lock](ResidueLock.md)
- [x] Distinguish the ordinary limit from the first-order pole coefficient and prove phase and scaled-limit tests for isolated modes. [Lemma 19](IndependentNormalization.md)
- [x] Account for normalization once in (5.6) and prove translated-lattice identities for arbitrary integer cell and real offset. [Independent normalization](IndependentNormalization.md)
- [x] Compute the offset average, reflected parity and relative phase conditions, including the gamma calibration and minus-$\pi$ test. [Offset analysis](RemainderOffsets.md)
- [x] Establish full-window resonance $L(2a)=n\pi$ and the implications for a candidate height. [Full-window cycles](IntegerPiCycles.md)

### Arithmetic and energy reductions

- [x] [NormalizedEnergy.lean](NormalizedEnergy.lean) — Prove the translated-cell energy criterion and the conditional equivalence for a complete signal and its tail. Exhibit why evenness is insufficient. [Analysis](NormalizedEnergy.md)
- [x] [ArithmeticGrowth.lean](ArithmeticGrowth.lean) — Define the pole and prime-power discrepancy, prove the residue cancellation and finite prime identity, and derive the growth rate and RH criteria under the stated inputs. [Analysis](ArithmeticEnergy.md)
- [x] [PrimeRefinement.lean](PrimeRefinement.lean) — Derive the second-difference primitive, nested refinement, triangle averaging and two-scale pole cancellation. [Analysis](PrimeRefinement.md)
- [x] [PrimeCrossTerms.lean](PrimeCrossTerms.lean) — Separate the diagonal and signed ordered pairs. Prove the diagonal bound and conditional dominance criterion. Show that averaging laws alone are insufficient. [Analysis](PrimeCrossTerms.md)
- [x] [PrimeJoint.lean](PrimeJoint.lean) — Control three translated errors by four cell energies and prove the conditional joint criterion. [Analysis](PrimeJoint.md)
- [x] [PrimeCorrelation.lean](PrimeCorrelation.lean) — Keep the exact correlations, factor the residual into incoming and outgoing edges, and derive the dominance threshold. [Analysis](PrimeCorrelation.md)
- [x] [PrimeSingle.lean](PrimeSingle.lean) — Reduce to the one-function test, prove `v_subexp_of_test` and conditional RH implications, and identify the extra premise for the converse. [Analysis](PrimeSingle.md)
- [x] [PrimeScale.lean](PrimeScale.lean) — Prove normalized dyadic composition, mean-square transport and a counterexample to universal same-window monotonicity. [Analysis](PrimeScale.md)
- [x] [PrimeLoss.lean](PrimeLoss.lean) — Prove nonnegative cycle losses, the accumulated loss identity and the exact remainder at arbitrary depth. The loss fraction alone does not close the bound. [Analysis](PrimeLoss.md)
- [x] [PrimeShift.lean](PrimeShift.lean) — Separate carried and entering energy, derive one-step and weighted tests, and prove `fresh_iff_control`. [Analysis](GammaCells.md)
- [x] [GammaCells.lean](GammaCells.lean) — Identify the calibrated lattice width and retention, prove unit phase and energy transport, and link the drift hypothesis to the existing implication. [Analysis](GammaCells.md)
- [x] [PrimeCycles.lean](PrimeCycles.lean) — Prove Parseval for the entering profiles, all-cycle equivalences, finite bands, conditional jump bounds and finite reduction. [Analysis](PrimeCycles.md)

### Folding, prime entry and three-scale errors

- [x] [PrimeFold.lean](PrimeFold.lean) — Prove the principal power $(-1)^i=e^{-\pi}$, reciprocal edges, unique midpoint, sibling ratio and normalized subdivision invariant. [Analysis](PrimeFold.md)
- [x] Derive the complementary shares, exact Fourier split and low-mode budget. Prove pointwise sign preservation and nonnegative total folded interference. [Sign check](check_fold_sign.py)
- [x] Derive transfer of the mean and first two frequencies, including half-frequency samples, inherited shares and the exact loss identity. [Transfer check](check_fold_transfer.py)
- [x] Double kernel and cell simultaneously. Prove the five-term interaction, its frequency multiplier, high-frequency suppression under the stated bounds and the calibrated cell-zero counterexample. [Joint check](check_fold_joint.py)
- [x] Prove uniqueness of exact right-edge midpoint contact at fixed width, the outer prime ramps, their sign reversal across widths and the retained-prime cross-term threshold. [Entry check](check_fold_entries.py)
- [x] Split the actual finite prime support and separate radial and phase errors. Prove `alignment_limit` from scaled limits and `rate_suffices` from a quantitative estimate. [Analysis](PrimeFold.md)
- [x] [PrimeError.lean](PrimeError.lean) — Express the signed prime discrepancy by a finite sum and a second difference, then factor two five-term steps through four adjacent samples. [Analysis](PrimeError.md)
- [x] Establish exact interior cancellation for the reciprocal weights, the correction in the original average, and the signed three-scale projection criterion. [Three-scale check](check_prime_error.py)
- [x] Prove the endpoint ratio and energy recurrence, conditional geometric decay and the equivalence of bounded endpoint and outgoing energies. `endpoint_iff_rh` still requires the contour and higher-power inputs.
- [x] Project the endpoint gap and correction together. Prove `projected_gap_test` and `projected_gap_suffices`. The latter supplies the implication used in P1. [Endpoint check](check_prime_endpoint.py)

### Restored prime powers

[FullPowers.lean](FullPowers.lean) · [Detailed analysis](FullPowers.md) · [Independent Fourier comparison](check_full_powers.py)

- [x] Restore every $p^k$ with weight $\log p$ exactly once. Prove `restore`, `residual_restore` and `density_cancel`.
- [x] Prove the dyadic triangle identity, reciprocal edge identity, five-term step and composition through $d,2d,4d$ for the restored distribution.
- [x] Prove the weighted cancellation, unweighted correction and exact projection for the complete prime-power residual.
- [x] Prove the contraction criterion and sufficient implication. The premise remains open in P1-F.
- [x] Prove the zero-residue limit for the shifted full logarithmic derivative **given nonvanishing at one half**. See P3-F.
- [x] Prove that slow translation modes can grow through both steps. The written smooth-density example shows the limitation of symmetry alone.
- [x] Prove the full outgoing subexponential criterion under `ContourData` without a separate higher-power energy hypothesis.

### Signed correlations of prime powers

[PowerPairs.lean](PowerPairs.lean) · [Detailed analysis](PowerPairs.md) · [Numerical checks](check_power_pairs.py)

- [x] For $d>0$, expand the actual Fourier coefficients using a common finite cutoff for the four children and parent.
- [x] Split the exact signed margin into the diagonal $D_n$, different powers of one prime $S_n$ and different bases $C_n$. Prove `base_test` and `eventual_pair_test`.
- [x] **Conditional.** Prove `centered_suffices` given $D_n-M_n\to0$, $S_n\to0$ and an eventual fixed positive lower bound on $C_n+M_n$.

### Gamma calibration and joint mismatch

[GammaMismatch.lean](GammaMismatch.lean) · [Detailed analysis](GammaMismatch.md) · [Numerical verification](check_gamma_mismatch.py)

- [x] Split the actual parent into inner and outer contributions and prove the joint energy identity including zero vectors.
- [x] Prove that the common Gamma phase preserves both costs and that the calibrated joint comparison is equivalent to P1-F. Relate the comparison to the signed distinct-prime test.
- [x] **Conditional.** Bound angular cost by the Gram determinant for nonpositive inner product. Derive eventual contraction from the three explicit hypotheses of `eventual_gram`.

### Evidence that has a different status

| Finding | Evidence | Remaining limitation |
|---|---|---|
| Relative magnitude agreement and phase opposition for $k=0,\pm1$ | [Written prime number theorem argument](PrimeFold.md) | The scaled limits are inputs in Lean. Relative convergence alone does not control absolute energy. |
| Nonvanishing RMS endpoint gap in the prime-only model | [Written prime-square argument](PrimeError.md) | The continuation and lower bound remain outside Lean. A raw gap tending to zero is not the current target. |
| 31 of 31 tested simultaneous comparisons decreased | [Finite prime calculations](check_fold_joint.py) | A separate calibrated counterexample rules out a universal statement including the initial cell. |
| Ten three-scale upper bounds reached at most 10.69% of the fine average | [Numerical check](check_prime_error.py) | This measures two translated groups on a finite sample. |
| Ten projected endpoint upper bounds reached at most 3.32% | [Numerical check](check_prime_endpoint.py) | This measures the gap and interior correction on the same sample. An eventual bound is still needed. |
| The restored upper bound reached at most 0.165% of the full fine average in ten cells | [All-power test](check_full_powers.py) | Both the numerator and denominator change. P1-F is open. |
| The restored logarithmic derivative lacks the prime-square subtraction pole | [Analytical derivation](FullPowers.md) | The local limit in Lean has a nonvanishing hypothesis. |
| A smooth oscillatory comparison measure violates eventual contraction | [Slow-mode example](FullPowers.md) | This rules out a deduction from the identities alone. It is not the prime-power measure. |
| $D_n=M_n+O_d(T^{-2})$ and $S_n=O_d(e^{-T})$ for $T=8dn$ | [Written estimates](PowerPairs.md) | The slope is positive for $0<d\le1/6$. Formalizing the estimates remains open. |
| All ten signed margins positive and distinct-base sums negative | [Pair checks](check_power_pairs.py) | Finite evidence at $d=1/(2\pi)$. |
| Relative alignment at the reference width and a reweighted prime-support obstruction | [Written proof](OuterFold.md) · [Sensitivity test](check_outer_fold.py) | The reweighted distribution differs from the actual von Mangoldt weights. P1-F remains open. |
| Joint cost and sufficient Gram bound below budget on 17 cells across four calibrations | [Numerical tests](check_gamma_mismatch.py) | Finite floating-point evidence only. |

## Verification

The source tree contains **18 modules, 931 named theorems and lemmas, and 787 explicit axiom reports**. Reports are selected checks and do not measure how close the project is to proving RH. Definitions and numerical tests are excluded from the declaration count.

On 16 December 2026, Lean compiled GammaMismatch against existing compiled dependencies. A combined Lean.CollectAxioms audit of 930 public declarations and the private helper punctured_open returned only propext, Classical.choice and Quot.sound. This checks dependencies of the statements and leaves explicit hypotheses in place. A clean rebuild was not performed.

| Module | Named theorems and lemmas | Source axiom reports |
|---|---:|---:|
| [ZetaLean](ZetaLean.lean) | 537 | 473 |
| [NormalizedEnergy](NormalizedEnergy.lean) | 24 | 7 |
| [ArithmeticGrowth](ArithmeticGrowth.lean) | 23 | 8 |
| [PrimeRefinement](PrimeRefinement.lean) | 19 | 10 |
| [PrimeCrossTerms](PrimeCrossTerms.lean) | 22 | 15 |
| [PrimeJoint](PrimeJoint.lean) | 10 | 8 |
| [PrimeCorrelation](PrimeCorrelation.lean) | 14 | 13 |
| [PrimeSingle](PrimeSingle.lean) | 16 | 13 |
| [PrimeScale](PrimeScale.lean) | 22 | 14 |
| [PrimeLoss](PrimeLoss.lean) | 18 | 13 |
| [PrimeShift](PrimeShift.lean) | 12 | 12 |
| [GammaCells](GammaCells.lean) | 10 | 9 |
| [PrimeCycles](PrimeCycles.lean) | 25 | 24 |
| [PrimeFold](PrimeFold.lean) | 78 | 76 |
| [PrimeError](PrimeError.lean) | 51 | 42 |
| [FullPowers](FullPowers.lean) | 24 | 24 |
| [PowerPairs](PowerPairs.lean) | 14 | 14 |
| [GammaMismatch](GammaMismatch.lean) | 12 | 12 |
| **Total** | **931** | **787** |

### Updating this checklist

- [ ] After a proof change, run [check.cmd](check.cmd) from the project directory and inspect each axiom report. See [verification instructions](README.md#verification) for the pinned toolchain.
- [ ] For each new result, record its exact hypotheses, link the Lean declaration and dedicated analysis, and update the corresponding task. Keep numerical evidence separate.
- [ ] Refresh the module totals, declaration links and audit date. Keep the README summary short and link to this file.

## Declaration index

Expand any module for links to its named theorems and lemmas in source order. Line links refer to the source snapshot above. The index includes helper lemmas and counterexamples as well as the main implications.

<details>
<summary>ZetaLean.lean — 537 declarations</summary>

- [`root_pos`](ZetaLean.lean#L28) · [`root_eq`](ZetaLean.lean#L34) · [`stable_root`](ZetaLean.lean#L39) · [`c_pos`](ZetaLean.lean#L47) · [`height_pos`](ZetaLean.lean#L50) · [`decreasing`](ZetaLean.lean#L53)
- [`principal_mem`](ZetaLean.lean#L64) · [`c_principal`](ZetaLean.lean#L69) · [`roundtrip`](ZetaLean.lean#L73) · [`inverse`](ZetaLean.lean#L76) · [`unique_parameter`](ZetaLean.lean#L79) · [`periodic`](ZetaLean.lean#L83)
- [`branches`](ZetaLean.lean#L87) · [`excluded_branch`](ZetaLean.lean#L93) · [`line_re`](ZetaLean.lean#L109) · [`line_im`](ZetaLean.lean#L110) · [`eta_zero_iff`](ZetaLean.lean#L112) · [`balance`](ZetaLean.lean#L124)
- [`residual`](ZetaLean.lean#L128) · [`zeta_lattice_iff`](ZetaLean.lean#L132) · [`rh_iff_coverage`](ZetaLean.lean#L148) · [`bracket`](ZetaLean.lean#L167) · [`strip_balance`](ZetaLean.lean#L182) · [`angle_bounds`](ZetaLean.lean#L196)
- [`kernel_algebra`](ZetaLean.lean#L200) · [`factor_bound`](ZetaLean.lean#L215) · [`midpoint_lock`](ZetaLean.lean#L233) · [`lock_range`](ZetaLean.lean#L255) · [`balance_to_lock_iff`](ZetaLean.lean#L269) · [`stationary_at_zero`](ZetaLean.lean#L282)
- [`balance_to_lock_of_positive`](ZetaLean.lean#L293) · [`factor_anti`](ZetaLean.lean#L305) · [`phi_weight`](ZetaLean.lean#L314) · [`sign_reduction`](ZetaLean.lean#L335) · [`moment_positive`](ZetaLean.lean#L353) · [`theta_scalar_test`](ZetaLean.lean#L360)
- [`harmonic_eval`](ZetaLean.lean#L376) · [`reflected_eval`](ZetaLean.lean#L391) · [`reflected_lock`](ZetaLean.lean#L397) · [`ratio_eq`](ZetaLean.lean#L407) · [`integral_height`](ZetaLean.lean#L410) · [`integral_coordinates`](ZetaLean.lean#L414)
- [`integral_phi_iff`](ZetaLean.lean#L421) · [`integral_lattice`](ZetaLean.lean#L425) · [`integral_zeta_iff`](ZetaLean.lean#L429) · [`centered_odd`](ZetaLean.lean#L440) · [`cancellation_all`](ZetaLean.lean#L444) · [`centered_sample`](ZetaLean.lean#L448)
- [`cancellation_without_odd_vanishing`](ZetaLean.lean#L452) · [`torus_div_sin`](ZetaLean.lean#L467) · [`torus_height_readout`](ZetaLean.lean#L471) · [`torus_odd_ratio`](ZetaLean.lean#L478) · [`torus_normalized`](ZetaLean.lean#L486) · [`unit_even_forces_linear`](ZetaLean.lean#L495)
- [`unit_even_quotient_gap`](ZetaLean.lean#L503) · [`unit_even_excludes_harmonic`](ZetaLean.lean#L518) · [`log_from_quotient`](ZetaLean.lean#L540) · [`log_harmonic`](ZetaLean.lean#L545) · [`log_cancellation`](ZetaLean.lean#L549) · [`log_lock`](ZetaLean.lean#L556)
- [`cycle_phase`](ZetaLean.lean#L567) · [`cycle_node`](ZetaLean.lean#L571) · [`cycle_return_iff`](ZetaLean.lean#L578) · [`even_cycle_exists`](ZetaLean.lean#L595) · [`cycle_integral`](ZetaLean.lean#L608) · [`scale_reflection`](ZetaLean.lean#L622)
- [`scale_order`](ZetaLean.lean#L627) · [`scale_midpoint`](ZetaLean.lean#L632) · [`scale_lattice`](ZetaLean.lean#L636) · [`scale_integral`](ZetaLean.lean#L644) · [`scale_phase`](ZetaLean.lean#L648) · [`scale_reflected`](ZetaLean.lean#L653)
- [`scaled_zeta_iff`](ZetaLean.lean#L658) · [`scaled_sample_pair`](ZetaLean.lean#L665) · [`scaled_full_return`](ZetaLean.lean#L673) · [`cycle_cosine_pair`](ZetaLean.lean#L697) · [`pole_projection`](ZetaLean.lean#L706) · [`t5_cycle_projection`](ZetaLean.lean#L716)
- [`t5_full_return`](ZetaLean.lean#L727) · [`t5_scaled_iff`](ZetaLean.lean#L737) · [`t5_origin_even_iff`](ZetaLean.lean#L747) · [`even_tail_obstruction`](ZetaLean.lean#L756) · [`ksum_forced_kernel`](ZetaLean.lean#L770) · [`cotPair_line`](ZetaLean.lean#L787)
- [`ksum_incompatible`](ZetaLean.lean#L796) · [`ksum_modulus`](ZetaLean.lean#L808) · [`ksum_pair_iff`](ZetaLean.lean#L814) · [`half_angle_integral`](ZetaLean.lean#L829) · [`half_angle_coeff`](ZetaLean.lean#L836) · [`t5_every_node_iff`](ZetaLean.lean#L844)
- [`half_angle_height_iff`](ZetaLean.lean#L859) · [`t5_height_test`](ZetaLean.lean#L873) · [`half_ksum`](ZetaLean.lean#L882) · [`normalized_unique`](ZetaLean.lean#L893) · [`normalized_height`](ZetaLean.lean#L909) · [`balanced_cosine`](ZetaLean.lean#L915)
- [`normalized_midpoint_iff`](ZetaLean.lean#L921) · [`angular_odd`](ZetaLean.lean#L932) · [`normalized_t5`](ZetaLean.lean#L937) · [`t5_shift`](ZetaLean.lean#L944) · [`entireXi_agrees`](ZetaLean.lean#L961) · [`entireXi_diff`](ZetaLean.lean#L968)
- [`xi_endpoint_regular`](ZetaLean.lean#L973) · [`endpoint_integrand_regular`](ZetaLean.lean#L979) · [`single_wave_forces_zero_sine`](ZetaLean.lean#L998) · [`quotient_limit`](ZetaLean.lean#L1030) · [`ResidueLimit.times`](ZetaLean.lean#L1042) · [`cot_quot`](ZetaLean.lean#L1052)
- [`denom_slope`](ZetaLean.lean#L1056) · [`bare_residues`](ZetaLean.lean#L1066) · [`xiSlope_opposite`](ZetaLean.lean#L1087) · [`contour_residues`](ZetaLean.lean#L1106) · [`gamma_cot_link`](ZetaLean.lean#L1119) · [`realMode_eq`](ZetaLean.lean#L1138)
- [`projected_balance`](ZetaLean.lean#L1147) · [`projected_unique`](ZetaLean.lean#L1159) · [`half_pi_no_weight`](ZetaLean.lean#L1167) · [`endpoint_odd`](ZetaLean.lean#L1175) · [`complete_cancel_iff`](ZetaLean.lean#L1186) · [`cycle_tail_iff`](ZetaLean.lean#L1193)
- [`mode_cycle_cancel`](ZetaLean.lean#L1207) · [`forced_tail_samples`](ZetaLean.lean#L1211) · [`first_half_turn`](ZetaLean.lean#L1217) · [`original_grid_test`](ZetaLean.lean#L1227) · [`example_shape`](ZetaLean.lean#L1244) · [`example_mode`](ZetaLean.lean#L1254)
- [`scaled_grid_insufficient`](ZetaLean.lean#L1261) · [`zero_sum_test`](ZetaLean.lean#L1271) · [`t5_origin_symmetry`](ZetaLean.lean#L1288) · [`joint_rigidity`](ZetaLean.lean#L1298) · [`refinement_unique`](ZetaLean.lean#L1338) · [`refined_iff_global`](ZetaLean.lean#L1363)
- [`refined_iff_reflection`](ZetaLean.lean#L1372) · [`refined_iff_period`](ZetaLean.lean#L1388) · [`refined_first_test`](ZetaLean.lean#L1398) · [`refined_mode_iff`](ZetaLean.lean#L1405) · [`cycle_refinement_counterexample`](ZetaLean.lean#L1413) · [`refined_other_terms`](ZetaLean.lean#L1420)
- [`refined_zero_sum`](ZetaLean.lean#L1427) · [`wave_projection`](ZetaLean.lean#L1437) · [`integral_projection`](ZetaLean.lean#L1449) · [`refinement_H3`](ZetaLean.lean#L1474) · [`nonzero_midpoint_blocks_refinements`](ZetaLean.lean#L1493) · [`mode_residual`](ZetaLean.lean#L1507)
- [`bisect_phase`](ZetaLean.lean#L1519) · [`quarter_repeat`](ZetaLean.lean#L1526) · [`quarter_product`](ZetaLean.lean#L1539) · [`bisect_kernel`](ZetaLean.lean#L1555) · [`principal_cos_ne`](ZetaLean.lean#L1564) · [`zero_quarter_cycles`](ZetaLean.lean#L1582)
- [`quarter_factor`](ZetaLean.lean#L1600) · [`quarter_height`](ZetaLean.lean#L1620) · [`quarter_detect`](ZetaLean.lean#L1638) · [`bare_pair_quarter`](ZetaLean.lean#L1646) · [`quarter_zero_sum_iff`](ZetaLean.lean#L1659) · [`quarter_compensation_iff`](ZetaLean.lean#L1673)
- [`t5_quarter_spectrum`](ZetaLean.lean#L1684) · [`t5_quarter_cancel_iff`](ZetaLean.lean#L1707) · [`quarter_grid_insufficient`](ZetaLean.lean#L1722) · [`quarter_split_obstruction`](ZetaLean.lean#L1742) · [`fe_cosine`](ZetaLean.lean#L1762) · [`fe_sine`](ZetaLean.lean#L1767)
- [`figure_one_pair`](ZetaLean.lean#L1774) · [`fe_zero_obstruction`](ZetaLean.lean#L1782) · [`scaled_cot_fe`](ZetaLean.lean#L1791) · [`variable_pair_fe`](ZetaLean.lean#L1802) · [`phase2_lattice`](ZetaLean.lean#L1824) · [`window2_normalized`](ZetaLean.lean#L1834)
- [`phase_derivative_odd`](ZetaLean.lean#L1847) · [`odd_phase_weight`](ZetaLean.lean#L1858) · [`phase_weight_parts`](ZetaLean.lean#L1872) · [`derivative_spectral_term`](ZetaLean.lean#L1897) · [`xiSlope_reflect`](ZetaLean.lean#L1920) · [`phase_xi_even`](ZetaLean.lean#L1933)
- [`phase_ratio_test`](ZetaLean.lean#L1939) · [`phase_interpolation_obstruction`](ZetaLean.lean#L1949) · [`xiPhase_reflect`](ZetaLean.lean#L1968) · [`xiSegment_reflect`](ZetaLean.lean#L1979) · [`xiSegment_limit`](ZetaLean.lean#L1994) · [`zeroWave_pair`](ZetaLean.lean#L2005)
- [`zeroWave_pair_test`](ZetaLean.lean#L2014) · [`xi_zero_reflected`](ZetaLean.lean#L2030) · [`xi_remainder_test`](ZetaLean.lean#L2038) · [`xi_interpolation_cancel`](ZetaLean.lean#L2056) · [`phaseWeight_conj`](ZetaLean.lean#L2082) · [`zeroWave_partner`](ZetaLean.lean#L2096)
- [`spectralCut_phase`](ZetaLean.lean#L2109) · [`spectrum_limit_phase`](ZetaLean.lean#L2122) · [`spatialPhase_separate`](ZetaLean.lean#L2134) · [`collective_balance_iff`](ZetaLean.lean#L2146) · [`collective_remainder_iff`](ZetaLean.lean#L2164) · [`collective_real_value`](ZetaLean.lean#L2185)
- [`collective_quarter_real`](ZetaLean.lean#L2196) · [`smoothN_product`](ZetaLean.lean#L2220) · [`smoothN_midpoint`](ZetaLean.lean#L2236) · [`imaginary_pair_real`](ZetaLean.lean#L2248) · [`pairSize_strict`](ZetaLean.lean#L2260) · [`pairSize_gap`](ZetaLean.lean#L2276)
- [`gaussianMass_pos`](ZetaLean.lean#L2292) · [`calibrated_gap`](ZetaLean.lean#L2297) · [`gap_limit_ne_zero`](ZetaLean.lean#L2304) · [`two_sample_mix`](ZetaLean.lean#L2321) · [`tail_preserves_gap`](ZetaLean.lean#L2325) · [`cell_midpoint`](ZetaLean.lean#L2350)
- [`cell_even`](ZetaLean.lean#L2356) · [`cell_sign`](ZetaLean.lean#L2363) · [`cell_derivative`](ZetaLean.lean#L2370) · [`cell_phase`](ZetaLean.lean#L2385) · [`cell_node`](ZetaLean.lean#L2395) · [`cell_integral`](ZetaLean.lean#L2406)
- [`cell_two_three`](ZetaLean.lean#L2419) · [`cell_compatibility`](ZetaLean.lean#L2427) · [`all_cell_obstruction`](ZetaLean.lean#L2435) · [`gaussShift_pos`](ZetaLean.lean#L2457) · [`signedMass_pos`](ZetaLean.lean#L2468) · [`exact_row_transfer`](ZetaLean.lean#L2483)
- [`cell_transfer_defect`](ZetaLean.lean#L2491) · [`spectral_defect_iff`](ZetaLean.lean#L2499) · [`spectral_mix_iff`](ZetaLean.lean#L2504) · [`spatial_kernel_transfer_iff`](ZetaLean.lean#L2516) · [`spectral_minor_sum`](ZetaLean.lean#L2539) · [`crossMode_negative`](ZetaLean.lean#L2551)
- [`spectral_det_negative`](ZetaLean.lean#L2561) · [`determinant_tail_bound`](ZetaLean.lean#L2585) · [`finite_interior_parts`](ZetaLean.lean#L2608) · [`finite_interior_zero_iff`](ZetaLean.lean#L2619) · [`interior_line_im`](ZetaLean.lean#L2629) · [`interior_resonance`](ZetaLean.lean#L2650)
- [`interior_two_modes`](ZetaLean.lean#L2671) · [`universal_transfer_iff`](ZetaLean.lean#L2675) · [`lock_product`](ZetaLean.lean#L2708) · [`lock_components`](ZetaLean.lean#L2714) · [`lock_cell_integral`](ZetaLean.lean#L2721) · [`lock_derivative`](ZetaLean.lean#L2747)
- [`lock_spectral_weight`](ZetaLean.lean#L2756) · [`lock_Pf_Re`](ZetaLean.lean#L2762) · [`lock_mix_value`](ZetaLean.lean#L2770) · [`lock_mix_silent`](ZetaLean.lean#L2780) · [`turn_lattice_step`](ZetaLean.lean#L2801) · [`first_step_even_harmonic`](ZetaLean.lean#L2808)
- [`turnQ_identity`](ZetaLean.lean#L2815) · [`turn_preserves_profile`](ZetaLean.lean#L2821) · [`turn_plus_silent`](ZetaLean.lean#L2827) · [`turn_weight_neg`](ZetaLean.lean#L2832) · [`lockTotal_deriv`](ZetaLean.lean#L2844) · [`rephased_nonzero`](ZetaLean.lean#L2853)
- [`common_phase_iff`](ZetaLean.lean#L2866) · [`two_outputs`](ZetaLean.lean#L2871) · [`matched_outputs`](ZetaLean.lean#L2875) · [`resonance_real_zero`](ZetaLean.lean#L2899) · [`resonance_imag`](ZetaLean.lean#L2916) · [`integer_pi_resonance`](ZetaLean.lean#L2938)
- [`third_cycle`](ZetaLean.lean#L2950) · [`ten_pi_resonance`](ZetaLean.lean#L2957) · [`third_height`](ZetaLean.lean#L2963) · [`third_height_ne_frequency`](ZetaLean.lean#L2967) · [`cycle_angle_readout`](ZetaLean.lean#L2981) · [`cycle_gamma_test`](ZetaLean.lean#L2988)
- [`order_pos`](ZetaLean.lean#L3021) · [`sampled_bounds`](ZetaLean.lean#L3023) · [`sampled_angle_limit`](ZetaLean.lean#L3037) · [`sampled_height_limit`](ZetaLean.lean#L3050) · [`cycle_zero_limit_iff`](ZetaLean.lean#L3063) · [`cycle_mid_angle`](ZetaLean.lean#L3083)
- [`cycle_heat_eq`](ZetaLean.lean#L3098) · [`heat_window_eq`](ZetaLean.lean#L3108) · [`heat_score_identity`](ZetaLean.lean#L3116) · [`heat_score_one_iff`](ZetaLean.lean#L3122) · [`heat_refinement_limit`](ZetaLean.lean#L3140) · [`heat_successive_gap`](ZetaLean.lean#L3148)
- [`heat_cycle_selection`](ZetaLean.lean#L3153) · [`cycle_curvature`](ZetaLean.lean#L3170) · [`cycle_steps_limit`](ZetaLean.lean#L3185) · [`cycle_heat_reciprocal`](ZetaLean.lean#L3194) · [`cycle_heat_top`](ZetaLean.lean#L3204) · [`heat_dilate`](ZetaLean.lean#L3216)
- [`heat_scale_unique`](ZetaLean.lean#L3225) · [`rate_unique`](ZetaLean.lean#L3240) · [`character_exp`](ZetaLean.lean#L3264) · [`mellin_weight_unique`](ZetaLean.lean#L3283) · [`mixed_heat_reciprocal`](ZetaLean.lean#L3305) · [`mixed_heat_top`](ZetaLean.lean#L3315)
- [`bent_reflection`](ZetaLean.lean#L3324) · [`bent_not_additive`](ZetaLean.lean#L3327) · [`bent_weight_reflection`](ZetaLean.lean#L3332) · [`phase_grid_shift`](ZetaLean.lean#L3338) · [`symmetric_stencil`](ZetaLean.lean#L3346) · [`normalized_generator`](ZetaLean.lean#L3351)
- [`mixed_refines`](ZetaLean.lean#L3366) · [`mixed_not_semigroup`](ZetaLean.lean#L3372) · [`bent_weight_differs`](ZetaLean.lean#L3387) · [`mixed_has_sum`](ZetaLean.lean#L3393) · [`heat_reciprocal_standard`](ZetaLean.lean#L3402) · [`mode_exponential`](ZetaLean.lean#L3408)
- [`cycle_damping_unique`](ZetaLean.lean#L3443) · [`fold_mn`](ZetaLean.lean#L3496) · [`adjacent_fixed`](ZetaLean.lean#L3502) · [`integer_blocks`](ZetaLean.lean#L3509) · [`time_from_adjacent`](ZetaLean.lean#L3519) · [`spectral_from_adjacent`](ZetaLean.lean#L3548)
- [`square_response`](ZetaLean.lean#L3576) · [`clock_from_cells`](ZetaLean.lean#L3580) · [`clock_mn`](ZetaLean.lean#L3586) · [`linear_clock_also_composes`](ZetaLean.lean#L3588) · [`fold_path_insufficient`](ZetaLean.lean#L3592) · [`nested_nodes`](ZetaLean.lean#L3599)
- [`embedded_node`](ZetaLean.lean#L3603) · [`first_from_two`](ZetaLean.lean#L3612) · [`time_from_two`](ZetaLean.lean#L3637) · [`spectral_from_two`](ZetaLean.lean#L3649) · [`row_transfer_iff`](ZetaLean.lean#L3664) · [`spatial_without_transfer`](ZetaLean.lean#L3674)
- [`lattice_clock`](ZetaLean.lean#L3680) · [`mellin_from_rows`](ZetaLean.lean#L3687) · [`damping_from_rows`](ZetaLean.lean#L3695) · [`six_half`](ZetaLean.lean#L3745) · [`six_primitive`](ZetaLean.lean#L3751) · [`six_profile`](ZetaLean.lean#L3762)
- [`six_derivative`](ZetaLean.lean#L3771) · [`six_spatial`](ZetaLean.lean#L3780) · [`six_mass`](ZetaLean.lean#L3794) · [`six_mass_values`](ZetaLean.lean#L3816) · [`six_cos_int`](ZetaLean.lean#L3840) · [`six_pair`](ZetaLean.lean#L3855)
- [`six_signal`](ZetaLean.lean#L3874) · [`six_signal_even`](ZetaLean.lean#L3901) · [`six_signal_values`](ZetaLean.lean#L3907) · [`six_ratios`](ZetaLean.lean#L3922) · [`six_folds`](ZetaLean.lean#L3941) · [`six_weighted_failure`](ZetaLean.lean#L3947)
- [`six_offset_failure`](ZetaLean.lean#L3963) · [`six_mode_failure`](ZetaLean.lean#L3980) · [`six_phase_fixed`](ZetaLean.lean#L3990) · [`six_cont`](ZetaLean.lean#L4000) · [`six_row`](ZetaLean.lean#L4004) · [`six_actual_row`](ZetaLean.lean#L4018)
- [`six_weighted_cell`](ZetaLean.lean#L4028) · [`six_first_cell`](ZetaLean.lean#L4061) · [`six_normalized`](ZetaLean.lean#L4079) · [`six_weighted_236`](ZetaLean.lean#L4094) · [`inside_phase_eq`](ZetaLean.lean#L4134) · [`inside_nested`](ZetaLean.lean#L4144)
- [`inside_weight_eq`](ZetaLean.lean#L4152) · [`inside_shared_row`](ZetaLean.lean#L4157) · [`inside_signal_eq`](ZetaLean.lean#L4165) · [`inside_harmonics`](ZetaLean.lean#L4169) · [`inside_three_row`](ZetaLean.lean#L4174) · [`inside_nontrivial`](ZetaLean.lean#L4182)
- [`inside_cell_eq`](ZetaLean.lean#L4191) · [`inside_cell_negative`](ZetaLean.lean#L4201) · [`inside_scaling_failure`](ZetaLean.lean#L4206) · [`inside_not_multiplicative`](ZetaLean.lean#L4213) · [`phased_primitive_cell`](ZetaLean.lean#L4220) · [`phased_primitive_grid`](ZetaLean.lean#L4246)
- [`inside_curvature`](ZetaLean.lean#L4256) · [`inside_curvature_scale`](ZetaLean.lean#L4270) · [`phase_damping_eq`](ZetaLean.lean#L4278) · [`phase_damping_scale`](ZetaLean.lean#L4284) · [`phase_damping_limit`](ZetaLean.lean#L4291) · [`phase_damping_sum`](ZetaLean.lean#L4296)
- [`pole_factor_deriv`](ZetaLean.lean#L4328) · [`xi_product_deriv`](ZetaLean.lean#L4332) · [`completion_correction_eq`](ZetaLean.lean#L4341) · [`completion_correction_line`](ZetaLean.lean#L4351) · [`xi_punctured_nonzero`](ZetaLean.lean#L4359) · [`completion_correction_limit`](ZetaLean.lean#L4369)
- [`correction_no_residue`](ZetaLean.lean#L4381) · [`xi_simple_pole_limit`](ZetaLean.lean#L4387) · [`xi_only_endpoint`](ZetaLean.lean#L4393) · [`completion_pole_pair`](ZetaLean.lean#L4396) · [`completion_split`](ZetaLean.lean#L4404) · [`scaled_xi_residue`](ZetaLean.lean#L4411)
- [`correction_grid_from_slopes`](ZetaLean.lean#L4427) · [`six_primitive_transform`](ZetaLean.lean#L4435) · [`xi_only_transform_remainder`](ZetaLean.lean#L4456) · [`six_derivative_transform`](ZetaLean.lean#L4462) · [`six_explicit_integrand`](ZetaLean.lean#L4478) · [`corrected_synthesis_mode`](ZetaLean.lean#L4487)
- [`centered_fourier_analysis`](ZetaLean.lean#L4499) · [`analysis_frequency_iff`](ZetaLean.lean#L4508) · [`same_variable_obstruction`](ZetaLean.lean#L4523) · [`six_formula_ratio_iff`](ZetaLean.lean#L4536) · [`correction_lock_iff`](ZetaLean.lean#L4569) · [`correction_pair`](ZetaLean.lean#L4574)
- [`xi_order_residue`](ZetaLean.lean#L4579) · [`lambda_same_residue`](ZetaLean.lean#L4616) · [`six_moment_cont`](ZetaLean.lean#L4637) · [`pair_residues`](ZetaLean.lean#L4647) · [`sin_moment_relation`](ZetaLean.lean#L4683) · [`moment_expansion`](ZetaLean.lean#L4716)
- [`moment_polynomial`](ZetaLean.lean#L4732) · [`center_sq_im`](ZetaLean.lean#L4750) · [`jump_ne_offline`](ZetaLean.lean#L4755) · [`moment_ne_offline`](ZetaLean.lean#L4765) · [`residue_skew_identity`](ZetaLean.lean#L4782) · [`residue_skew_lock`](ZetaLean.lean#L4797)
- [`residue_formula56_iff`](ZetaLean.lean#L4813) · [`moment_reflection`](ZetaLean.lean#L4821) · [`reflected_skew`](ZetaLean.lean#L4837) · [`conjugate_skew`](ZetaLean.lean#L4844) · [`candidate56_reflection`](ZetaLean.lean#L4851) · [`remainder_reflection`](ZetaLean.lean#L4857)
- [`candidate56_ratio`](ZetaLean.lean#L4873) · [`strip_zero_xi`](ZetaLean.lean#L4881) · [`nonreal_zero_test`](ZetaLean.lean#L4887) · [`continuous_numerator_lock`](ZetaLean.lean#L4896) · [`continuous_numerator_silent`](ZetaLean.lean#L4905) · [`lambda_residue_lock`](ZetaLean.lean#L4919)
- [`correction_pair_refinement`](ZetaLean.lean#L4925) · [`reflected_pair_not_lock`](ZetaLean.lean#L4930) · [`window_fourier_cont`](ZetaLean.lean#L4974) · [`regular_residue_zero`](ZetaLean.lean#L4980) · [`ratio56_local_limit`](ZetaLean.lean#L4986) · [`regular_ratio_derivative`](ZetaLean.lean#L4994)
- [`window_ratio_at_zero`](ZetaLean.lean#L5004) · [`window_mode_residue`](ZetaLean.lean#L5017) · [`window_both_silent`](ZetaLean.lean#L5027) · [`meromorphic_restore`](ZetaLean.lean#L5044) · [`residue_weighted_sum`](ZetaLean.lean#L5055) · [`normalized_residue_pair`](ZetaLean.lean#L5060)
- [`normalized_residue_56`](ZetaLean.lean#L5066) · [`normalized_residue_common`](ZetaLean.lean#L5082) · [`residue_skew_common`](ZetaLean.lean#L5087) · [`skew_decay_suppresses_both`](ZetaLean.lean#L5094) · [`pole_observation`](ZetaLean.lean#L5122) · [`mode_height`](ZetaLean.lean#L5134)
- [`window_height_from_limits`](ZetaLean.lean#L5144) · [`phase_test_formula`](ZetaLean.lean#L5167) · [`phase_test_lock`](ZetaLean.lean#L5181) · [`phase_refine`](ZetaLean.lean#L5200) · [`phase_refine_twice`](ZetaLean.lean#L5208) · [`phase_reciprocal`](ZetaLean.lean#L5212)
- [`phase_refinement_counterexample`](ZetaLean.lean#L5218) · [`window_phase_from_limits`](ZetaLean.lean#L5232) · [`phase_test_slope`](ZetaLean.lean#L5250) · [`scaled_phase_limit`](ZetaLean.lean#L5273) · [`scaled_phase_lock`](ZetaLean.lean#L5294) · [`scaled_phase_factor`](ZetaLean.lean#L5305)
- [`varying_phase_lock`](ZetaLean.lean#L5314) · [`six_scaled_phase_lock`](ZetaLean.lean#L5338) · [`window_scaled_phase`](ZetaLean.lean#L5353) · [`tapered_phase_limit`](ZetaLean.lean#L5371) · [`tapered_phase_lock`](ZetaLean.lean#L5387) · [`six_spatial_limit`](ZetaLean.lean#L5405)
- [`six_spatial_probe`](ZetaLean.lean#L5420) · [`amplitude_calibrated`](ZetaLean.lean#L5449) · [`observed_mode_unique`](ZetaLean.lean#L5460) · [`observed_phase_limit`](ZetaLean.lean#L5470) · [`six_input_continuous`](ZetaLean.lean#L5486) · [`six_input_phase_limit`](ZetaLean.lean#L5491)
- [`second_taper_changes_mode`](ZetaLean.lean#L5497) · [`six_amplitude_normalized_once`](ZetaLean.lean#L5509) · [`six_first_order_observation`](ZetaLean.lean#L5523) · [`lattice_substep`](ZetaLean.lean#L5553) · [`isolated_mode_translate`](ZetaLean.lean#L5559) · [`mode_local_power`](ZetaLean.lean#L5564)
- [`translated_phase_limit`](ZetaLean.lean#L5572) · [`local_phase_exact`](ZetaLean.lean#L5581) · [`local_phase_moving_limit`](ZetaLean.lean#L5588) · [`local_phase_limit`](ZetaLean.lean#L5595) · [`local_phase_lock`](ZetaLean.lean#L5600) · [`local_phase_average`](ZetaLean.lean#L5607)
- [`offset_average_lock`](ZetaLean.lean#L5612) · [`isolated_offsets_agree`](ZetaLean.lean#L5623) · [`all_offsets_probe`](ZetaLean.lean#L5628) · [`observed_offset_limit`](ZetaLean.lean#L5649) · [`translated_transfer`](ZetaLean.lean#L5663) · [`mirrored_phase_limit`](ZetaLean.lean#L5675)
- [`lattice_mirror`](ZetaLean.lean#L5683) · [`every_offset_lock`](ZetaLean.lean#L5691) · [`local_phase_ratio`](ZetaLean.lean#L5728) · [`remainder_phase_change`](ZetaLean.lean#L5737) · [`remainder_change_add`](ZetaLean.lean#L5749) · [`remainder_offset_identity`](ZetaLean.lean#L5758)
- [`remainder_three_parts`](ZetaLean.lean#L5770) · [`proportional_remainder`](ZetaLean.lean#L5776) · [`real_phase_ratio`](ZetaLean.lean#L5782) · [`real_offset_limit`](ZetaLean.lean#L5791) · [`local_phase_integrable`](ZetaLean.lean#L5821) · [`real_mode_correction`](ZetaLean.lean#L5834)
- [`carrier_phase_zero`](ZetaLean.lean#L5858) · [`constant_remainder_factor`](ZetaLean.lean#L5870) · [`constant_remainder_example`](ZetaLean.lean#L5879) · [`complete_offset_criterion`](ZetaLean.lean#L5892) · [`real_cell_response`](ZetaLean.lean#L5942) · [`real_energy_limit`](ZetaLean.lean#L5972)
- [`mode_energy_ratio`](ZetaLean.lean#L5979) · [`mode_energy_limit`](ZetaLean.lean#L5989) · [`six_cell_response`](ZetaLean.lean#L5996) · [`complete_response_split`](ZetaLean.lean#L6011) · [`oddPart5_zero_iff`](ZetaLean.lean#L6039) · [`parity_sum5`](ZetaLean.lean#L6049)
- [`real_correction_zero`](ZetaLean.lean#L6057) · [`stepDeriv5_cont`](ZetaLean.lean#L6079) · [`stepDeriv5_eq`](ZetaLean.lean#L6085) · [`stepCorrection5_eq`](ZetaLean.lean#L6101) · [`shiftedMean5_integer`](ZetaLean.lean#L6124) · [`shiftedMean5_limit`](ZetaLean.lean#L6129)
- [`reflected_derivative5`](ZetaLean.lean#L6174) · [`correctionSlope5_odd`](ZetaLean.lean#L6180) · [`mirror_cells5`](ZetaLean.lean#L6192) · [`parity_pair_limit`](ZetaLean.lean#L6199) · [`parity_slots_probe`](ZetaLean.lean#L6233) · [`parity_centered_limit`](ZetaLean.lean#L6260)
- [`parity_excludes_common_target`](ZetaLean.lean#L6275) · [`real_energy_difference5`](ZetaLean.lean#L6292) · [`reflection_gap5`](ZetaLean.lean#L6323) · [`critical_gap5`](ZetaLean.lean#L6328) · [`phaseModel5_deriv`](ZetaLean.lean#L6344) · [`modelRest5_deriv`](ZetaLean.lean#L6353)
- [`phaseModel5_sym`](ZetaLean.lean#L6357) · [`modelRest5_parity`](ZetaLean.lean#L6361) · [`modelSlope5_value`](ZetaLean.lean#L6367) · [`modelMean5_limit`](ZetaLean.lean#L6381) · [`modelMean5_any`](ZetaLean.lean#L6405) · [`line_sine5`](ZetaLean.lean#L6421)
- [`screenshot_strict5`](ZetaLean.lean#L6427) · [`cycle_scale5`](ZetaLean.lean#L6447) · [`same_gamma_any_phase5`](ZetaLean.lean#L6455) · [`screenshot_midpoint5`](ZetaLean.lean#L6464) · [`phaseModel5_decomposition`](ZetaLean.lean#L6474) · [`calibrated_resonance_scale5`](ZetaLean.lean#L6482)
- [`midpoint_resonance_match5`](ZetaLean.lean#L6488) · [`window_cycle_even`](ZetaLean.lean#L6514) · [`window_cycle_profile`](ZetaLean.lean#L6519) · [`window_cycle_endpoints`](ZetaLean.lean#L6526) · [`window_weight_formula`](ZetaLean.lean#L6536) · [`window_weight_scale`](ZetaLean.lean#L6546)
- [`window_cot_deriv`](ZetaLean.lean#L6556) · [`window_height_decreasing`](ZetaLean.lean#L6573) · [`first_window_frequency`](ZetaLean.lean#L6597) · [`all_window_cycles_any_phase`](ZetaLean.lean#L6612) · [`window_frequency_unique`](ZetaLean.lean#L6620) · [`first_weight_match`](ZetaLean.lean#L6632)
- [`full_window_resonance`](ZetaLean.lean#L6638) · [`full_window_scale`](ZetaLean.lean#L6643) · [`first_window_midpoint_match`](ZetaLean.lean#L6649)

</details>

<details>
<summary>NormalizedEnergy.lean — 24 declarations</summary>

- [`weight_ne`](NormalizedEnergy.lean#L22) · [`control_of_bound`](NormalizedEnergy.lean#L36) · [`control_sub`](NormalizedEnergy.lean#L46) · [`complete_iff`](NormalizedEnergy.lean#L67) · [`block_diff`](NormalizedEnergy.lean#L82) · [`block_bound`](NormalizedEnergy.lean#L105)
- [`transform_analytic`](NormalizedEnergy.lean#L130) · [`punctured_open`](NormalizedEnergy.lean#L144) (private) · [`continue_poles`](NormalizedEnergy.lean#L158) · [`local_poles`](NormalizedEnergy.lean#L195) · [`modes_control`](NormalizedEnergy.lean#L245) · [`no_right_pole`](NormalizedEnergy.lean#L261)
- [`wave_laplace`](NormalizedEnergy.lean#L288) · [`initial_of_strip`](NormalizedEnergy.lean#L327) · [`mass_escape`](NormalizedEnergy.lean#L388) · [`mass_separated`](NormalizedEnergy.lean#L399) · [`mass_coeff`](NormalizedEnergy.lean#L417) · [`reflect_point`](NormalizedEnergy.lean#L450)
- [`rh_iff_energy`](NormalizedEnergy.lean#L471) · [`control_add`](NormalizedEnergy.lean#L508) · [`rh_iff_complete`](NormalizedEnergy.lean#L516) · [`rh_iff_tail`](NormalizedEnergy.lean#L525) · [`control_left`](NormalizedEnergy.lean#L537) · [`even_uncontrolled`](NormalizedEnergy.lean#L547)

</details>

<details>
<summary>ArithmeticGrowth.lean — 23 declarations</summary>

- [`energy_nonneg`](ArithmeticGrowth.lean#L21) · [`damp_cont`](ArithmeticGrowth.lean#L24) · [`damp_norm`](ArithmeticGrowth.lean#L28) · [`damp_of_rate`](ArithmeticGrowth.lean#L33) · [`undamp_of_control`](ArithmeticGrowth.lean#L57) · [`damp_control`](ArithmeticGrowth.lean#L75)
- [`damp_sub`](ArithmeticGrowth.lean#L82) · [`damp_signal`](ArithmeticGrowth.lean#L88) · [`shift_sep`](ArithmeticGrowth.lean#L99) · [`primeSum_finite`](ArithmeticGrowth.lean#L119) · [`continuous_discrepancy`](ArithmeticGrowth.lean#L130) · [`arithmetic_rate_iff`](ArithmeticGrowth.lean#L156)
- [`arithmetic_subexp_iff_rh`](ArithmeticGrowth.lean#L206) · [`slope_nonneg`](ArithmeticGrowth.lean#L233) · [`rate_of_slope`](ArithmeticGrowth.lean#L236) · [`slope_of_rate`](ArithmeticGrowth.lean#L246) · [`arithmetic_growth`](ArithmeticGrowth.lean#L270) · [`zeta_log_residue`](ArithmeticGrowth.lean#L309)
- [`weighted_pole_cancels`](ArithmeticGrowth.lean#L344) · [`contour_of_left`](ArithmeticGrowth.lean#L374) · [`rate_add_controlled`](ArithmeticGrowth.lean#L385) · [`primeOnly_finite`](ArithmeticGrowth.lean#L408) · [`primeOnly_subexp_iff_rh`](ArithmeticGrowth.lean#L432)

</details>

<details>
<summary>PrimeRefinement.lean — 19 declarations</summary>

- [`telescope`](PrimeRefinement.lean#L14) · [`second_pairs`](PrimeRefinement.lean#L24) · [`nested_pairs`](PrimeRefinement.lean#L43) · [`hinge_second`](PrimeRefinement.lean#L53) · [`primitive_finite`](PrimeRefinement.lean#L66) · [`prime_second`](PrimeRefinement.lean#L75)
- [`pole_second`](PrimeRefinement.lean#L91) · [`primitive_second`](PrimeRefinement.lean#L106) · [`pairs_mul`](PrimeRefinement.lean#L121) · [`prime_refine`](PrimeRefinement.lean#L127) · [`prime_successive`](PrimeRefinement.lean#L143) · [`prime_dyadic`](PrimeRefinement.lean#L148)
- [`weight_double`](PrimeRefinement.lean#L160) · [`contrast_cancel`](PrimeRefinement.lean#L169) · [`sinh_ne_of_re`](PrimeRefinement.lean#L175) · [`contrast_detects`](PrimeRefinement.lean#L183) · [`primes_finite`](PrimeRefinement.lean#L210) · [`primes_refine`](PrimeRefinement.lean#L214)
- [`primes_successive`](PrimeRefinement.lean#L234)

</details>

<details>
<summary>PrimeCrossTerms.lean — 22 declarations</summary>

- [`square_pairs`](PrimeCrossTerms.lean#L14) · [`contrast_finite`](PrimeCrossTerms.lean#L22) · [`term_cont`](PrimeCrossTerms.lean#L41) · [`contrast_energy`](PrimeCrossTerms.lean#L47) · [`sparse_pairs`](PrimeCrossTerms.lean#L70) · [`integrated_pairs`](PrimeCrossTerms.lean#L107)
- [`linear_subexp`](PrimeCrossTerms.lean#L125) · [`cross_iff`](PrimeCrossTerms.lean#L141) · [`cutoff_gt`](PrimeCrossTerms.lean#L171) · [`tent_bound`](PrimeCrossTerms.lean#L176) · [`term_square`](PrimeCrossTerms.lean#L182) · [`diag_bound`](PrimeCrossTerms.lean#L225)
- [`diagonal_subexp`](PrimeCrossTerms.lean#L256) · [`prime_cross_criterion`](PrimeCrossTerms.lean#L273) · [`sign_suffices`](PrimeCrossTerms.lean#L283) · [`sign_of_bounded`](PrimeCrossTerms.lean#L293) · [`sector_split`](PrimeCrossTerms.lean#L312) · [`fine_identity`](PrimeCrossTerms.lean#L341)
- [`dominance_iff_fine`](PrimeCrossTerms.lean#L349) · [`dominance_suffices`](PrimeCrossTerms.lean#L364) · [`flat_average`](PrimeCrossTerms.lean#L373) · [`flat_obstruction`](PrimeCrossTerms.lean#L383)

</details>

<details>
<summary>PrimeJoint.lean — 10 declarations</summary>

- [`continuous_prime_error`](PrimeJoint.lean#L8) · [`centered_three`](PrimeJoint.lean#L28) · [`continuous_residual`](PrimeJoint.lean#L35) · [`three_bound`](PrimeJoint.lean#L40) · [`fine_cell_bound`](PrimeJoint.lean#L53) · [`split_energy`](PrimeJoint.lean#L76)
- [`joint_bound`](PrimeJoint.lean#L100) · [`dominance_of_joint`](PrimeJoint.lean#L106) · [`joint_subexp_iff`](PrimeJoint.lean#L118) · [`joint_iff_rh`](PrimeJoint.lean#L158)

</details>

<details>
<summary>PrimeCorrelation.lean — 14 declarations</summary>

- [`reciprocal_weights`](PrimeCorrelation.lean#L11) · [`oriented_expand`](PrimeCorrelation.lean#L27) · [`reversed_difference`](PrimeCorrelation.lean#L33) · [`reversal_boundary`](PrimeCorrelation.lean#L40) · [`reciprocal_residual`](PrimeCorrelation.lean#L53) · [`edge_lag`](PrimeCorrelation.lean#L58)
- [`polarization`](PrimeCorrelation.lean#L68) · [`exact_edge_energy`](PrimeCorrelation.lean#L74) · [`dominance_iff_corr`](PrimeCorrelation.lean#L93) · [`edges_prime_only`](PrimeCorrelation.lean#L101) · [`symmetric_correlation`](PrimeCorrelation.lean#L116) · [`symmetric_signs`](PrimeCorrelation.lean#L124)
- [`correlation_margin`](PrimeCorrelation.lean#L133) · [`dominance_of_edges`](PrimeCorrelation.lean#L148)

</details>

<details>
<summary>PrimeSingle.lean — 16 declarations</summary>

- [`single_window`](PrimeSingle.lean#L12) · [`v_cont`](PrimeSingle.lean#L23) · [`v_subexp_of_test`](PrimeSingle.lean#L28) · [`v_control`](PrimeSingle.lean#L50) · [`exponent_lt`](PrimeSingle.lean#L74) · [`v_detects`](PrimeSingle.lean#L80)
- [`v_strip`](PrimeSingle.lean#L89) · [`v_mass`](PrimeSingle.lean#L94) · [`v_modes`](PrimeSingle.lean#L105) · [`v_implies_rh`](PrimeSingle.lean#L135) · [`v_test_implies_rh`](PrimeSingle.lean#L197) · [`v_control_of_rh`](PrimeSingle.lean#L204)
- [`v_test_of_control`](PrimeSingle.lean#L211) · [`v_test_iff_rh`](PrimeSingle.lean#L236) · [`v_subexp_iff_rh`](PrimeSingle.lean#L246) · [`v_control_iff_rh`](PrimeSingle.lean#L254)

</details>

<details>
<summary>PrimeScale.lean — 22 declarations</summary>

- [`forward_double`](PrimeScale.lean#L23) · [`v_double`](PrimeScale.lean#L29) · [`normV_double`](PrimeScale.lean#L38) · [`normV_quarter`](PrimeScale.lean#L52) · [`window_shift`](PrimeScale.lean#L62) · [`mix_loss`](PrimeScale.lean#L68)
- [`window_mix`](PrimeScale.lean#L74) · [`CoversV.shift`](PrimeScale.lean#L103) · [`CoversV.mix`](PrimeScale.lean#L111) · [`CoversV.mid`](PrimeScale.lean#L125) · [`CoversV.step`](PrimeScale.lean#L129) · [`normV_cont`](PrimeScale.lean#L137)
- [`mean_step`](PrimeScale.lean#L144) · [`liftE_mono`](PrimeScale.lean#L151) · [`three_scale_chain`](PrimeScale.lean#L163) · [`scaleMean_raw`](PrimeScale.lean#L178) · [`liftV_constant`](PrimeScale.lean#L188) · [`log_margin`](PrimeScale.lean#L200)
- [`only_two`](PrimeScale.lean#L207) · [`isolated_value`](PrimeScale.lean#L215) · [`small_increase`](PrimeScale.lean#L240) · [`prime_scale_counterexample`](PrimeScale.lean#L279)

</details>

<details>
<summary>PrimeLoss.lean — 18 declarations</summary>

- [`level_pos`](PrimeLoss.lean#L12) · [`bring_sub`](PrimeLoss.lean#L22) · [`bring_mono`](PrimeLoss.lean#L34) · [`budget_mono`](PrimeLoss.lean#L42) · [`affine_shift`](PrimeLoss.lean#L55) · [`affine_mix`](PrimeLoss.lean#L61)
- [`affine_step`](PrimeLoss.lean#L84) · [`affine_cycles`](PrimeLoss.lean#L97) · [`exact_spread`](PrimeLoss.lean#L110) · [`loss_step`](PrimeLoss.lean#L131) · [`loss_nonneg`](PrimeLoss.lean#L141) · [`accumulated_loss`](PrimeLoss.lean#L149)
- [`loss_fraction`](PrimeLoss.lean#L161) · [`original_units`](PrimeLoss.lean#L178) · [`exact_remainder`](PrimeLoss.lean#L189) · [`loss_iff_v`](PrimeLoss.lean#L201) · [`loss_implies_rh`](PrimeLoss.lean#L209) · [`loss_iff_rh`](PrimeLoss.lean#L214)

</details>

<details>
<summary>PrimeShift.lean — 12 declarations</summary>

- [`overlap_range`](PrimeShift.lean#L17) · [`incoming_fine`](PrimeShift.lean#L20) · [`next_cell`](PrimeShift.lean#L30) · [`carried_le`](PrimeShift.lean#L41) · [`next_upper`](PrimeShift.lean#L45) · [`next_criterion`](PrimeShift.lean#L50)
- [`drift_suffices`](PrimeShift.lean#L57) · [`fresh_iff_control`](PrimeShift.lean#L91) · [`fresh_iff_rh`](PrimeShift.lean#L109) · [`weighted_update`](PrimeShift.lean#L130) · [`weighted_excess`](PrimeShift.lean#L141) · [`weighted_suffices`](PrimeShift.lean#L151)

</details>

<details>
<summary>GammaCells.lean — 10 declarations</summary>

- [`gamma_width`](GammaCells.lean#L12) · [`gamma_width_pos`](GammaCells.lean#L16) · [`retention_decreases`](GammaCells.lean#L21) · [`gamma_lattice`](GammaCells.lean#L33) · [`gamma_next`](GammaCells.lean#L39) · [`gamma_unit`](GammaCells.lean#L47)
- [`gamma_shift_energy`](GammaCells.lean#L51) · [`gamma_drift_suffices`](GammaCells.lean#L69) · [`gamma_drift_implies_rh`](GammaCells.lean#L74) · [`gamma_drift_iff_rh`](GammaCells.lean#L79)

</details>

<details>
<summary>PrimeCycles.lean — 25 declarations</summary>

- [`cycle_integral`](PrimeCycles.lean#L12) · [`cycle_parseval`](PrimeCycles.lean#L20) · [`fine_parseval`](PrimeCycles.lean#L61) · [`fresh_parseval`](PrimeCycles.lean#L68) · [`cycle_nonneg`](PrimeCycles.lean#L72) · [`cycle_lower`](PrimeCycles.lean#L76)
- [`cycle_carrier`](PrimeCycles.lean#L88) · [`cycle_projection`](PrimeCycles.lean#L98) · [`projection_power`](PrimeCycles.lean#L107) · [`constant_cycle`](PrimeCycles.lean#L113) · [`cycle_bound_iff`](PrimeCycles.lean#L117) · [`cycle_drift`](PrimeCycles.lean#L125)
- [`all_cycles_iff_fresh`](PrimeCycles.lean#L135) · [`all_cycles_iff_rh`](PrimeCycles.lean#L139) · [`band_step`](PrimeCycles.lean#L157) · [`band_upper`](PrimeCycles.lean#L179) · [`finite_cycle_drift`](PrimeCycles.lean#L209) · [`jump_sq`](PrimeCycles.lean#L228)
- [`jump_tail`](PrimeCycles.lean#L246) · [`jump_upper`](PrimeCycles.lean#L262) · [`lower_cycle_margin`](PrimeCycles.lean#L283) · [`weighted_cycle_test`](PrimeCycles.lean#L291) · [`band_block`](PrimeCycles.lean#L304) · [`small_edge`](PrimeCycles.lean#L314)
- [`finite_reduction`](PrimeCycles.lean#L332)

</details>

<details>
<summary>PrimeFold.lean — 78 declarations</summary>

- [`principal_fold`](PrimeFold.lean#L10) · [`imaginary_carrier`](PrimeFold.lean#L15) · [`fold_edges`](PrimeFold.lean#L23) · [`fold_reciprocal`](PrimeFold.lean#L27) · [`fold_balance`](PrimeFold.lean#L32) · [`reciprocal_mode`](PrimeFold.lean#L37)
- [`pure_mode`](PrimeFold.lean#L41) · [`share_sum`](PrimeFold.lean#L55) · [`split_coeff`](PrimeFold.lean#L63) · [`split_power`](PrimeFold.lean#L84) · [`low_exact`](PrimeFold.lean#L95) · [`low_upper`](PrimeFold.lean#L109)
- [`fold_threshold`](PrimeFold.lean#L115) · [`fold_drift`](PrimeFold.lean#L120) · [`edge_cross_re`](PrimeFold.lean#L150) · [`edge_cross_sign`](PrimeFold.lean#L158) · [`share_continuous`](PrimeFold.lean#L165) · [`edge_cross_sum`](PrimeFold.lean#L169)
- [`edge_total_nonneg`](PrimeFold.lean#L189) · [`residual_cont`](PrimeFold.lean#L199) · [`folded_dominance`](PrimeFold.lean#L210) · [`folded_suffices`](PrimeFold.lean#L223) · [`edge_share_crossing`](PrimeFold.lean#L230) · [`edge_pair_sign`](PrimeFold.lean#L239)
- [`edge_children`](PrimeFold.lean#L259) · [`freq_integer`](PrimeFold.lean#L268) · [`freq_split`](PrimeFold.lean#L278) · [`residual_transfer`](PrimeFold.lean#L308) · [`first_transfer`](PrimeFold.lean#L325) · [`mean_transfer`](PrimeFold.lean#L333)
- [`second_transfer`](PrimeFold.lean#L341) · [`negative_transfer`](PrimeFold.lean#L352) · [`transfer_pair`](PrimeFold.lean#L370) · [`transfer_odd`](PrimeFold.lean#L379) · [`transfer_energy`](PrimeFold.lean#L383) · [`transfer_contraction_iff`](PrimeFold.lean#L393)
- [`inherited_fold`](PrimeFold.lean#L402) · [`sibling_ratio`](PrimeFold.lean#L422) · [`normalized_step`](PrimeFold.lean#L428) · [`double_middle`](PrimeFold.lean#L436) · [`residual_double`](PrimeFold.lean#L458) · [`simultaneous_transfer`](PrimeFold.lean#L467)
- [`simultaneous_balance`](PrimeFold.lean#L479) · [`entry_pos`](PrimeFold.lean#L501) · [`entry_calibrated`](PrimeFold.lean#L505) · [`before_two`](PrimeFold.lean#L524) · [`entry_fine_zero`](PrimeFold.lean#L531) · [`entry_children`](PrimeFold.lean#L538)
- [`entry_parent`](PrimeFold.lean#L558) · [`entry_mean_pos`](PrimeFold.lean#L578) · [`calibrated_increase`](PrimeFold.lean#L604) · [`five_mode`](PrimeFold.lean#L625) · [`high_gain`](PrimeFold.lean#L637) · [`low_gain`](PrimeFold.lean#L647)
- [`hit_geometry`](PrimeFold.lean#L658) · [`prime_log_multiple`](PrimeFold.lean#L664) · [`hit_unique`](PrimeFold.lean#L676) · [`hit_no_double`](PrimeFold.lean#L688) · [`eventually_no_hit`](PrimeFold.lean#L702) · [`hit_track`](PrimeFold.lean#L712)
- [`hit_sign_change`](PrimeFold.lean#L734) · [`outer_distance`](PrimeFold.lean#L757) · [`outer_ramp`](PrimeFold.lean#L766) · [`outer_nonneg`](PrimeFold.lean#L782) · [`outer_pair`](PrimeFold.lean#L791) · [`outer_reversal`](PrimeFold.lean#L798)
- [`hit_two_sum`](PrimeFold.lean#L830) · [`gamma_no_hit`](PrimeFold.lean#L839) · [`three_split`](PrimeFold.lean#L852) · [`entry_budget`](PrimeFold.lean#L861) · [`part_cont`](PrimeFold.lean#L889) · [`actual_parts`](PrimeFold.lean#L894)
- [`polar_split`](PrimeFold.lean#L920) · [`phase_nonneg`](PrimeFold.lean#L927) · [`actual_polar_budget`](PrimeFold.lean#L940) · [`alignment_limit`](PrimeFold.lean#L949) · [`relative_power`](PrimeFold.lean#L962) · [`rate_suffices`](PrimeFold.lean#L967)

</details>

<details>
<summary>PrimeError.lean — 51 declarations</summary>

- [`theta_finite`](PrimeError.lean#L10) · [`theta_primitive`](PrimeError.lean#L16) · [`theta_residual`](PrimeError.lean#L20) · [`block_value`](PrimeError.lean#L28) · [`one_stage`](PrimeError.lean#L38) · [`adjacent_flank`](PrimeError.lean#L46)
- [`signed_three_scale`](PrimeError.lean#L53) · [`signed_block`](PrimeError.lean#L59) · [`exact_block_cancel`](PrimeError.lean#L66) · [`scale_gain_pos`](PrimeError.lean#L72) · [`flank_constant`](PrimeError.lean#L76) · [`flank_bound`](PrimeError.lean#L82)
- [`flank_cont`](PrimeError.lean#L123) · [`four_cont`](PrimeError.lean#L127) · [`projected_flank`](PrimeError.lean#L133) · [`projected_three`](PrimeError.lean#L160) · [`projected_bound`](PrimeError.lean#L177) · [`block_suffices`](PrimeError.lean#L187)
- [`block_edges`](PrimeError.lean#L204) · [`weighted_edges`](PrimeError.lean#L212) · [`interior_factor`](PrimeError.lean#L221) · [`signed_sides`](PrimeError.lean#L236) · [`three_scale_criterion`](PrimeError.lean#L244) · [`two_norm_bound`](PrimeError.lean#L257)
- [`side_bound`](PrimeError.lean#L261) · [`side_suffices`](PrimeError.lean#L271) · [`endpoint_ratio`](PrimeError.lean#L288) · [`gamma_endpoint`](PrimeError.lean#L294) · [`ratio_range`](PrimeError.lean#L300) · [`gap_weighted`](PrimeError.lean#L304)
- [`block_gap`](PrimeError.lean#L313) · [`gap_cont`](PrimeError.lean#L321) · [`input_cont`](PrimeError.lean#L326) · [`ratio_ne`](PrimeError.lean#L331) · [`endpoint_mix`](PrimeError.lean#L334) · [`zero_window`](PrimeError.lean#L340)
- [`shift_four`](PrimeError.lean#L344) · [`endpoint_energy`](PrimeError.lean#L352) · [`control_factor`](PrimeError.lean#L361) · [`gap_of_control`](PrimeError.lean#L370) · [`control_of_gap`](PrimeError.lean#L379) · [`endpoint_control_iff`](PrimeError.lean#L406)
- [`endpoint_iff_rh`](PrimeError.lean#L410) · [`gap_energy`](PrimeError.lean#L426) · [`endpoint_step`](PrimeError.lean#L437) · [`endpoint_geometric`](PrimeError.lean#L450) · [`endpoint_wave_floor`](PrimeError.lean#L466) · [`flank_add`](PrimeError.lean#L481)
- [`gap_projected`](PrimeError.lean#L486) · [`projected_gap_test`](PrimeError.lean#L506) · [`projected_gap_suffices`](PrimeError.lean#L514)

</details>

<details>
<summary>FullPowers.lean — 24 declarations</summary>

- [`restore`](FullPowers.lean#L10) · [`split_error`](FullPowers.lean#L14) · [`mass_cont`](FullPowers.lean#L19) · [`term_double`](FullPowers.lean#L26) · [`mass_double`](FullPowers.lean#L37) · [`residual_restore`](FullPowers.lean#L54)
- [`density_cancel`](FullPowers.lean#L60) · [`centered`](FullPowers.lean#L70) · [`edge_discrepancy`](FullPowers.lean#L77) · [`edge_cont`](FullPowers.lean#L83) · [`reciprocal`](FullPowers.lean#L88) · [`five_step`](FullPowers.lean#L96)
- [`step`](FullPowers.lean#L105) · [`compose`](FullPowers.lean#L113) · [`weighted`](FullPowers.lean#L124) · [`unweighted`](FullPowers.lean#L132) · [`projected`](FullPowers.lean#L143) · [`exact_test`](FullPowers.lean#L158)
- [`sufficient`](FullPowers.lean#L166) · [`edge_implies_rh`](FullPowers.lean#L184) · [`edge_subexp_iff`](FullPowers.lean#L247) · [`full_log_regular`](FullPowers.lean#L260) · [`positive_shift_gain`](FullPowers.lean#L277) · [`slow_mode_growth`](FullPowers.lean#L282)

</details>

<details>
<summary>PowerPairs.lean — 14 declarations</summary>

- [`atom_cont`](PowerPairs.lean#L14) · [`finite_residual`](PowerPairs.lean#L18) · [`finite_modes`](PowerPairs.lean#L27) · [`complex_pairs`](PowerPairs.lean#L50) · [`power_pairs`](PowerPairs.lean#L57) · [`common_cutoff`](PowerPairs.lean#L69)
- [`signed_margin`](PowerPairs.lean#L78) · [`split_margin`](PowerPairs.lean#L103) · [`pair_test`](PowerPairs.lean#L110) · [`eventual_pair_test`](PowerPairs.lean#L115) · [`base_split`](PowerPairs.lean#L128) · [`base_test`](PowerPairs.lean#L139)
- [`correlation_suffices`](PowerPairs.lean#L145) · [`centered_suffices`](PowerPairs.lean#L154)

</details>

<details>
<summary>GammaMismatch.lean — 12 declarations</summary>

- [`pack_power`](GammaMismatch.lean#L14) · [`parent_parts`](GammaMismatch.lean#L29) · [`joint`](GammaMismatch.lean#L44) · [`angular_nonneg`](GammaMismatch.lean#L48) · [`gamma_rotation`](GammaMismatch.lean#L56) · [`mismatch_energy`](GammaMismatch.lean#L68)
- [`gamma_test`](GammaMismatch.lean#L72) · [`signed_test`](GammaMismatch.lean#L79) · [`angular_gram`](GammaMismatch.lean#L85) · [`gram_bounds`](GammaMismatch.lean#L90) · [`gram_suffices`](GammaMismatch.lean#L99) · [`eventual_gram`](GammaMismatch.lean#L106)

</details>
