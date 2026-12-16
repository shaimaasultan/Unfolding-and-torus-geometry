import PrimeCycles
import PrimeScale

noncomputable section
open MeasureTheory AddCircle
namespace Theorem11.Energy

def foldEdge (r : ℝ) := Real.exp (2*Real.pi*(r-1/2))

theorem principal_fold : (-1:ℂ)^Complex.I = (Real.exp (-Real.pi) : ℂ) := by
  rw [Complex.cpow_def_of_ne_zero (by norm_num), Complex.log_neg_one,
    mul_assoc, Complex.I_mul_I, Complex.ofReal_exp]
  simp

theorem imaginary_carrier {L : ℂ} {a : ℝ} (h : L*(2*a) = Complex.I*Real.pi) (r : ℝ) :
    Complex.exp (-2*Complex.I*L*phase2 a r) = (foldEdge r : ℂ) := by
  unfold phase2 foldEdge
  rw [Complex.ofReal_exp]
  push_cast
  congr 1
  linear_combination (1-2*(r:ℂ))*Complex.I*h + (1-2*(r:ℂ))*Real.pi*Complex.I_mul_I

theorem fold_edges : foldEdge 0 = Real.exp (-Real.pi) ∧ foldEdge 1 = Real.exp Real.pi := by
  unfold foldEdge
  constructor <;> congr 1 <;> ring

theorem fold_reciprocal (r : ℝ) : foldEdge r * foldEdge (1-r) = 1 := by
  unfold foldEdge
  rw [← Real.exp_add, show 2*Real.pi*(r-1/2)+2*Real.pi*(1-r-1/2) = 0 by ring,
    Real.exp_zero]

