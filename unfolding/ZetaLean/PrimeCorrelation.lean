import PrimeJoint

/-! Exact oriented correlations before the three-term norm estimate. -/
noncomputable section
open MeasureTheory Finset
namespace Theorem11.Energy

def forward (d : ℝ) := Real.exp (d/2)
def backward (d : ℝ) := Real.exp (-(d/2))

theorem reciprocal_weights (d : ℝ) :
    forward d * backward d = 1 ∧ middle d = (forward d : ℂ) + backward d := by
  constructor
  · rw [forward, backward, ← Real.exp_add, add_neg_cancel, Real.exp_zero]
  · unfold middle calibration forward backward
    rw [Complex.cosh, Complex.ofReal_exp, Complex.ofReal_exp]
    push_cast
    have he : Complex.exp ((d:ℂ)/4) * Complex.exp (-((d:ℂ)/4)) = 1 := by
      rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
    rw [show (d:ℂ)/2 = d/4 + d/4 by ring, neg_add, Complex.exp_add, Complex.exp_add]
    linear_combination 2 * he

def pairing (x y : ℂ) : ℝ := x.re * y.re + x.im * y.im
def oriented (p q : ℝ) (x y z : ℂ) :=
  pairing (p*y - x) (z - q*y)

theorem oriented_expand (p q : ℝ) (hp : p*q = 1) (x y z : ℂ) :
    oriented p q x y z =
      p * pairing y z + q * pairing x y - pairing x z - ‖y‖^2 := by
  simp [oriented, pairing, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  linear_combination -(y.re^2+y.im^2) * hp

theorem reversed_difference (p q : ℝ) (x y z : ℂ) :
    oriented p q x y z - oriented p q z y x =
      (p-q) * (pairing y z - pairing x y) := by
  simp [oriented, pairing]
  ring

/-- The antisymmetric part sums to the two boundary products. -/
theorem reversal_boundary (p q : ℝ) (u : ℕ → ℂ) (N : ℕ) :
    (∑ k ∈ range N, (oriented p q (u k) (u (k+1)) (u (k+2)) -
      oriented p q (u (k+2)) (u (k+1)) (u k))) =
      (p-q) * (pairing (u N) (u (N+1)) - pairing (u 0) (u 1)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, ih, reversed_difference]
    ring

def incoming (d t : ℝ) : ℂ := backward d * primeOnly d t - primeOnly d (t-d)
def outgoing (d t : ℝ) : ℂ := primeOnly d (t+d) - forward d * primeOnly d t

theorem reciprocal_residual {d : ℝ} (hd : 0 < d) (t : ℝ) :
    fineResidual d t = incoming d t - outgoing d t := by
  rw [centered_three hd, (reciprocal_weights d).2, incoming, outgoing]
  ring

theorem edge_lag (d t : ℝ) :
    incoming d t = backward d * outgoing d (t-d) := by
  have hp : (backward d : ℂ) * forward d = 1 := by
    rw [mul_comm]
    exact_mod_cast (reciprocal_weights d).1
  rw [incoming, outgoing, sub_add_cancel, mul_sub, ← mul_assoc, hp, one_mul]

def edgeCorr (d h : ℝ) (n : ℕ) :=
  ∫ r in (0:ℝ)..1, pairing (incoming d (cell h n r)) (outgoing d (cell h n r))

lemma polarization (x y : ℂ) :
    ‖x-y‖^2 = ‖x‖^2 + ‖y‖^2 - 2 * pairing x y := by
  simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, pairing,
    Complex.sub_re, Complex.sub_im]
  ring

