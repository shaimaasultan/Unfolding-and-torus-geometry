import PrimeCrossTerms

/-! Joint control of the three translates at the first refinement. -/
noncomputable section
open Filter MeasureTheory
namespace Theorem11.Energy

lemma continuous_prime_error (d : ℝ) : Continuous (primeOnly d) := by
  rw [continuous_iff_continuousAt]
  intro t
  obtain ⟨N,hN⟩ := exists_nat_gt (Real.exp (t+d))
  have hc : Continuous (fun u : ℝ => weight d (1/2) * (Real.exp (u/2) : ℂ) -
      ↑(∑ i ∈ Finset.range N, if Nat.Prime i then primeTerm d i u else (0:ℝ))) := by
    have hf : Continuous (fun u => ∑ i ∈ Finset.range N,
        if Nat.Prime i then primeTerm d i u else (0:ℝ)) := by
      apply continuous_finset_sum
      intro i _
      by_cases hp : Nat.Prime i <;> simp only [hp, if_true, if_false, primeTerm] <;> fun_prop
    fun_prop
  apply hc.continuousAt.congr_of_eventuallyEq
  have ho : IsOpen {u : ℝ | Real.exp (u+d) < N} := isOpen_lt (by fun_prop) continuous_const
  filter_upwards [ho.mem_nhds hN] with u hu
  exact primeOnly_finite hu

def middle (d : ℝ) := 4 * calibration d - 2
def factor3 (d : ℝ) := 2 + ‖middle d‖^2

theorem centered_three {d : ℝ} (hd : 0 < d) (t : ℝ) :
    fineResidual d t = middle d * primeOnly d t -
      (primeOnly d (t-d) + primeOnly d (t+d)) := by
  rw [fine_identity hd, contrast_cancel, prime_dyadic hd]
  unfold middle
  ring

lemma continuous_residual {d : ℝ} (hd : 0 < d) : Continuous (fineResidual d) := by
  rw [show fineResidual d = fun t => _ from funext (centered_three hd)]
  have hc := continuous_prime_error d
  fun_prop

theorem three_bound (b x y z : ℂ) :
    ‖b*y - (x+z)‖^2 ≤ (2+‖b‖^2)*(‖x‖^2+‖y‖^2+‖z‖^2) := by
  have hu := norm_sub_le (b*y) (x+z)
  rw [norm_mul] at hu
  refine (pow_le_pow_left₀ (norm_nonneg _) (hu.trans
    (add_le_add_left (norm_add_le x z) _)) 2).trans ?_
  nlinarith only [sq_nonneg (‖x‖-‖z‖), sq_nonneg (‖b‖*‖x‖-‖y‖),
    sq_nonneg (‖b‖*‖z‖-‖y‖)]

def fineE (d : ℝ) := energy d (primeOnly d)
def triple (d : ℝ) (k : ℕ) := fineE d k + fineE d (k+1) + fineE d (k+2)
def joint (d : ℝ) (k : ℕ) := (triple d k + triple d (k+1))/2

theorem fine_cell_bound {d : ℝ} (hd : 0 < d) (k : ℕ) :
    energy d (fineResidual d) (k+1) ≤ factor3 d * triple d k := by
  let f := fun (j : ℕ) (r : ℝ) => ‖primeOnly d (cell d j r)‖^2
  have hc := continuous_prime_error d
  have hr := continuous_residual hd
  have hi (j : ℕ) : Continuous (f j) := by unfold f cell; fun_prop
  have hi' : Continuous (fun r => ‖fineResidual d (cell d (k+1) r)‖^2) := by
    unfold cell; fun_prop
  have hs := ((hi k).add (hi (k+1))).add (hi (k+2))
  unfold energy
  refine (intervalIntegral.integral_mono_on zero_le_one (hi'.intervalIntegrable _ _)
    ((hs.intervalIntegrable _ _).const_mul (factor3 d)) (fun r _ => ?_)).trans_eq ?_
  · dsimp only
    rw [centered_three hd,
      show cell d (k+1) r - d = cell d k r by unfold cell; push_cast; ring,
      show cell d (k+1) r + d = cell d (k+2) r by unfold cell; push_cast; ring]
    exact three_bound _ _ _ _
  · rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_add (((hi k).add (hi (k+1))).intervalIntegrable _ _)
        ((hi (k+2)).intervalIntegrable _ _),
      intervalIntegral.integral_add ((hi k).intervalIntegrable _ _) ((hi (k+1)).intervalIntegrable _ _)]
    rfl

theorem split_energy {F : ℝ → ℂ} (hc : Continuous F) (d : ℝ) (n : ℕ) :
    energy (2*d) F n = (energy d F (2*n) + energy d F (2*n+1))/2 := by
  let f := fun r => ‖F (cell d (2*n) r)‖^2
  have hi : Continuous f := by unfold f cell; fun_prop
  have hl : energy (2*d) F n = ∫ r in (0:ℝ)..1, f (2*r) := by
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only [f,cell]
    push_cast
    ring_nf
  have hr : energy d F (2*n+1) = ∫ r in (0:ℝ)..1, f (r+1) := by
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only [f,cell]
    push_cast
    ring_nf
  rw [hl, hr, intervalIntegral.integral_comp_mul_left f (by norm_num : (2:ℝ) ≠ 0),
    intervalIntegral.integral_comp_add_right, mul_zero, mul_one, zero_add,
    show (1:ℝ)+1 = 2 by norm_num, smul_eq_mul,
    ← intervalIntegral.integral_add_adjacent_intervals (hi.intervalIntegrable 0 1)
      (hi.intervalIntegrable 1 2)]
  change (2:ℝ)⁻¹ * _ = ((∫ r in (0:ℝ)..1, f r) + _)/2
  ring

