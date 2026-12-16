import PrimeFold

noncomputable section
open Filter MeasureTheory AddCircle
namespace Theorem11.Energy

/-- Logarithmic signed error, with sign primes minus continuous density. -/
def thetaSmoothed (d t : ℝ) := -primeOnly d t

theorem theta_finite {t d : ℝ} {N : ℕ} (hn : Real.exp (t+d) < N) :
    thetaSmoothed d t =
      (↑(∑ i ∈ Finset.range N, if Nat.Prime i then primeTerm d i t else (0:ℝ)) : ℂ) -
      weight d (1/2) * (Real.exp (t/2) : ℂ) := by
  rw [thetaSmoothed, primeOnly_finite hn, neg_sub]

theorem theta_primitive {d : ℝ} (hd : 0 < d) (t : ℝ) :
    (d:ℂ)^2 * thetaSmoothed d t = -second d primitive t := by
  rw [primitive_second hd,thetaSmoothed,mul_neg]

theorem theta_residual {d : ℝ} (hd : 0 < d) (t : ℝ) :
    fineResidual d t = 4*(thetaSmoothed (2*d) t - calibration d * thetaSmoothed d t) := by
  rw [fine_identity hd,contrast_cancel,thetaSmoothed,thetaSmoothed]
  ring

def adjacent (d : ℝ) (f : ℝ → ℂ) (t : ℝ) := (f t + f (t+d))/2
def blockFour (d : ℝ) (f : ℝ → ℂ) := adjacent (2*d) (adjacent d f)