theorem fold_balance (r : ℝ) : foldEdge r = foldEdge (1-r) ↔ r = 1/2 := by
  unfold foldEdge
  rw [Real.exp_eq_exp, mul_right_inj' (by positivity : 2*Real.pi ≠ 0)]
  constructor <;> intro h <;> linarith

theorem reciprocal_mode (f : ℝ → ℂ) (k : ℤ) :
    cycleCoeff (fun r => ((foldEdge r * foldEdge (1-r) : ℝ) : ℂ) * f r) k =
      cycleCoeff f k := by simp [fold_reciprocal]

theorem pure_mode (z : ℂ) (k : ℤ) :
    cycleCoeff (fun r => fourier k (r : UnitAddCircle) * z) k = z := by
  rw [cycle_integral]
  have h (r : ℝ) : fourier (-k) (r : UnitAddCircle) * (fourier k (r : UnitAddCircle) * z) = z := by
    rw [← mul_assoc, fourier_coe_apply, fourier_coe_apply, ← Complex.exp_add]
    push_cast
    ring_nf
    simp
  simp_rw [h]
  simp

/-- An auxiliary partition of the existing normalized cell. -/
def foldShare (r : ℝ) := foldEdge r / (foldEdge r + foldEdge (1-r))

theorem share_sum (r : ℝ) : foldShare r + foldShare (1-r) = 1 := by
  unfold foldShare
  rw [sub_sub_cancel, add_comm (foldEdge (1-r)), ← add_div]
  exact div_self (by unfold foldEdge; positivity)

def foldPart (f : ℝ → ℂ) (r : ℝ) := (foldShare r : ℂ)*f r
def mirrorPart (f : ℝ → ℂ) (r : ℝ) := (foldShare (1-r) : ℂ)*f r

theorem split_coeff {f : ℝ → ℂ} (hf : Continuous f) (k : ℤ) :
    cycleCoeff f k = cycleCoeff (foldPart f) k + cycleCoeff (mirrorPart f) k := by
  have hc : Continuous foldShare := by
    unfold foldShare foldEdge
    exact Continuous.div (by fun_prop) (by fun_prop) (fun r => by positivity)
  have hw : Continuous (fun r : ℝ => fourier (-k) (r : UnitAddCircle)) := by
    simp_rw [fourier_coe_apply]
    fun_prop
  rw [cycle_integral, cycle_integral, cycle_integral, ← intervalIntegral.integral_add]
  · apply intervalIntegral.integral_congr
    intro r _
    simp only [foldPart, mirrorPart, ← mul_add, ← add_mul, ← Complex.ofReal_add,
      share_sum, Complex.ofReal_one, one_mul]
  · exact (hw.mul (show Continuous (foldPart f) by unfold foldPart; fun_prop)).intervalIntegrable _ _
  · exact (hw.mul (show Continuous (mirrorPart f) by unfold mirrorPart; fun_prop)).intervalIntegrable _ _

def splitCost (f : ℝ → ℂ) (k : ℤ) :=
  2*(‖cycleCoeff (foldPart f) k‖^2 + ‖cycleCoeff (mirrorPart f) k‖^2)
def splitGap (f : ℝ → ℂ) (k : ℤ) :=
  ‖cycleCoeff (foldPart f) k - cycleCoeff (mirrorPart f) k‖^2

theorem split_power {f : ℝ → ℂ} (hf : Continuous f) (k : ℤ) :
    ‖cycleCoeff f k‖^2 + splitGap f k = splitCost f k := by
  rw [split_coeff hf]
  simp only [splitGap, splitCost, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
    Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im]
  ring

def foldLow (H : (ℝ → ℂ) → ℤ → ℝ) (d : ℝ) (n : ℕ) :=
  ∑ k ∈ Finset.Icc (-1:ℤ) 1,
    ((1+overlap d)*H (vProfile d (2*n)) k + H (vProfile d (2*n+1)) k)/2

theorem low_exact (d : ℝ) (n : ℕ) :
    cycleBand d n 1 + foldLow splitGap d n = foldLow splitCost d n := by
  have hc (j : ℕ) : Continuous (vProfile d j) := by
    have hv := v_cont d
    unfold vProfile cell
    fun_prop
  unfold cycleBand foldLow
  rw [Nat.cast_one, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro k _
  unfold cyclePower
  rw [← split_power (hc (2*n)), ← split_power (hc (2*n+1))]
  ring

theorem low_upper (d : ℝ) (n : ℕ) : cycleBand d n 1 ≤ foldLow splitCost d n := by
  rw [← low_exact]
  apply le_add_of_nonneg_right
  unfold foldLow splitGap overlap
  exact Finset.sum_nonneg fun _ _ => by positivity

theorem fold_threshold (d : ℝ) (n : ℕ) (C : ℝ) :
    cycleBand d n 1 ≤ C ↔ foldLow splitCost d n ≤ C + foldLow splitGap d n := by
  rw [← low_exact, add_le_add_iff_right]

open Filter in
theorem fold_drift {d δ : ℝ} (hd : 0 < d) (hδ : 0 < δ)
    (hc : ∀ᶠ n : ℕ in atTop, ∃ b : ℝ, 0 ≤ b ∧ CycleTail d (n+1) 1 b ∧
      foldLow splitCost d (n+1) + b + δ ≤
        8*(cellA d (n+1) - overlap d * cellA d n) + foldLow splitGap d (n+1)) :
    vTest d := by
  apply drift_suffices hd hδ
  filter_upwards [hc] with n hn
  obtain ⟨b,hb,ht,he⟩ := hn
  have hu := band_upper (by decide : 0 < (1:ℕ)) hb ht
  rw [Nat.cast_one, div_one] at hu
  linarith [low_exact d (n+1)]

#print axioms fold_threshold
#print axioms fold_drift
#print axioms principal_fold
#print axioms imaginary_carrier
#print axioms fold_edges
#print axioms fold_reciprocal
#print axioms fold_balance
#print axioms reciprocal_mode
#print axioms pure_mode
#print axioms share_sum
#print axioms split_coeff
#print axioms split_power
#print axioms low_exact
#print axioms low_upper
/-- Interference between the two shares of a single Fourier coefficient. -/
def edgeCross (f : ℝ → ℂ) (k : ℤ) :=
  ‖cycleCoeff f k‖^2 - ‖cycleCoeff (foldPart f) k‖^2 - ‖cycleCoeff (mirrorPart f) k‖^2

theorem edge_cross_re {f : ℝ → ℂ} (hf : Continuous f) (k : ℤ) :
    edgeCross f k = 2 * (cycleCoeff (foldPart f) k *
      star (cycleCoeff (mirrorPart f) k)).re := by
  unfold edgeCross
  rw [split_coeff hf]
  simp [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.mul_re]
  ring

theorem edge_cross_sign {f : ℝ → ℂ} (hf : Continuous f) (k : ℤ) :
    edgeCross f k ≤ 0 ↔ splitCost f k ≤ 2 * splitGap f k := by
  have h := split_power hf k
  unfold edgeCross
  unfold splitCost at *
  constructor <;> intro he <;> linarith

theorem share_continuous : Continuous foldShare := by
  unfold foldShare foldEdge
  exact Continuous.div (by fun_prop) (by fun_prop) (fun r => by positivity)

theorem edge_cross_sum {f : ℝ → ℂ} (hf : Continuous f) :
    HasSum (edgeCross f) (∫ r in (0:ℝ)..1,
      2 * foldShare r * foldShare (1-r) * ‖f r‖^2) := by
  have hp := share_continuous
  have ha : Continuous (foldPart f) := by unfold foldPart; fun_prop
  have hb : Continuous (mirrorPart f) := by unfold mirrorPart; fun_prop
  have hs := ((cycle_parseval hf).sub (cycle_parseval ha)).sub (cycle_parseval hb)
  rw [← intervalIntegral.integral_sub ((hf.norm.pow 2).intervalIntegrable _ _)
    ((ha.norm.pow 2).intervalIntegrable _ _),
    ← intervalIntegral.integral_sub (((hf.norm.pow 2).sub (ha.norm.pow 2)).intervalIntegrable _ _)
    ((hb.norm.pow 2).intervalIntegrable _ _)] at hs
  have he (r : ℝ) : ‖f r‖^2 - ‖foldPart f r‖^2 - ‖mirrorPart f r‖^2 =
      2 * foldShare r * foldShare (1-r) * ‖f r‖^2 := by
    simp only [foldPart, mirrorPart, norm_mul, Complex.norm_real, Real.norm_eq_abs,
      mul_pow, sq_abs]
    rw [show foldShare (1-r) = 1 - foldShare r by linarith [share_sum r]]
    ring
  simp_rw [he] at hs
  exact hs

theorem edge_total_nonneg {f : ℝ → ℂ} (hf : Continuous f) :
    0 ≤ ∑' k, edgeCross f k := by
  rw [(edge_cross_sum hf).tsum_eq]
  apply intervalIntegral.integral_nonneg zero_le_one
  intro r _
  unfold foldShare foldEdge
  positivity

def residualProfile (d h : ℝ) (n : ℕ) (r : ℝ) := fineResidual d (cell h n r)

theorem residual_cont {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    Continuous (residualProfile d h n) := by
  have hc := continuous_prime_error d
  unfold residualProfile cell
  simp_rw [centered_three hd]
  fun_prop

def edgePowerSum (f : ℝ → ℂ) :=
  ∑' k : ℤ, (‖cycleCoeff (foldPart f) k‖^2 + ‖cycleCoeff (mirrorPart f) k‖^2 +
    edgeCross f k)

theorem folded_dominance {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) :
    sectorMean 1 d h n ≤ sectorMean (-1) d h n ↔
      edgePowerSum (residualProfile d h n) ≤ 16 * sameMean d h n := by
  rw [dominance_iff_fine hd hh]
  have he (f : ℝ → ℂ) : edgePowerSum f = ∑' k : ℤ, ‖cycleCoeff f k‖^2 := by
    unfold edgePowerSum edgeCross
    apply tsum_congr
    intro k
    ring
  rw [he, (cycle_parseval (residual_cont hd h n)).tsum_eq]
  rfl

open Filter in
theorem folded_suffices {d h : ℝ} (hd : 0 < d) (hh : 0 < h)
    (hs : ∀ᶠ n in atTop, edgePowerSum (residualProfile d h n) ≤ 16 * sameMean d h n) :
    Subexp h (contrast d) := by
  apply dominance_suffices hd hh
  filter_upwards [hs] with n hn
  exact (folded_dominance hd hh n).mpr hn

theorem edge_share_crossing (r : ℝ) :
    foldShare r < foldShare (1-r) ↔ r < 1/2 := by
  unfold foldShare
  rw [sub_sub_cancel, add_comm (foldEdge (1-r)),
    div_lt_div_iff_of_pos_right (by unfold foldEdge; positivity)]
  unfold foldEdge
  rw [Real.exp_lt_exp, mul_lt_mul_iff_right₀ (by positivity : 0 < 2 * Real.pi)]
  constructor <;> intro h <;> linarith

theorem edge_pair_sign (r x y : ℝ) :
    (foldShare r * x) * (foldShare (1-r) * y) < 0 ↔ x*y < 0 := by
  rw [show foldShare r * x * (foldShare (1-r) * y) =
    (foldShare r * foldShare (1-r)) * (x*y) by ring]
  have hp : 0 < foldShare r * foldShare (1-r) := by unfold foldShare foldEdge; positivity
  have he : foldShare r * foldShare (1-r) * (x*y) < foldShare r * foldShare (1-r) * 0 ↔ x*y < 0 :=
    mul_lt_mul_iff_right₀ hp
  simpa only [mul_zero] using he

#print axioms edge_share_crossing
#print axioms edge_pair_sign
#print axioms edge_cross_re
#print axioms edge_cross_sign
#print axioms share_continuous
#print axioms edge_cross_sum
#print axioms edge_total_nonneg
#print axioms residual_cont
#print axioms folded_dominance
#print axioms folded_suffices
/-- Dyadic transfer on the same residual, with kernel width d fixed. -/
theorem edge_children (r : ℝ) :
    foldEdge (r/2)^2 = Real.exp (-Real.pi) * foldEdge r ∧
    foldEdge (r/2+1/2)^2 = Real.exp Real.pi * foldEdge r := by
  unfold foldEdge
  constructor <;> rw [sq, ← Real.exp_add, ← Real.exp_add] <;> congr 1 <;> ring

def freqSample (f : ℝ → ℂ) (u : ℝ) :=
  ∫ r in (0:ℝ)..1, Complex.exp (-2 * Real.pi * Complex.I * u * r) * f r

theorem freq_integer (f : ℝ → ℂ) (k : ℤ) :
    freqSample f k = cycleCoeff f k := by
  rw [cycle_integral]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [fourier_coe_apply]
  push_cast
  ring_nf

theorem freq_split {f : ℝ → ℂ} (hf : Continuous f) (u : ℝ) :
    2 * freqSample f u =
      freqSample (fun r => f (r/2)) (u/2) +
      Complex.exp (-Real.pi * Complex.I * u) * freqSample (fun r => f (r/2+1/2)) (u/2) := by
  let g := fun r : ℝ => Complex.exp (-2 * Real.pi * Complex.I * u * r) * f r
  have hg : Continuous g := by unfold g; fun_prop
  have hl := intervalIntegral.integral_comp_div (a := (0:ℝ)) (b := 1) g (by norm_num : (2:ℝ) ≠ 0)
  have hr := intervalIntegral.integral_comp_div_add (a := (0:ℝ)) (b := 1) g
    (by norm_num : (2:ℝ) ≠ 0) (1/2)
  rw [zero_div, Complex.real_smul, Complex.ofReal_ofNat] at hl
  rw [zero_div, zero_add, show (1:ℝ)/2+1/2=1 by norm_num, Complex.real_smul, Complex.ofReal_ofNat] at hr
  have hs : 2 * (∫ r in (0:ℝ)..1, g r) =
      (∫ r in (0:ℝ)..1, g (r/2)) + (∫ r in (0:ℝ)..1, g (r/2+1/2)) := by
    rw [hl, hr, ← mul_add, intervalIntegral.integral_add_adjacent_intervals
      (hg.intervalIntegrable _ _) (hg.intervalIntegrable _ _)]
  unfold freqSample
  rw [hs, ← intervalIntegral.integral_const_mul]
  congr 1
  · apply intervalIntegral.integral_congr
    intro r _
    dsimp only [g]
    push_cast
    ring_nf
  · apply intervalIntegral.integral_congr
    intro r _
    dsimp only [g]
    rw [← mul_assoc, ← Complex.exp_add]
    push_cast
    ring_nf

theorem residual_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) (u : ℝ) :
    2 * freqSample (residualProfile d (2*h) n) u =
      freqSample (residualProfile d h (2*n)) (u/2) +
      Complex.exp (-Real.pi * Complex.I * u) * freqSample (residualProfile d h (2*n+1)) (u/2) := by
  rw [freq_split (residual_cont hd _ _)]
  have hl : (fun r => residualProfile d (2*h) n (r/2)) = residualProfile d h (2*n) := by
    funext r
    unfold residualProfile cell
    push_cast
    ring_nf
  have hr : (fun r => residualProfile d (2*h) n (r/2+1/2)) = residualProfile d h (2*n+1) := by
    funext r
    unfold residualProfile cell
    push_cast
    ring_nf
  rw [hl, hr]

theorem first_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    2 * cycleCoeff (residualProfile d (2*h) n) 1 =
    freqSample (residualProfile d h (2*n)) (1/2) -
    freqSample (residualProfile d h (2*n+1)) (1/2) := by
  rw [← freq_integer, Int.cast_one, residual_transfer hd, Complex.ofReal_one, mul_one, neg_mul,
    Complex.exp_neg, Complex.exp_pi_mul_I]
  simp [sub_eq_add_neg]

theorem mean_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    2 * cycleCoeff (residualProfile d (2*h) n) 0 =
    cycleCoeff (residualProfile d h (2*n)) 0 +
    cycleCoeff (residualProfile d h (2*n+1)) 0 := by
  simp only [← freq_integer, Int.cast_zero]
  rw [residual_transfer hd]
  simp

theorem second_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    2 * cycleCoeff (residualProfile d (2*h) n) 2 =
    cycleCoeff (residualProfile d h (2*n)) 1 +
    cycleCoeff (residualProfile d h (2*n+1)) 1 := by
  simp only [← freq_integer, Int.cast_one, Int.cast_ofNat]
  rw [residual_transfer hd, div_self (by norm_num : (2:ℝ) ≠ 0)]
  have he : Complex.exp (-(Real.pi:ℂ) * Complex.I * 2) = 1 := by
    rw [mul_two, Complex.exp_add, neg_mul, Complex.exp_neg, Complex.exp_pi_mul_I]
    norm_num
  rw [Complex.ofReal_ofNat, he, one_mul]

theorem negative_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    2 * cycleCoeff (residualProfile d (2*h) n) (-1) =
    freqSample (residualProfile d h (2*n)) (-1/2) -
    freqSample (residualProfile d h (2*n+1)) (-1/2) := by
  rw [← freq_integer, Int.cast_neg, Int.cast_one, residual_transfer hd,
    Complex.ofReal_neg, Complex.ofReal_one, mul_neg_one, neg_mul, neg_neg,
    Complex.exp_pi_mul_I]
  simp [sub_eq_add_neg]

def lowThree (f : ℝ → ℂ) :=
  ‖cycleCoeff f 0‖^2 + ‖cycleCoeff f 1‖^2 + ‖cycleCoeff f (-1)‖^2
def halfThree (f : ℝ → ℂ) :=
  ‖cycleCoeff f 0‖^2 + ‖freqSample f (1/2)‖^2 + ‖freqSample f (-1/2)‖^2
def transferLoss (f g : ℝ → ℂ) :=
  (‖cycleCoeff f 0 - cycleCoeff g 0‖^2 +
   ‖freqSample f (1/2) + freqSample g (1/2)‖^2 +
   ‖freqSample f (-1/2) + freqSample g (-1/2)‖^2)/4

lemma transfer_pair (a b c : ℂ) (he : 2*c = a+b) :
    ‖c‖^2 + ‖a-b‖^2/4 = (‖a‖^2+‖b‖^2)/2 := by
  rw [show c = (a+b)/2 by rw [← he]; ring]
  rw [norm_div, div_pow]
  simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
    Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im]
  norm_num
  ring