theorem exact_edge_energy {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    energy h (fineResidual d) n =
      energy h (incoming d) n + energy h (outgoing d) n - 2 * edgeCorr d h n := by
  have hc := continuous_prime_error d
  have hx : Continuous (fun r => incoming d (cell h n r)) := by unfold incoming cell; fun_prop
  have hy : Continuous (fun r => outgoing d (cell h n r)) := by unfold outgoing cell; fun_prop
  have hi := (hx.norm.pow 2).intervalIntegrable (0:ℝ) 1 (μ := volume)
  have hj := (hy.norm.pow 2).intervalIntegrable (0:ℝ) 1 (μ := volume)
  have hk : Continuous (fun r => pairing (incoming d (cell h n r)) (outgoing d (cell h n r))) :=
    ((Complex.continuous_re.comp hx).mul (Complex.continuous_re.comp hy)).add
      ((Complex.continuous_im.comp hx).mul (Complex.continuous_im.comp hy))
  unfold energy edgeCorr
  rw [← intervalIntegral.integral_add hi hj, ← intervalIntegral.integral_const_mul,
      ← intervalIntegral.integral_sub (hi.add hj) ((hk.intervalIntegrable _ _).const_mul _)]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [reciprocal_residual hd, polarization]

theorem dominance_iff_corr {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) :
    sectorMean 1 d h n ≤ sectorMean (-1) d h n ↔
      energy h (incoming d) n + energy h (outgoing d) n - 16 * sameMean d h n ≤
        2 * edgeCorr d h n := by
  rw [dominance_iff_fine hd hh, exact_edge_energy hd]
  constructor <;> intro he <;> linarith

/-- Both directed errors lose the growing pole individually. -/
theorem edges_prime_only (d t : ℝ) :
    incoming d t = primes d (t-d) - backward d * primes d t ∧
    outgoing d t = forward d * primes d t - primes d (t+d) := by
  have hl : pole d (t-d) = backward d * pole d t := by
    unfold pole backward
    rw [show (t-d)/2 = -(d/2)+t/2 by ring, Real.exp_add, Complex.ofReal_mul]
    ring
  have hr : pole d (t+d) = forward d * pole d t := by
    unfold pole forward
    rw [show (t+d)/2 = d/2+t/2 by ring, Real.exp_add, Complex.ofReal_mul]
    ring
  unfold incoming outgoing primes
  rw [hl,hr]
  constructor <;> ring

theorem symmetric_correlation (p q : ℝ) (hp : p*q = 1) (x y z : ℂ) :
    oriented p q x y z + oriented p q z y x =
      (p+q) * (pairing x y + pairing y z) - 2 * (pairing x z + ‖y‖^2) := by
  rw [oriented_expand p q hp, oriented_expand p q hp]
  unfold pairing
  ring

/-- Reversal-invariant unit samples can have either sign at the same weights. -/
theorem symmetric_signs {d : ℝ} (hd : 0 < d) :
    0 < oriented (backward d) (forward d) 1 1 1 ∧
    oriented (backward d) (forward d) (-1) 1 (-1) < 0 := by
  have hp : 1 < forward d := Real.one_lt_exp_iff.mpr (by positivity)
  have hq : backward d < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have hq' : 0 < backward d := Real.exp_pos _
  simp [oriented, pairing]
  constructor <;> nlinarith [mul_pos (sub_pos.mpr hq) (sub_pos.mpr hp)]

theorem correlation_margin {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) :
    edgeCorr d h n - (energy h (incoming d) n + energy h (outgoing d) n -
      16 * sameMean d h n)/2 = -8 * orderedMean d h n := by
  have he : energy h (fineResidual d) n = 16 * energy h (contrast d) n := by
    unfold energy
    rw [← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_congr
    intro r _
    simp only [fine_identity hd, norm_mul, mul_pow]
    norm_num
  have ha : energy h (contrast d) n = sameMean d h n + orderedMean d h n :=
    contrast_energy hd hh n (cutoff_gt d h n)
  linarith [exact_edge_energy hd h n]

/-- A sufficient estimate using only the two individually pole-free differences. -/
theorem dominance_of_edges {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ)
    (hb : energy h (incoming d) n + energy h (outgoing d) n ≤ 8 * sameMean d h n) :
    sectorMean 1 d h n ≤ sectorMean (-1) d h n := by
  apply (dominance_iff_fine hd hh n).mpr
  have hc := continuous_prime_error d
  have hr := continuous_residual hd
  have hx : Continuous (fun r => incoming d (cell h n r)) := by unfold incoming cell; fun_prop
  have hy : Continuous (fun r => outgoing d (cell h n r)) := by unfold outgoing cell; fun_prop
  have hz : Continuous (fun r => ‖fineResidual d (cell h n r)‖^2) := by unfold cell; fun_prop
  have hi := (hx.norm.pow 2).intervalIntegrable (0:ℝ) 1 (μ := volume)
  have hj := (hy.norm.pow 2).intervalIntegrable (0:ℝ) 1 (μ := volume)
  refine le_trans ?_ (show 2*(energy h (incoming d) n + energy h (outgoing d) n) ≤
    16 * sameMean d h n by linarith)
  unfold energy
  rw [← intervalIntegral.integral_add hi hj, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on zero_le_one (hz.intervalIntegrable _ _)
    ((hi.add hj).const_mul _)
  intro r _
  dsimp only
  rw [reciprocal_residual hd]
  generalize incoming d (cell h n r) = x
  generalize outgoing d (cell h n r) = y
  nlinarith [pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le x y) 2, sq_nonneg (‖x‖-‖y‖)]

#print axioms correlation_margin
#print axioms dominance_of_edges
#print axioms edges_prime_only
#print axioms symmetric_correlation
#print axioms symmetric_signs

#print axioms reciprocal_weights
#print axioms oriented_expand
#print axioms reversed_difference
#print axioms reversal_boundary
#print axioms reciprocal_residual
#print axioms edge_lag
#print axioms exact_edge_energy
#print axioms dominance_iff_corr
end Theorem11.Energy