theorem block_value (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :
    blockFour d f t = (f t + f (t+d) + f (t+2*d) + f (t+3*d))/4 := by
  unfold blockFour adjacent
  rw [show t+2*d+d=t+3*d by ring]
  ring

def scaleGain (d : ℝ) := forward d + backward d + 2
def flank (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :=
  (f (t-2*d) + (middle d+1)*f (t-d) + (middle d+1)*f t + f (t+d))/2

theorem one_stage {d : ℝ} (hd : 0 < d) :
    fineResidual (2*d) = flank d (adjacent d (fineResidual d)) := by
  funext t
  rw [residual_double hd]
  unfold residualMix flank adjacent
  rw [show t-2*d+d=t-d by ring,sub_add_cancel,show t+d+d=t+2*d by ring]
  ring

theorem adjacent_flank (d h : ℝ) (f : ℝ → ℂ) :
    adjacent h (flank d f) = flank d (adjacent h f) := by
  funext t
  unfold adjacent flank
  rw [show t+h-2*d=t-2*d+h by ring,show t+h-d=t-d+h by ring,show t+h+d=t+d+h by ring]
  ring

theorem signed_three_scale {d : ℝ} (hd : 0 < d) :
    fineResidual (4*d) = flank (2*d) (flank d (blockFour d (fineResidual d))) := by
  rw [show 4*d=2*(2*d) by ring,one_stage (by positivity : 0 < 2*d),
    one_stage hd, adjacent_flank]
  rfl

theorem signed_block {d : ℝ} (hd : 0 < d) (t : ℝ) :
    blockFour d (fineResidual d) t =
    4*(blockFour d (thetaSmoothed (2*d)) t -
      calibration d * blockFour d (thetaSmoothed d) t) := by
  simp only [block_value,theta_residual hd]
  ring

theorem exact_block_cancel {d : ℝ} (hd : 0 < d)
    (hz : ∀ t, blockFour d (fineResidual d) t = 0) : fineResidual (4*d) = 0 := by
  rw [signed_three_scale hd]
  funext t
  simp [flank,hz]

theorem scale_gain_pos (d : ℝ) : 0 < scaleGain d := by
  unfold scaleGain forward backward
  positivity

theorem flank_constant (d : ℝ) (z : ℂ) (t : ℝ) :
    flank d (fun _ => z) t = (scaleGain d : ℂ)*z := by
  rw [flank, (reciprocal_weights d).2, scaleGain]
  push_cast
  ring

theorem flank_bound {d t B : ℝ} {f : ℝ → ℂ}
    (h1 : ‖f (t-2*d)‖ ≤ B) (h2 : ‖f (t-d)‖ ≤ B)
    (h3 : ‖f t‖ ≤ B) (h4 : ‖f (t+d)‖ ≤ B) :
    ‖flank d f t‖ ≤ scaleGain d * B := by
  have hm : ‖middle d+1‖ = forward d + backward d + 1 := by
    rw [(reciprocal_weights d).2, ← Complex.ofReal_add, ← Complex.ofReal_one,
      ← Complex.ofReal_add, Complex.norm_real, Real.norm_eq_abs, abs_of_pos]
    unfold forward backward
    positivity
  have hx : 0 ≤ forward d + backward d + 1 := by unfold forward backward; positivity
  let a := (middle d+1)*f (t-d)
  let b := (middle d+1)*f t
  have ha : ‖a‖ ≤ (forward d+backward d+1)*B := by
    unfold a
    rw [norm_mul, hm]
    exact mul_le_mul_of_nonneg_left h2 hx
  have hb : ‖b‖ ≤ (forward d+backward d+1)*B := by
    unfold b
    rw [norm_mul, hm]
    exact mul_le_mul_of_nonneg_left h3 hx
  rw [flank, norm_div, Complex.norm_ofNat]
  unfold scaleGain
  linarith only [norm_add_le (f (t-2*d)) a, norm_add_le (f (t-2*d)+a) b,
    norm_add_le (f (t-2*d)+a+b) (f (t+d)),ha,hb,h1,h4]

#print axioms theta_finite
#print axioms theta_primitive
#print axioms theta_residual
#print axioms block_value
#print axioms one_stage
#print axioms adjacent_flank
#print axioms signed_three_scale
#print axioms signed_block
#print axioms exact_block_cancel
#print axioms scale_gain_pos
#print axioms flank_constant
#print axioms flank_bound
/-- Keep the same parent window during both signed combinations. -/
def onParent (d : ℝ) (n : ℕ) (k : ℤ) (f : ℝ → ℂ) (s : ℝ) :=
  cycleCoeff (fun r => f (cell (8*d) n r + s)) k

lemma flank_cont (d : ℝ) {f : ℝ → ℂ} (hf : Continuous f) : Continuous (flank d f) := by
  unfold flank
  fun_prop

lemma four_cont (d : ℝ) (n : ℕ) (k : ℤ) {f : ℝ → ℂ} (hf : Continuous f) (s : ℝ) :
    Continuous (fun r : ℝ => fourier (-k) (r : UnitAddCircle) * f (cell (8*d) n r+s)) := by
  simp_rw [fourier_coe_apply]
  unfold cell
  fun_prop

theorem projected_flank (d h : ℝ) (n : ℕ) (k : ℤ) {f : ℝ → ℂ} (hf : Continuous f) :
    onParent d n k (flank h f) = flank h (onParent d n k f) := by
  funext s
  let g := fun (u r : ℝ) => fourier (-k) (r : UnitAddCircle) * f (cell (8*d) n r + u)
  let a := middle h + 1
  have hi (u : ℝ) : IntervalIntegrable (g u) volume 0 1 :=
    (four_cont d n k hf u).intervalIntegrable _ _
  have ha (u : ℝ) : IntervalIntegrable (fun r => a * g u r) volume 0 1 :=
    ((continuous_const (y := a)).mul (four_cont d n k hf u)).intervalIntegrable _ _
  have he : onParent d n k (flank h f) s =
      ∫ r in (0:ℝ)..1, (g (s-2*h) r + a*g (s-h) r + a*g s r + g (s+h) r)/2 := by
    rw [onParent,cycle_integral]
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only [flank,g,a]
    simp only [add_sub_assoc, add_assoc]
    ring_nf
  rw [he,intervalIntegral.integral_div,
    intervalIntegral.integral_add (((hi _).add (ha _)).add (ha _)) (hi _),
    intervalIntegral.integral_add ((hi _).add (ha _)) (ha _),
    intervalIntegral.integral_add (hi _) (ha _),
    intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul]
  simp only [flank,onParent,cycle_integral,g,a]

def blockSpectrum (d : ℝ) (n : ℕ) (k : ℤ) :=
  onParent d n k (blockFour d (fineResidual d))

theorem projected_three {d : ℝ} (hd : 0 < d) (n : ℕ) (k : ℤ) :
    cycleCoeff (residualProfile (4*d) (8*d) n) k =
      flank (2*d) (flank d (blockSpectrum d n k)) 0 := by
  have hc : Continuous (blockFour d (fineResidual d)) := by
    have hp := continuous_prime_error d
    unfold blockFour adjacent
    simp_rw [centered_three hd]
    fun_prop
  have he : cycleCoeff (residualProfile (4*d) (8*d) n) k =
      onParent d n k (fineResidual (4*d)) 0 := by simp [onParent]; rfl
  rw [he, signed_three_scale hd, projected_flank d (2*d) n k (flank_cont d hc),
    projected_flank d d n k hc]
  rfl

def fourBudget (d : ℝ) (n : ℕ) :=
  (childBudget d (2*n) + childBudget d (2*n+1))/2

theorem projected_bound {d B : ℝ} (hd : 0 < d) (n : ℕ) (k : ℤ)
    (hb : ∀ s ∈ Set.Icc (-6*d) (3*d), ‖blockSpectrum d n k s‖ ≤ B) :
    ‖cycleCoeff (residualProfile (4*d) (8*d) n) k‖ ≤
      scaleGain (2*d) * (scaleGain d * B) := by
  rw [projected_three hd]
  have h (s : ℝ) (hl : -4*d ≤ s) (hu : s ≤ 2*d) :
      ‖flank d (blockSpectrum d n k) s‖ ≤ scaleGain d * B := by
    apply flank_bound <;> apply hb <;> constructor <;> linarith
  apply flank_bound <;> apply h <;> linarith

theorem block_suffices {d : ℝ} (hd : 0 < d)
    (hb : ∀ᶠ n : ℕ in atTop, ∃ B : ℝ,
      (∀ k : ℤ, -1 ≤ k → k ≤ 1 → ∀ s ∈ Set.Icc (-6*d) (3*d), ‖blockSpectrum d n k s‖ ≤ B) ∧
      3*(scaleGain (2*d)*(scaleGain d * B))^2 ≤ fourBudget d n) :
    ∀ᶠ n : ℕ in atTop, lowThree (residualProfile (4*d) (8*d) n) ≤ fourBudget d n := by
  filter_upwards [hb] with n hn
  obtain ⟨B,hb',hc⟩ := hn
  have h (k : ℤ) (hl : -1 ≤ k) (hu : k ≤ 1) :=
    pow_le_pow_left₀ (norm_nonneg _) (projected_bound hd n k (hb' k hl hu)) 2
  unfold lowThree
  linarith only [hc,h 0 (by decide) (by decide), h 1 (by decide) (by decide),
    h (-1) (by decide) (by decide)]

#print axioms projected_flank
#print axioms projected_three
#print axioms projected_bound
#print axioms block_suffices
theorem block_edges {d : ℝ} (hd : 0 < d) (t : ℝ) :
    4 * blockFour d (fineResidual d) t =
    (backward d : ℂ)*outgoing d (t-d) - outgoing d (t+3*d) +
    ((backward d : ℂ)-1)*(outgoing d t + outgoing d (t+d) + outgoing d (t+2*d)) := by
  simp only [block_value, reciprocal_residual hd,edge_lag, add_sub_cancel_right,
    show t+2*d-d=t+d by ring, show t+3*d-d=t+2*d by ring]
  ring

theorem weighted_edges {d : ℝ} (hd : 0 < d) (t : ℝ) :
    let b := (backward d : ℂ)
    b^3*fineResidual d t + b^2*fineResidual d (t+d) +
      b*fineResidual d (t+2*d) + fineResidual d (t+3*d) =
    b^4*outgoing d (t-d) - outgoing d (t+3*d) := by
  simp only [reciprocal_residual hd,edge_lag, add_sub_cancel_right,
    show t+2*d-d=t+d by ring, show t+3*d-d=t+2*d by ring]
  ring

theorem interior_factor {d : ℝ} (hd : 0 < d) :
    0 < 1-backward d ∧ 1-backward d ≤ d/2 := by
  unfold backward
  constructor
  · exact sub_pos.mpr (Real.exp_lt_one_iff.mpr (by linarith))
  · linarith [Real.add_one_le_exp (-(d/2))]

def sideModes (d : ℝ) (n : ℕ) (s : ℝ) (k : ℤ) :=
  let u := flank d (blockSpectrum d n k)
  (u (s-4*d) + (middle (2*d)+1)*u (s-2*d))/2

def rightModes (d : ℝ) (n : ℕ) (k : ℤ) :=
  let u := flank d (blockSpectrum d n k)
  ((middle (2*d)+1)*u 0 + u (2*d))/2

theorem signed_sides {d : ℝ} (hd : 0 < d) (n : ℕ) :
    cycleCoeff (residualProfile (4*d) (8*d) n) = sideModes d n 0 + rightModes d n := by
  funext k
  rw [projected_three hd,Pi.add_apply]
  dsimp only [sideModes,rightModes]
  rw [flank,show 2*(2*d)=4*d by ring,zero_add]
  ring

theorem three_scale_criterion {d : ℝ} (hd : 0 < d) (n : ℕ) :
    lowThree (residualProfile (4*d) (8*d) n) ≤ fourBudget d n ↔
    threeCross (sideModes d n 0) (rightModes d n) ≤ fourBudget d n -
      threePower (sideModes d n 0) - threePower (rightModes d n) := by
  change threePower (cycleCoeff _) ≤ _ ↔ _
  rw [signed_sides hd,three_split]
  constructor <;> intro h <;> linarith

#print axioms block_edges
#print axioms weighted_edges
#print axioms interior_factor
#print axioms signed_sides
#print axioms three_scale_criterion
lemma two_norm_bound (x y : ℂ) : ‖x+y‖^2 ≤ 2*(‖x‖^2+‖y‖^2) := by
  have ht := pow_le_pow_left₀ (norm_nonneg _) (norm_add_le x y) 2
  nlinarith [sq_nonneg (‖x‖-‖y‖)]

theorem side_bound {d : ℝ} (hd : 0 < d) (n : ℕ) :
    lowThree (residualProfile (4*d) (8*d) n) ≤
      2*(threePower (sideModes d n 0) + threePower (rightModes d n)) := by
  unfold lowThree threePower
  rw [signed_sides hd]
  simp only [Pi.add_apply]
  linarith only [two_norm_bound (sideModes d n 0 0) (rightModes d n 0),
    two_norm_bound (sideModes d n 0 1) (rightModes d n 1),
    two_norm_bound (sideModes d n 0 (-1)) (rightModes d n (-1))]

theorem side_suffices {d : ℝ} (hd : 0 < d)
    (hs : ∀ᶠ n : ℕ in atTop, threePower (sideModes d n 0) + threePower (rightModes d n)
      ≤ fourBudget d n / 2) :
    ∀ᶠ n : ℕ in atTop, lowThree (residualProfile (4*d) (8*d) n) ≤ fourBudget d n := by
  filter_upwards [hs] with n hn
  linarith only [side_bound hd n,hn]

#print axioms side_bound
#print axioms side_suffices
/-- Endpoint comparison starting at x=t-d, with q=b^4. -/
def endRatio (d : ℝ) := backward d ^ 4

def endpointGap (d x : ℝ) :=
  outgoing d (x+4*d) - (endRatio d : ℂ)*outgoing d x

def endpointInput (d x : ℝ) := endpointGap d x / (1-(endRatio d : ℂ))

theorem endpoint_ratio (d : ℝ) : endRatio d = Real.exp (-2*d) := by
  rw [endRatio,backward,← Real.exp_nat_mul]
  congr 1
  push_cast
  ring

theorem gamma_endpoint {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) :
    endRatio (gammaWidth (height a)) = Real.exp (-(1/(2*a))) := by
  rw [endpoint_ratio,gamma_width ha]
  congr 1
  ring

theorem ratio_range {d : ℝ} (hd : 0 < d) : 0 < endRatio d ∧ endRatio d < 1 := by
  rw [endpoint_ratio]
  exact ⟨Real.exp_pos _,Real.exp_lt_one_iff.mpr (by linarith)⟩

theorem gap_weighted {d : ℝ} (hd : 0 < d) (t : ℝ) :
    let b := (backward d : ℂ)
    b^3*fineResidual d t + b^2*fineResidual d (t+d) +
      b*fineResidual d (t+2*d) + fineResidual d (t+3*d) = -endpointGap d (t-d) := by
  dsimp only
  rw [weighted_edges hd,endpointGap,endRatio,show t-d+4*d=t+3*d by ring]
  push_cast
  ring

theorem block_gap {d : ℝ} (hd : 0 < d) (t : ℝ) :
    4 * blockFour d (fineResidual d) t =
      -endpointGap d (t-d) +
      ((backward d : ℂ) - endRatio d)*outgoing d (t-d) +
      ((backward d : ℂ)-1)*(outgoing d t + outgoing d (t+d) + outgoing d (t+2*d)) := by
  rw [block_edges hd, endpointGap,show t-d+4*d=t+3*d by ring]
  ring

lemma gap_cont (d : ℝ) : Continuous (endpointGap d) := by
  have hv := v_cont d
  unfold endpointGap
  fun_prop

lemma input_cont (d : ℝ) : Continuous (endpointInput d) := by
  have hv := gap_cont d
  unfold endpointInput
  fun_prop

lemma ratio_ne {d : ℝ} (hd : 0 < d) : 1-(endRatio d : ℂ) ≠ 0 := by
  exact sub_ne_zero.mpr (by exact_mod_cast (ratio_range hd).2.ne')

theorem endpoint_mix {d : ℝ} (hd : 0 < d) :
    mixV (endRatio d) (outgoing d) (endpointInput d) = translateV (4*d) (outgoing d) := by
  funext t
  rw [mixV,endpointInput,mul_div_cancel₀ _ (ratio_ne hd),endpointGap,translateV]
  ring

lemma zero_window (d : ℝ) (n : ℕ) (F : ℝ → ℂ) : windowV d n F 0 = energy d F n := by
  unfold windowV translateV
  simp

lemma shift_four (d : ℝ) (n : ℕ) :
    energy d (translateV (4*d) (outgoing d)) n = energy d (outgoing d) (n+4) := by
  unfold energy
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only [translateV]
  rw [show cell d n r + 4*d = cell d (n+4) r by unfold cell; push_cast; ring]

theorem endpoint_energy {d : ℝ} (hd : 0 < d) (n : ℕ) :
    energy d (outgoing d) (n+4) =
      endRatio d * energy d (outgoing d) n +
      (1-endRatio d)*energy d (endpointInput d) n -
      endRatio d*(1-endRatio d)*energy d (outgoing d - endpointInput d) n := by
  have h := window_mix d n (v_cont d) (input_cont d) (endRatio d) 0
  rw [endpoint_mix hd, mixE,zero_window,zero_window,zero_window,zero_window,shift_four] at h
  exact h

lemma control_factor {d : ℝ} {F : ℝ → ℂ} (hc : Controlled d F) (z : ℂ) :
    Controlled d (fun t => z * F t) := by
  obtain ⟨hf,B,hB,hb⟩ := hc
  refine ⟨by fun_prop,‖z‖^2*B,by positivity,fun n => ?_⟩
  unfold energy
  simp only [norm_mul,mul_pow]
  rw [intervalIntegral.integral_const_mul]
  exact mul_le_mul_of_nonneg_left (hb n) (sq_nonneg _)

theorem gap_of_control {d : ℝ} (hv : Controlled d (outgoing d)) :
    Controlled d (endpointGap d) := by
  have ht : Controlled d (translateV (4*d) (outgoing d)) := by
    obtain ⟨hc,B,hB,hb⟩ := hv
    refine ⟨by unfold translateV; fun_prop,B,hB,fun n => ?_⟩
    rw [shift_four]
    exact hb _
  exact control_sub ht (control_factor hv (endRatio d))

theorem control_of_gap {d : ℝ} (hd : 0 < d) (hg : Controlled d (endpointGap d)) :
    Controlled d (outgoing d) := by
  have hi : Controlled d (endpointInput d) := by
    unfold endpointInput
    simpa only [div_eq_inv_mul] using
      control_factor hg (1-(endRatio d : ℂ))⁻¹
  obtain ⟨_,B,hB,hb⟩ := hi
  let C := B + ∑ i ∈ Finset.range 4, energy d (outgoing d) i
  have hBC : B ≤ C := le_add_of_nonneg_right (Finset.sum_nonneg fun i _ => energy_nonneg _ _ i)
  refine ⟨v_cont d,C,hB.trans hBC,?_⟩
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hl : n < 4
    · exact (Finset.single_le_sum (f := fun i => energy d (outgoing d) i)
        (fun i _ => energy_nonneg _ _ i) (Finset.mem_range.mpr hl)).trans
        (le_add_of_nonneg_left hB)
    obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show 4 ≤ n by omega)
    have hn := ih j (by omega)
    rw [show n=j+4 by omega, endpoint_energy hd]
    obtain ⟨hq,hu⟩ := ratio_range hd
    have hr := sub_nonneg.mpr hu.le
    have hs := mul_nonneg (mul_nonneg hq.le hr)
      (energy_nonneg d (outgoing d - endpointInput d) j)
    linarith only [hs,mul_le_mul_of_nonneg_left hn hq.le,
      mul_le_mul_of_nonneg_left ((hb j).trans hBC) hr]

theorem endpoint_control_iff {d : ℝ} (hd : 0 < d) :
    Controlled d (endpointGap d) ↔ Controlled d (outgoing d) :=
  ⟨control_of_gap hd, gap_of_control⟩

theorem endpoint_iff_rh {d : ℝ} {m : ZeroPoint → ℕ} (D : ContourData d m)
    (hg : Controlled d (higherPowers d)) :
    Controlled d (endpointGap d) ↔ RiemannHypothesis :=
  (endpoint_control_iff D.width).trans (v_control_iff_rh D hg)

#print axioms endpoint_ratio
#print axioms gamma_endpoint
#print axioms ratio_range
#print axioms gap_weighted
#print axioms block_gap
#print axioms endpoint_mix
#print axioms endpoint_energy
#print axioms gap_of_control
#print axioms control_of_gap
#print axioms endpoint_control_iff
#print axioms endpoint_iff_rh
theorem gap_energy {d : ℝ} (hd : 0 < d) (n : ℕ) :
    energy d (endpointGap d) n = (1-endRatio d)^2 * energy d (endpointInput d) n := by
  have he : endpointGap d = fun t => (1-(endRatio d : ℂ))*endpointInput d t := by
    funext t
    rw [endpointInput, mul_div_cancel₀ _ (ratio_ne hd)]
  conv_lhs => rw [he]
  unfold energy
  simp only [norm_mul,mul_pow]
  rw [intervalIntegral.integral_const_mul, ← Complex.ofReal_one, ← Complex.ofReal_sub,
    Complex.norm_real,Real.norm_eq_abs,sq_abs]

theorem endpoint_step {d : ℝ} (hd : 0 < d) (n : ℕ) {α : ℝ}
    (he : energy d (endpointGap d) n ≤ (1-endRatio d)^2*α*energy d (outgoing d) n) :
    energy d (outgoing d) (n+4) ≤
      (endRatio d+(1-endRatio d)*α)*energy d (outgoing d) n := by
  obtain ⟨hq,hu⟩ := ratio_range hd
  have hr := sub_pos.mpr hu
  rw [gap_energy hd, mul_assoc] at he
  have hi := (mul_le_mul_iff_right₀ (sq_pos_of_pos hr)).mp he
  rw [endpoint_energy hd]
  have hs := mul_nonneg (mul_nonneg hq.le hr.le)
    (energy_nonneg d (outgoing d - endpointInput d) n)
  linarith only [hs,mul_le_mul_of_nonneg_left hi hr.le]

theorem endpoint_geometric {d : ℝ} (hd : 0 < d) (N : ℕ) {α : ℝ} (ha : 0 ≤ α)
    (he : ∀ n ≥ N, energy d (endpointGap d) n ≤ (1-endRatio d)^2*α*energy d (outgoing d) n)
    (n : ℕ) (hn : N ≤ n) (j : ℕ) :
    energy d (outgoing d) (n+4*j) ≤
      (endRatio d+(1-endRatio d)*α)^j*energy d (outgoing d) n := by
  obtain ⟨hq,hu⟩ := ratio_range hd
  have hr := sub_pos.mpr hu
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc, pow_succ',mul_assoc]
    exact (endpoint_step hd _ (he _ (by omega))).trans (mul_le_mul_of_nonneg_left ih (by positivity))

#print axioms gap_energy
#print axioms endpoint_step
#print axioms endpoint_geometric
theorem endpoint_wave_floor {d : ℝ} (hd : 0 < d) (u : ℂ) (hu : ‖u‖ = 1) :
    0 < 1-endRatio d ∧ 1-endRatio d ≤ ‖u-(endRatio d : ℂ)‖ := by
  obtain ⟨hq,hr⟩ := ratio_range hd
  have h := norm_sub_norm_le u (endRatio d : ℂ)
  rw [hu,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hq] at h
  exact ⟨sub_pos.mpr hr,h⟩

def gapBlock (d t : ℝ) := -endpointGap d (t-d)/4
def interiorBlock (d t : ℝ) :=
  (((backward d : ℂ)-endRatio d)*outgoing d (t-d) +
    ((backward d : ℂ)-1)*(outgoing d t + outgoing d (t+d) + outgoing d (t+2*d)))/4

def throughScales (d : ℝ) (n : ℕ) (f : ℝ → ℂ) (k : ℤ) :=
  onParent d n k (flank (2*d) (flank d f)) 0

lemma flank_add (d : ℝ) (f g : ℝ → ℂ) : flank d (f+g) = flank d f + flank d g := by
  funext t
  simp only [flank,Pi.add_apply]
  ring

theorem gap_projected {d : ℝ} (hd : 0 < d) (n : ℕ) :
    cycleCoeff (residualProfile (4*d) (8*d) n) =
      throughScales d n (gapBlock d) + throughScales d n (interiorBlock d) := by
  have he : blockFour d (fineResidual d) = gapBlock d + interiorBlock d := by
    funext t
    rw [Pi.add_apply,gapBlock,interiorBlock]
    linear_combination (block_gap hd t)/4
  have hv := v_cont d
  have hc := gap_cont d
  have h1 : Continuous (gapBlock d) := by unfold gapBlock; fun_prop
  have h2 : Continuous (interiorBlock d) := by unfold interiorBlock; fun_prop
  funext k
  have h0 : cycleCoeff (residualProfile (4*d) (8*d) n) k =
      onParent d n k (fineResidual (4*d)) 0 := by simp [onParent]; rfl
  rw [h0,signed_three_scale hd,he,flank_add,flank_add,Pi.add_apply]
  simp only [throughScales,onParent,cycle_integral,Pi.add_apply,mul_add]
  exact intervalIntegral.integral_add
    ((four_cont d n k (flank_cont (2*d) (flank_cont d h1)) 0).intervalIntegrable _ _)
    ((four_cont d n k (flank_cont (2*d) (flank_cont d h2)) 0).intervalIntegrable _ _)

theorem projected_gap_test {d : ℝ} (hd : 0 < d) (n : ℕ) :
    let x := throughScales d n (gapBlock d)
    let y := throughScales d n (interiorBlock d)
    lowThree (residualProfile (4*d) (8*d) n) ≤ fourBudget d n ↔
      threePower x + threePower y + threeCross x y ≤ fourBudget d n := by
  change threePower (cycleCoeff _) ≤ _ ↔ _
  rw [gap_projected hd, three_split]

theorem projected_gap_suffices {d : ℝ} (hd : 0 < d)
    (hh : ∀ᶠ n : ℕ in atTop,
      2*(threePower (throughScales d n (gapBlock d)) +
         threePower (throughScales d n (interiorBlock d))) ≤ fourBudget d n) :
    ∀ᶠ n : ℕ in atTop, lowThree (residualProfile (4*d) (8*d) n) ≤ fourBudget d n := by
  filter_upwards [hh] with n hn
  let x := throughScales d n (gapBlock d)
  let y := throughScales d n (interiorBlock d)
  refine le_trans ?_ hn
  unfold lowThree threePower
  rw [gap_projected hd]
  simp only [Pi.add_apply]
  linarith only [two_norm_bound (x 0) (y 0),two_norm_bound (x 1) (y 1),
    two_norm_bound (x (-1)) (y (-1))]

#print axioms endpoint_wave_floor
#print axioms flank_add
#print axioms gap_projected
#print axioms projected_gap_test
#print axioms projected_gap_suffices
end Theorem11.Energy