lemma transfer_odd (a b c : ℂ) (he : 2*c = a-b) :
    ‖c‖^2 + ‖a+b‖^2/4 = (‖a‖^2+‖b‖^2)/2 := by
  simpa using transfer_pair a (-b) c (by rw [he, sub_eq_add_neg])

theorem transfer_energy {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    lowThree (residualProfile d (2*h) n) +
      transferLoss (residualProfile d h (2*n)) (residualProfile d h (2*n+1)) =
    (halfThree (residualProfile d h (2*n)) + halfThree (residualProfile d h (2*n+1)))/2 := by
  unfold lowThree halfThree transferLoss
  linarith only [transfer_pair _ _ _ (mean_transfer hd h n),
    transfer_odd _ _ _ (first_transfer hd h n), transfer_odd _ _ _ (negative_transfer hd h n)]

def frequencyExcess (f : ℝ → ℂ) := halfThree f - lowThree f

theorem transfer_contraction_iff {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    lowThree (residualProfile d (2*h) n) ≤
      (lowThree (residualProfile d h (2*n)) + lowThree (residualProfile d h (2*n+1)))/2 ↔
    (frequencyExcess (residualProfile d h (2*n)) +
      frequencyExcess (residualProfile d h (2*n+1)))/2 ≤
      transferLoss (residualProfile d h (2*n)) (residualProfile d h (2*n+1)) := by
  unfold frequencyExcess
  constructor <;> intro he <;> linarith only [he, transfer_energy hd h n]

theorem inherited_fold {f : ℝ → ℂ} (hf : Continuous f) (u : ℝ) :
    2 * freqSample (foldPart f) u =
      freqSample (fun r => (foldShare (r/2) : ℂ) * f (r/2)) (u/2) +
      Complex.exp (-Real.pi * Complex.I * u) *
      freqSample (fun r => (foldShare (r/2+1/2) : ℂ) * f (r/2+1/2)) (u/2) := by
  have hp := share_continuous
  exact freq_split (show Continuous (foldPart f) by unfold foldPart; fun_prop) u

#print axioms inherited_fold
#print axioms transfer_contraction_iff
#print axioms negative_transfer
#print axioms transfer_energy
#print axioms edge_children
#print axioms freq_integer
#print axioms freq_split
#print axioms residual_transfer
#print axioms first_transfer
#print axioms mean_transfer
#print axioms second_transfer
/-- Simultaneous dyadic refinement of the kernel and the cell. -/
theorem sibling_ratio (r : ℝ) : foldEdge (r/2+1/2) / foldEdge (r/2) = Real.exp Real.pi := by
  unfold foldEdge
  rw [← Real.exp_sub]
  congr 1
  ring

theorem normalized_step {m : ℝ} (hm : 0 < m) (r : ℝ) :
    (foldEdge (r+1/m) / foldEdge r) ^ (m/2) = Real.exp Real.pi := by
  unfold foldEdge
  rw [← Real.exp_sub, ← Real.exp_mul]
  congr 1
  field_simp
  ring

theorem double_middle (d : ℝ) : middle (2*d) = middle d ^ 2 - 2 := by
  rw [(reciprocal_weights _).2, (reciprocal_weights _).2]
  have hf : forward (2*d) = forward d ^ 2 := by
    unfold forward
    rw [sq, ← Real.exp_add]
    congr 1
    ring
  have hb : backward (2*d) = backward d ^ 2 := by
    unfold backward
    rw [sq, ← Real.exp_add]
    congr 1
    ring
  have hi : (forward d : ℂ) * backward d = 1 := by exact_mod_cast (reciprocal_weights d).1
  rw [hf, hb]
  push_cast
  linear_combination -2 * hi

def residualMix (d t : ℝ) :=
  (fineResidual d (t-2*d) + (middle d+2)*fineResidual d (t-d) +
    (2*middle d+2)*fineResidual d t + (middle d+2)*fineResidual d (t+d) +
    fineResidual d (t+2*d))/4

theorem residual_double {d : ℝ} (hd : 0 < d) (t : ℝ) :
    fineResidual (2*d) t = residualMix d t := by
  rw [centered_three (by positivity : 0 < 2*d), double_middle]
  unfold residualMix
  simp_rw [prime_dyadic hd, centered_three hd]
  ring_nf

def mixedChild (d h : ℝ) (j : ℕ) (r : ℝ) := residualMix d (cell h j r)

theorem simultaneous_transfer {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) (u : ℝ) :
    2 * freqSample (residualProfile (2*d) (2*h) n) u =
      freqSample (mixedChild d h (2*n)) (u/2) +
      Complex.exp (-Real.pi * Complex.I * u) * freqSample (mixedChild d h (2*n+1)) (u/2) := by
  rw [residual_transfer (by positivity : 0 < 2*d)]
  have he (j : ℕ) : residualProfile (2*d) h j = mixedChild d h j :=
    funext fun _ => residual_double hd _
  rw [he, he]

def kernelChange (d h : ℝ) (j : ℕ) :=
  halfThree (mixedChild d h j) - lowThree (residualProfile d h j)

theorem simultaneous_balance {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    lowThree (residualProfile (2*d) (2*h) n) -
      (lowThree (residualProfile d h (2*n)) + lowThree (residualProfile d h (2*n+1)))/2 =
    (kernelChange d h (2*n) + kernelChange d h (2*n+1))/2 -
      transferLoss (mixedChild d h (2*n)) (mixedChild d h (2*n+1)) := by
  have ht := transfer_energy (by positivity : 0 < 2*d) h n
  have he (j : ℕ) : residualProfile (2*d) h j = mixedChild d h j :=
    funext fun _ => residual_double hd _
  rw [he, he] at ht
  unfold kernelChange
  linarith only [ht]

#print axioms sibling_ratio
#print axioms normalized_step
#print axioms double_middle
#print axioms residual_double
#print axioms simultaneous_transfer
#print axioms simultaneous_balance
/-- A calibrated boundary case where the wider kernel first sees the prime 2. -/
def entryWidth := Real.log 2 / 6
def entryAngle := 3 / (2 * Real.log 2)

theorem entry_pos : 0 < entryWidth := by
  unfold entryWidth
  exact div_pos (Real.log_pos (by norm_num)) (by norm_num)

theorem entry_calibrated :
    entryAngle ∈ Set.Ioo 0 Real.pi ∧ gammaWidth (height entryAngle) = entryWidth := by
  have hl := Real.log_lt_sub_one_of_pos (by norm_num : (0:ℝ) < 2⁻¹)
    (by norm_num : (2:ℝ)⁻¹ ≠ 1)
  rw [Real.log_inv] at hl
  have hp : 0 < Real.log 2 := by linarith
  have hs := Real.sin_lt (by positivity : 0 < Real.pi/6)
  rw [Real.sin_pi_div_six] at hs
  have ha : entryAngle ∈ Set.Ioo 0 Real.pi := by
    unfold entryAngle
    refine ⟨by positivity, lt_trans (b := (3:ℝ)) ?_ (by linarith)⟩
    rw [div_lt_iff₀ (by positivity)]
    linarith
  refine ⟨ha, ?_⟩
  rw [gamma_width ha]
  unfold entryAngle entryWidth
  field_simp
  ring

lemma before_two {t w : ℝ} (h : t+w ≤ Real.log 2) : primes w t = 0 := by
  rw [only_two (h.trans_lt (Real.log_lt_log (by norm_num) (by norm_num : (2:ℝ) < 3)))]
  unfold primeTerm
  push_cast
  rw [max_eq_left (show w - |t - Real.log 2| ≤ 0 by linarith [neg_le_abs (t - Real.log 2)])]
  simp

lemma entry_fine_zero {t : ℝ} (ht : t ≤ 4*entryWidth) : fineResidual entryWidth t = 0 := by
  have hd := entry_pos
  have he : Real.log 2 = 6*entryWidth := by unfold entryWidth; ring
  rw [fine_identity hd, contrast, before_two (by linarith : t+2*entryWidth ≤ Real.log 2),
    before_two (by linarith : t+entryWidth ≤ Real.log 2)]
  ring

theorem entry_children (j : ℕ) (hj : j ≤ 1) :
    lowThree (residualProfile entryWidth (2*entryWidth) j) = 0 := by
  have hz (k : ℤ) : cycleCoeff (residualProfile entryWidth (2*entryWidth) j) k = 0 := by
    rw [cycle_integral]
    have hh : (j:ℝ) ≤ 1 := by exact_mod_cast hj
    have he : (∫ _r in (0:ℝ)..1, (0:ℂ)) = 0 := by simp
    refine Eq.trans ?_ he
    apply intervalIntegral.integral_congr
    intro r hr
    rw [Set.uIcc_of_le zero_le_one] at hr
    dsimp only [residualProfile,cell]
    have hm : (j:ℝ)+r ≤ 2 := by linarith [hr.2]
    have hle : 2*entryWidth*((j:ℝ)+r) ≤ 4*entryWidth := by
      linarith [mul_le_mul_of_nonneg_left hm entry_pos.le]
    rw [entry_fine_zero hle, mul_zero]
  simp [lowThree,hz]

def entryRamp (r : ℝ) := 4 * (Real.log 2 / Real.sqrt 2) *
  (max 0 (4*entryWidth*r - 2*entryWidth) / (4*entryWidth)^2)

theorem entry_parent (r : ℝ) (hr : r ≤ 1) :
    residualProfile (2*entryWidth) (2*(2*entryWidth)) 0 r = (entryRamp r : ℂ) := by
  have hd := entry_pos
  have he : Real.log 2 = 6*entryWidth := by unfold entryWidth; ring
  have hm := log_margin
  rw [Real.log_div (by norm_num : (3:ℝ) ≠ 0) (by norm_num : (2:ℝ) ≠ 0)] at hm
  have ht : 4*entryWidth*r ≤ 4*entryWidth := mul_le_of_le_one_right (by positivity) hr
  have hp : IsPrimePow (2:ℕ) := (Nat.prime_iff.mp Nat.prime_two).isPrimePow
  simp only [residualProfile,cell,Nat.cast_zero,zero_add,show 2*(2*entryWidth) = 4*entryWidth by ring]
  rw [fine_identity (by positivity : 0 < 2*entryWidth), contrast,
    show 2*(2*entryWidth) = 4*entryWidth by ring,
    before_two (by linarith : 4*entryWidth*r+2*entryWidth ≤ Real.log 2),
    only_two (by linarith : 4*entryWidth*r+4*entryWidth < Real.log 3)]
  simp only [primeTerm,vm,if_pos hp,Nat.prime_two.minFac_eq,Nat.cast_ofNat,
    abs_of_nonpos (by linarith : 4*entryWidth*r - Real.log 2 ≤ 0),
    show 4*entryWidth - -(4*entryWidth*r - Real.log 2) = 4*entryWidth*r - 2*entryWidth by linarith,
    entryRamp]
  push_cast
  ring

theorem entry_mean_pos : 0 <
    ‖cycleCoeff (residualProfile (2*entryWidth) (2*(2*entryWidth)) 0) 0‖^2 := by
  have hd := entry_pos
  have hp := Real.log_pos (by norm_num : (1:ℝ) < 2)
  have hi : 0 < ∫ r in (0:ℝ)..1, entryRamp r := by
    have hc : Continuous entryRamp := by unfold entryRamp; fun_prop
    have hh : 0 < entryRamp 1 := by
      unfold entryRamp
      have hx : 0 < max 0 (4*entryWidth*1 - 2*entryWidth) :=
        lt_max_of_lt_right (by linarith)
      positivity
    have hl := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
      zero_lt_one (continuous_const (y := (0:ℝ))).continuousOn hc.continuousOn
      (fun r _ => by unfold entryRamp; positivity)
      ⟨1,⟨zero_le_one,le_rfl⟩,hh⟩
    simpa using hl
  rw [constant_cycle]
  have he : (∫ r in (0:ℝ)..1, residualProfile (2*entryWidth) (2*(2*entryWidth)) 0 r) =
      (∫ r in (0:ℝ)..1, (entryRamp r : ℂ)) := by
    apply intervalIntegral.integral_congr
    intro r hr
    rw [Set.uIcc_of_le zero_le_one] at hr
    exact entry_parent r hr.2
  rw [he, intervalIntegral.integral_ofReal, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hi]
  positivity

theorem calibrated_increase :
    let d := gammaWidth (height entryAngle)
    (lowThree (residualProfile d (2*d) 0) + lowThree (residualProfile d (2*d) 1))/2 <
      lowThree (residualProfile (2*d) (2*(2*d)) 0) := by
  dsimp only
  rw [entry_calibrated.2, entry_children 0 (by decide), entry_children 1 (by decide)]
  unfold lowThree
  have h := entry_mean_pos
  norm_num
  positivity

#print axioms entry_pos
#print axioms entry_calibrated
#print axioms before_two
#print axioms entry_fine_zero
#print axioms entry_children
#print axioms entry_parent
#print axioms entry_mean_pos
#print axioms calibrated_increase
def fiveGain (M c : ℝ) := (1+c)*(M+2*c)/2

theorem five_mode (M c : ℝ) (f : ℝ → ℂ) (d t : ℝ)
    (he : ∀ x, f (x-d) + f (x+d) = 2*(c:ℂ)*f x) :
    (f (t-2*d) + ((M:ℂ)+2)*f (t-d) + (2*(M:ℂ)+2)*f t +
      ((M:ℂ)+2)*f (t+d) + f (t+2*d))/4 = (fiveGain M c : ℂ)*f t := by
  have hl := he (t-d)
  have hr := he (t+d)
  rw [sub_add_cancel, show t-d-d=t-2*d by ring] at hl
  rw [add_sub_cancel_right, show t+d+d=t+2*d by ring] at hr
  unfold fiveGain
  push_cast
  linear_combination hl/4 + hr/4 + ((M:ℂ)+2+2*c)/4 * he t

theorem high_gain {M c : ℝ} (hm : 2 ≤ M) (hu : M ≤ 3)
    (hl : -1 ≤ c) (hc : c ≤ -1/2) :
    0 ≤ fiveGain M c ∧ fiveGain M c ≤ 1/2 := by
  unfold fiveGain
  have h1 : 0 ≤ 1+c := by linarith
  have h2 : 0 ≤ M+2*c := by linarith
  constructor
  · positivity
  · nlinarith [mul_nonneg h1 (show 0 ≤ 2-(M+2*c) by linarith)]

theorem low_gain {M c : ℝ} (hm : 2 ≤ M) (hc : 0 ≤ c) : 1 ≤ fiveGain M c := by
  unfold fiveGain
  nlinarith [mul_nonneg hc (show 0 ≤ M by linarith)]

#print axioms five_mode
#print axioms high_gain
#print axioms low_gain
/-- Exact contact on the right of a parent window of width 4d. -/
def midpointHit (d : ℝ) (n p : ℕ) : Prop :=
  Nat.Prime p ∧ Real.log p = (4*(n:ℝ)+6)*d

theorem hit_geometry (d : ℝ) (n p : ℕ) :
    midpointHit d n p ↔ Nat.Prime p ∧
      Real.log p = cell (4*d) n (1/2) + 4*d := by
  unfold midpointHit cell
  rw [show (4*(n:ℝ)+6)*d = 4*d*(n+1/2)+4*d by ring]

lemma prime_log_multiple {p q i j : ℕ} (hp : Nat.Prime p) (hq : Nat.Prime q)
    (hi : 0 < i) (h : (i:ℝ)*Real.log p = (j:ℝ)*Real.log q) : p = q := by
  have he : (p:ℝ)^i = (q:ℝ)^j := by
    have h1 := hp.pos
    have h2 := hq.pos
    apply Real.log_injOn_pos (show 0 < (p:ℝ)^i by positivity)
      (show 0 < (q:ℝ)^j by positivity)
    rw [Real.log_pow, Real.log_pow, h]
  have hn : p^i = q^j := by exact_mod_cast he
  have hd : p ∣ q^j := hn ▸ (dvd_pow_self p hi.ne')
  exact ((Nat.dvd_prime hq).mp (hp.dvd_of_dvd_pow hd)).resolve_left hp.ne_one

theorem hit_unique {d : ℝ} (hd : 0 < d) {n m p q : ℕ}
    (hn : midpointHit d n p) (hm : midpointHit d m q) : n = m ∧ p = q := by
  have he : p = q := by
    apply prime_log_multiple (i := 4*m+6) (j := 4*n+6) hn.1 hm.1 (by omega)
    rw [hn.2,hm.2]
    push_cast
    ring
  have hl := hn.2
  rw [he,hm.2] at hl
  have hh := mul_right_cancel₀ hd.ne' hl
  exact ⟨by exact_mod_cast (show (n:ℝ) = m by linarith),he⟩

theorem hit_no_double {d : ℝ} (hd : 0 < d) {n m p q : ℕ}
    (hn : midpointHit d n p) (hm : midpointHit (2*d) m q) : False := by
  have he : p = q := by
    apply prime_log_multiple (i := 2*(4*m+6)) (j := 4*n+6) hn.1 hm.1 (by omega)
    rw [hn.2,hm.2]
    push_cast
    ring
  have hl := hn.2
  rw [he,hm.2,show (4*(m:ℝ)+6)*(2*d) = (2*(4*m+6))*d by ring] at hl
  have hh := mul_right_cancel₀ hd.ne' hl
  have hi : 2*(4*m+6) = 4*n+6 := by exact_mod_cast hh
  omega

open Filter in
theorem eventually_no_hit {d : ℝ} (hd : 0 < d) :
    ∀ᶠ n : ℕ in atTop, ∀ p, ¬midpointHit d n p := by
  by_cases h : ∃ m q, midpointHit d m q
  · obtain ⟨m,q,hm⟩ := h
    filter_upwards [eventually_gt_atTop m] with n hn p hp
    exact hn.ne (hit_unique hd hm hp).1
  · exact Eventually.of_forall fun n p hp => h ⟨n,p,hp⟩

def primeWeight (p : ℕ) := Real.log p / Real.sqrt p

theorem hit_track {d : ℝ} (hd : 0 < d) {n p : ℕ} (hh : midpointHit d n p) :
    let t := cell (4*d) n (1/2)
    4*signedTerm (2*d) p t = 0 ∧
    4*signedTerm (4*d) p t = primeWeight p/(4*d) ∧
    4*signedTerm (8*d) p t = primeWeight p*(3-4*Real.cosh (2*d)^2)/(16*d) := by
  have hp := hh.1
  have he := ((hit_geometry d n p).mp hh).2
  have hv : IsPrimePow p := (Nat.prime_iff.mp hp).isPrimePow
  have ha : |cell (4*d) n (1/2)-Real.log p| = 4*d := by
    rw [he,abs_of_nonpos (by linarith)]
    ring
  dsimp only
  simp only [signedTerm, if_pos hp, primeTerm, vm, if_pos hv, hp.minFac_eq, ha,
    primeWeight, show 8*d/4 = 2*d by ring,
    max_eq_left (show 2*d-4*d ≤ 0 by linarith),
    max_eq_left (show 2*(2*d)-4*d ≤ 0 by linarith),
    max_eq_left (show 4*d-4*d ≤ 0 by linarith),
    max_eq_right (show 0 ≤ 2*(4*d)-4*d by linarith),
    max_eq_right (show 0 ≤ 8*d-4*d by linarith),
    max_eq_right (show 0 ≤ 2*(8*d)-4*d by linarith)]
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring

theorem hit_sign_change {d : ℝ} (hd : 0 < d) {n p : ℕ} (hh : midpointHit d n p) :
    let t := cell (4*d) n (1/2)
    0 < 4*signedTerm (4*d) p t ∧ 4*signedTerm (8*d) p t < 0 := by
  have hw : 0 < primeWeight p := by
    have h1 : (1:ℝ) < p := by exact_mod_cast hh.1.one_lt
    exact div_pos (Real.log_pos h1) (Real.sqrt_pos.mpr (by linarith))
  have hc := Real.one_lt_cosh.mpr (by positivity : 2*d ≠ 0)
  dsimp only
  rw [(hit_track hd hh).2.1,(hit_track hd hh).2.2]
  exact ⟨by positivity, div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hw (by nlinarith)) (by positivity)⟩

#print axioms hit_geometry
#print axioms prime_log_multiple
#print axioms hit_unique
#print axioms hit_no_double
#print axioms eventually_no_hit
#print axioms hit_track
#print axioms hit_sign_change
/-- Outer part of the widened support, on either side of the parent. -/
def outerPrime (d : ℝ) (n p : ℕ) : Prop :=
  Nat.Prime p ∧ 4*d ≤ |Real.log p - cell (4*d) n (1/2)| ∧
    |Real.log p - cell (4*d) n (1/2)| < 6*d

lemma outer_distance {d : ℝ} (hd : 0 < d) {n p : ℕ} (ho : outerPrime d n p)
    {r : ℝ} (hr : r ∈ Set.Icc (0:ℝ) 1) :
    2*d ≤ |cell (4*d) n r - Real.log p| := by
  have hu := ho.2.1
  unfold cell at *
  rcases le_abs.mp hu with h | h
  · exact le_trans (by nlinarith [hr.2]) (neg_le_abs _)
  · exact le_trans (by nlinarith [hr.1]) (le_abs_self _)

theorem outer_ramp {d : ℝ} (hd : 0 < d) {n p : ℕ} (ho : outerPrime d n p)
    {r : ℝ} (hr : r ∈ Set.Icc (0:ℝ) 1) :
    let t := cell (4*d) n r
    4*signedTerm d p t = 0 ∧
    4*signedTerm (2*d) p t =
      primeWeight p * max 0 (4*d - |t - Real.log p|) / (4*d^2) := by
  have hp := ho.1
  have hv : IsPrimePow p := (Nat.prime_iff.mp hp).isPrimePow
  have hu := outer_distance hd ho hr
  dsimp only
  simp only [signedTerm,if_pos hp,primeTerm,vm,if_pos hv,hp.minFac_eq,primeWeight,
    show 2*(2*d) = 4*d by ring,
    max_eq_left (sub_nonpos.mpr hu),
    max_eq_left (sub_nonpos.mpr (show d ≤ |cell (4*d) n r - Real.log p| by linarith))]
  constructor <;> field_simp <;> ring

theorem outer_nonneg {d : ℝ} (hd : 0 < d) {n p : ℕ} (ho : outerPrime d n p)
    {r : ℝ} (hr : r ∈ Set.Icc (0:ℝ) 1) :
    0 ≤ 4*signedTerm (2*d) p (cell (4*d) n r) := by
  rw [(outer_ramp hd ho hr).2]
  have h1 : (1:ℝ) < p := by exact_mod_cast ho.1.one_lt
  have hw := Real.log_pos h1
  unfold primeWeight
  positivity

theorem outer_pair {d : ℝ} (hd : 0 < d) {n p q : ℕ}
    (hp : outerPrime d n p) (hq : outerPrime d n q)
    {r : ℝ} (hr : r ∈ Set.Icc (0:ℝ) 1) :
    0 ≤ (4*signedTerm (2*d) p (cell (4*d) n r)) *
      (4*signedTerm (2*d) q (cell (4*d) n r)) :=
  mul_nonneg (outer_nonneg hd hp hr) (outer_nonneg hd hq hr)

theorem outer_reversal {d : ℝ} (hd : 0 < d) {n p : ℕ} (ho : outerPrime d n p) :
    let t := cell (4*d) n (1/2)
    0 < signedTerm (4*d) p t ∧ signedTerm (16*d) p t < 0 := by
  have hp := ho.1
  have hv : IsPrimePow p := (Nat.prime_iff.mp hp).isPrimePow
  have h1 : (1:ℝ) < p := by exact_mod_cast hp.one_lt
  have hw : 0 < Real.log p / Real.sqrt p :=
    div_pos (Real.log_pos h1) (Real.sqrt_pos.mpr (by linarith))
  have hl := ho.2.1
  have hu := ho.2.2
  rw [abs_sub_comm] at hl hu
  let x := |cell (4*d) n (1/2) - Real.log p|
  have hx : 4*d ≤ x := hl
  have hy : x < 6*d := hu
  dsimp only
  simp only [signedTerm,if_pos hp,primeTerm,vm,if_pos hv,hp.minFac_eq,
    max_eq_left (sub_nonpos.mpr hl),
    max_eq_right (show 0 ≤ 2*(4*d)-|cell (4*d) n (1/2) - Real.log p| by linarith),
    max_eq_right (show 0 ≤ 2*(16*d)-|cell (4*d) n (1/2) - Real.log p| by linarith),
    max_eq_right (show 0 ≤ 16*d-|cell (4*d) n (1/2) - Real.log p| by linarith),zero_div,mul_zero,sub_zero]
  constructor
  · exact mul_pos hw (div_pos (by linarith) (by positivity))
  · rw [sub_neg, mul_left_comm (Real.cosh _ ^ 2)]
    apply mul_lt_mul_of_pos_left _ hw
    have hc := Real.one_lt_cosh.mpr (by positivity : 16*d/4 ≠ 0)
    apply lt_of_lt_of_le _ (le_mul_of_one_le_left
      (div_nonneg (by linarith : 0 ≤ 16*d-x) (sq_nonneg (16*d)))
      (show 1 ≤ Real.cosh (16*d/4)^2 by nlinarith))
    field_simp
    simp only [x, mul_comm d (4:ℝ)]
    linarith only [hu, hd]

theorem hit_two_sum {d : ℝ} (hd : 0 < d) {n p : ℕ} (hh : midpointHit d n p) :
    let t := cell (4*d) n (1/2)
    4*signedTerm (4*d) p t + 4*signedTerm (8*d) p t =
      primeWeight p*(7-4*Real.cosh (2*d)^2)/(16*d) := by
  dsimp only
  rw [(hit_track hd hh).2.1,(hit_track hd hh).2.2]
  ring

open Filter in
theorem gamma_no_hit {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) :
    ∀ᶠ n : ℕ in atTop, ∀ p, ¬midpointHit (gammaWidth (height a)) n p := by
  rw [gamma_width ha]
  have h := ha.1
  exact eventually_no_hit (by positivity)

/-- Coefficients in the three modes for the entering and retained primes. -/
def threePower (v : ℤ → ℂ) := ‖v 0‖^2 + ‖v 1‖^2 + ‖v (-1)‖^2

def threeCross (u v : ℤ → ℂ) :=
  2 * ((u 0 * star (v 0)).re + (u 1 * star (v 1)).re +
    (u (-1) * star (v (-1))).re)

theorem three_split (u v : ℤ → ℂ) :
    threePower (u+v) = threePower u + threePower v + threeCross u v := by
  simp [threePower,threeCross,← Complex.normSq_eq_norm_sq,Complex.normSq_apply,Complex.mul_re]
  ring

def childBudget (d : ℝ) (n : ℕ) :=
  (lowThree (residualProfile d (2*d) (2*n)) +
    lowThree (residualProfile d (2*d) (2*n+1)))/2

theorem entry_budget (d : ℝ) (n : ℕ) (u v : ℤ → ℂ)
    (hs : cycleCoeff (residualProfile (2*d) (4*d) n) = u+v) :
    lowThree (residualProfile (2*d) (4*d) n) ≤ childBudget d n ↔
    threeCross u v ≤ childBudget d n - threePower u - threePower v := by
  change threePower (cycleCoeff _) ≤ _ ↔ _
  rw [hs,three_split]
  constructor <;> intro h <;> linarith

#print axioms three_split
#print axioms entry_budget
#print axioms gamma_no_hit
#print axioms hit_two_sum
#print axioms outer_distance
#print axioms outer_ramp
#print axioms outer_nonneg
#print axioms outer_pair
#print axioms outer_reversal
/- Split the actual finite prime support before taking the Fourier integral. -/
open scoped Classical in
def primePart (d : ℝ) (n : ℕ) (P : ℕ → Prop) (r : ℝ) : ℂ :=
  4 * ((∑ p ∈ (Finset.range (cutoff (2*d) (4*d) n)).filter P,
    cellTerm (2*d) (4*d) n r p : ℝ) : ℂ)

def enteringCoeff (d : ℝ) (n : ℕ) :=
  cycleCoeff (primePart d n (outerPrime d n))
def retainedCoeff (d : ℝ) (n : ℕ) :=
  cycleCoeff (primePart d n (fun p => ¬outerPrime d n p))

lemma part_cont (d : ℝ) (n : ℕ) (P : ℕ → Prop) : Continuous (primePart d n P) := by
  unfold primePart
  exact continuous_const.mul (Complex.continuous_ofReal.comp
    (continuous_finset_sum _ fun p _ => term_cont (2*d) (4*d) n p))

theorem actual_parts {d : ℝ} (hd : 0 < d) (n : ℕ) :
    cycleCoeff (residualProfile (2*d) (4*d) n) = enteringCoeff d n + retainedCoeff d n := by
  classical
  funext k
  have hw : Continuous (fun r : ℝ => fourier (-k) (r : UnitAddCircle)) := by
    simp_rw [fourier_coe_apply]
    fun_prop
  simp only [enteringCoeff,retainedCoeff,Pi.add_apply,cycle_integral]
  rw [← intervalIntegral.integral_add
    ((hw.mul (part_cont d n (outerPrime d n))).intervalIntegrable _ _)
    ((hw.mul (part_cont d n (fun p => ¬outerPrime d n p))).intervalIntegrable _ _)]
  apply intervalIntegral.integral_congr
  intro r hr
  rw [Set.uIcc_of_le zero_le_one] at hr
  have ht : cell (4*d) n r ≤ cell (4*d) n 1 :=
    mul_le_mul_of_nonneg_left (add_le_add_left hr.2 _) (by positivity)
  have hn := (Real.exp_le_exp.mpr (add_le_add_right ht (2*(2*d)))).trans_lt
    (cutoff_gt (2*d) (4*d) n)
  dsimp only [residualProfile,primePart]
  rw [fine_identity (by positivity : 0 < 2*d), contrast_finite (by positivity) hn,
    ← mul_add, ← mul_add, ← Complex.ofReal_add, Finset.sum_filter_add_sum_filter_not]
  rfl

def radialError (x y : ℂ) := (‖x‖-‖y‖)^2
def phaseError (x y : ℂ) := 2*(‖x‖*‖y‖+(x * star y).re)

theorem polar_split (x y : ℂ) : ‖x+y‖^2 = radialError x y + phaseError x y := by
  unfold radialError phaseError
  rw [sub_sq, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
    ← Complex.normSq_eq_norm_sq]
  simp [Complex.normSq_apply,Complex.mul_re]
  ring

theorem phase_nonneg (x y : ℂ) : 0 ≤ phaseError x y := by
  have h : |‖x‖-‖y‖| ≤ ‖x+y‖ := by
    simpa [sub_eq_add_neg] using abs_norm_sub_norm_le x (-y)
  have he := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs, polar_split] at he
  unfold radialError at he
  linarith

def modeErrors (E : ℂ → ℂ → ℝ) (d : ℝ) (n : ℕ) :=
  let u := enteringCoeff d n
  let v := retainedCoeff d n
  E (u 0) (v 0) + E (u 1) (v 1) + E (u (-1)) (v (-1))

theorem actual_polar_budget {d : ℝ} (hd : 0 < d) (n : ℕ) :
    lowThree (residualProfile (2*d) (4*d) n) =
      modeErrors radialError d n + modeErrors phaseError d n := by
  unfold lowThree
  rw [actual_parts hd]
  simp only [Pi.add_apply,polar_split,modeErrors]
  ring

open Filter Topology in
theorem alignment_limit {d : ℝ} (hd : 0 < d) (k : ℤ) (s : ℕ → ℂ)
    (hs : ∀ n, s n ≠ 0) {A : ℂ} (ha : A ≠ 0)
    (hu : Tendsto (fun n => enteringCoeff d n k / s n) atTop (𝓝 A))
    (ht : Tendsto (fun n => cycleCoeff (residualProfile (2*d) (4*d) n) k / s n)
      atTop (𝓝 0)) :
    Tendsto (fun n => retainedCoeff d n k / enteringCoeff d n k) atTop (𝓝 (-1)) := by
  have hv := (ht.sub hu).div hu ha
  rw [zero_sub, neg_div, div_self ha] at hv
  refine hv.congr (fun n => ?_)
  simp only [Pi.div_apply]
  rw [actual_parts hd, Pi.add_apply, add_div, add_sub_cancel_left]
  exact div_div_div_cancel_right₀ (hs n) _ _

theorem relative_power {x : ℂ} (hx : x ≠ 0) (y : ℂ) :
    ‖x+y‖^2 = ‖x‖^2 * ‖1+y/x‖^2 := by
  rw [← mul_pow, ← norm_mul, mul_add, mul_one, mul_div_cancel₀ _ hx]

open Filter in
theorem rate_suffices {d : ℝ} (hd : 0 < d)
    (he : ∀ᶠ n : ℕ in atTop, ∀ k : ℤ, -1 ≤ k → k ≤ 1 →
      enteringCoeff d n k ≠ 0 ∧
      ‖enteringCoeff d n k‖^2 * ‖1+retainedCoeff d n k/enteringCoeff d n k‖^2 ≤
        childBudget d n / 3) :
    ∀ᶠ n : ℕ in atTop,
      lowThree (residualProfile (2*d) (4*d) n) ≤ childBudget d n := by
  filter_upwards [he] with n hn
  have hb (k : ℤ) (hl : -1 ≤ k) (hu : k ≤ 1) :
      ‖cycleCoeff (residualProfile (2*d) (4*d) n) k‖^2 ≤ childBudget d n / 3 := by
    obtain ⟨hx,hh⟩ := hn k hl hu
    rw [actual_parts hd, Pi.add_apply, relative_power hx]
    exact hh
  unfold lowThree
  linarith only [hb 0 (by decide) (by decide), hb 1 (by decide) (by decide),
    hb (-1) (by decide) (by decide)]

#print axioms relative_power
#print axioms rate_suffices
#print axioms part_cont
#print axioms actual_parts
#print axioms polar_split
#print axioms phase_nonneg
#print axioms actual_polar_budget
#print axioms alignment_limit
end Theorem11.Energy