theorem joint_bound {d : ℝ} (hd : 0 < d) (n : ℕ) :
    energy (2*d) (fineResidual d) (n+1) ≤ factor3 d * joint d (2*n+1) := by
  rw [split_energy (continuous_residual hd), show 2*(n+1) = 2*n+1+1 by omega]
  unfold joint
  linarith [fine_cell_bound hd (2*n+1), fine_cell_bound hd (2*n+1+1)]

theorem dominance_of_joint {d : ℝ} (hd : 0 < d) (n : ℕ)
    (hb : factor3 d * joint d (2*n+1) ≤ 16 * sameMean d (2*d) (n+1)) :
    sectorMean 1 d (2*d) (n+1) ≤ sectorMean (-1) d (2*d) (n+1) :=
  (dominance_iff_fine hd (by positivity) _).mpr ((joint_bound hd n).trans hb)

#print axioms centered_three
#print axioms three_bound
#print axioms fine_cell_bound
#print axioms split_energy
#print axioms joint_bound
#print axioms dominance_of_joint
/-- Exactly the windows used by joint_bound, with no missing parity class. -/
theorem joint_subexp_iff {d : ℝ} (hd : 0 < d) :
    UpperSubexp (2*d) (fun n => joint d (2*n+1)) ↔ Subexp d (primeOnly d) := by
  have hn (k : ℕ) : 0 ≤ fineE d k := energy_nonneg _ _ _
  constructor
  · intro hu ε he
    obtain ⟨C,hC,hb⟩ := hu ε he
    obtain ⟨N,hN⟩ := eventually_atTop.1 hb
    refine ⟨2*C, by positivity, eventually_atTop.2 ⟨2*N+1, ?_⟩⟩
    intro k hk
    let n := (k-1)/2
    have hnk : 2*n ≤ k := by unfold n; omega
    have hv := hN n (by unfold n; omega)
    have hm : C * Real.exp (ε*(2*d)*n) ≤ C * Real.exp (ε*d*k) := by
      apply mul_le_mul_of_nonneg_left _ hC
      apply Real.exp_le_exp.mpr
      rw [show ε*(2*d)*n = ε*d*(↑(2*n : ℕ):ℝ) by push_cast; ring]
      exact mul_le_mul_of_nonneg_left (by exact_mod_cast hnk) (by positivity)
    have hl : fineE d k ≤ 2 * joint d (2*n+1) := by
      unfold joint triple
      rcases (show k = 2*n+1 ∨ k = 2*n+1+1 by unfold n; omega) with hx | hx <;>
        rw [hx] <;> linarith [hn (2*n+1), hn (2*n+1+1), hn (2*n+1+2), hn (2*n+1+1+2)]
    change fineE d k ≤ _
    exact hl.trans (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (hv.trans hm) (by norm_num))
  · intro hu ε he
    obtain ⟨C,hC,hb⟩ := hu ε he
    obtain ⟨N,hN⟩ := eventually_atTop.1 hb
    refine ⟨3*(C*Real.exp (ε*d*4)), by positivity, eventually_atTop.2 ⟨N, ?_⟩⟩
    intro n hn'
    have hv (k : ℕ) (hl : 2*n ≤ k) (hr : k ≤ 2*n+4) :
        fineE d k ≤ C*Real.exp (ε*d*4)*Real.exp (ε*(2*d)*n) := by
      refine (hN k (by omega)).trans ?_
      rw [mul_assoc C, ← Real.exp_add]
      apply mul_le_mul_of_nonneg_left _ hC
      apply Real.exp_le_exp.mpr
      rw [show ε*d*4 + ε*(2*d)*n = ε*d*(↑(2*n+4 : ℕ):ℝ) by push_cast; ring]
      exact mul_le_mul_of_nonneg_left (by exact_mod_cast hr) (by positivity)
    unfold joint triple
    linarith [hv (2*n+1) (by omega) (by omega), hv (2*n+1+1) (by omega) (by omega),
      hv (2*n+1+2) (by omega) (by omega), hv (2*n+1+1+2) (by omega) (by omega)]

theorem joint_iff_rh {d : ℝ} {m : ZeroPoint → ℕ} (D : ContourData d m)
    (hg : Controlled d (higherPowers d)) :
    UpperSubexp (2*d) (fun n => joint d (2*n+1)) ↔ RiemannHypothesis :=
  (joint_subexp_iff D.width).trans (primeOnly_subexp_iff_rh D hg)

#print axioms joint_subexp_iff
#print axioms joint_iff_rh
end Theorem11.Energy
