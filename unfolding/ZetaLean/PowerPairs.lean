import FullPowers

/-! Signed correlations for the complete von Mangoldt distribution. -/
noncomputable section
open Filter MeasureTheory AddCircle Finset
namespace Theorem11.Energy.FullPowers

def atom (d : ℝ) (i : ℕ) (t : ℝ) : ℂ :=
  4*((primeTerm (2*d) i t : ℂ) - calibration d * primeTerm d i t)

def component (d : ℝ) (n i : ℕ) :=
  cycleCoeff (fun r => atom d i (cell (2*d) n r))

lemma atom_cont (d : ℝ) (i : ℕ) : Continuous (atom d i) := by
  unfold atom primeTerm
  fun_prop

lemma finite_residual {d t : ℝ} (hd : 0 < d) {N : ℕ} (hu : Real.exp (t+2*d) < N) :
    residual d t = ∑ i ∈ range N, atom d i t := by
  have ht : Real.exp (t+d) < N :=
    (Real.exp_lt_exp.mpr (by linarith : t+d < t+2*d)).trans hu
  unfold residual massAt atom
  rw [primeSum_finite hu, primeSum_finite ht]
  push_cast
  rw [mul_sum, ← sum_sub_distrib, mul_sum]

theorem finite_modes {d : ℝ} (hd : 0 < d) (n : ℕ) {N : ℕ}
    (hu : Real.exp (cell (2*d) n 1 + 2*d) < N) (k : ℤ) :
    cycleCoeff (profile d (2*d) n) k = ∑ i ∈ range N, component d n i k := by
  simp only [component,cycle_integral]
  have hc (i : ℕ) : Continuous (fun r : ℝ =>
      fourier (-k) (r : UnitAddCircle) * atom d i (cell (2*d) n r)) := by
    have hai := atom_cont d i
    simp_rw [fourier_coe_apply]
    unfold cell
    fun_prop
  rw [← intervalIntegral.integral_finset_sum (fun i _ => (hc i).intervalIntegrable _ _)]
  apply intervalIntegral.integral_congr
  intro r hr
  rw [Set.uIcc_of_le zero_le_one] at hr
  have ht : cell (2*d) n r ≤ cell (2*d) n 1 :=
    mul_le_mul_of_nonneg_left (add_le_add_left hr.2 _) (by positivity)
  dsimp only [profile]
  rw [finite_residual hd ((Real.exp_le_exp.mpr (add_le_add_right ht (2*d))).trans_lt hu),
    mul_sum]

def dotThree (u v : ℤ → ℂ) :=
  (u 0 * star (v 0)).re + (u 1 * star (v 1)).re + (u (-1) * star (v (-1))).re

lemma complex_pairs (s : Finset ℕ) (z : ℕ → ℂ) :
    ‖∑ i ∈ s, z i‖^2 = ∑ i ∈ s, ∑ j ∈ s, (z i * star (z j)).re := by
  simp only [← Complex.normSq_eq_norm_sq,Complex.normSq_apply,Complex.re_sum,Complex.im_sum,
    Complex.star_def,Complex.mul_re,Complex.conj_re,Complex.conj_im,mul_neg,sub_neg_eq_add,
    sum_mul,mul_sum,sum_add_distrib]
  exact congrArg₂ (· + ·) (sum_comm) (sum_comm)

theorem power_pairs {d : ℝ} (hd : 0 < d) (n : ℕ) {N : ℕ}
    (hu : Real.exp (cell (2*d) n 1 + 2*d) < N) :
    lowThree (profile d (2*d) n) =
      ∑ i ∈ range N, ∑ j ∈ range N, dotThree (component d n i) (component d n j) := by
  simp only [lowThree,finite_modes hd n hu, complex_pairs,dotThree,sum_add_distrib]

def supportEnd (d : ℝ) (n : ℕ) := cutoff (4*d) (8*d) n

def pairMargin (d : ℝ) (n i j : ℕ) :=
  (∑ r ∈ range 4, dotThree (component d (4*n+r) i) (component d (4*n+r) j))/4 -
    dotThree (component (4*d) n i) (component (4*d) n j)

lemma common_cutoff {d : ℝ} (hd : 0 < d) (n r : ℕ) (hr : r ∈ range 4) :
    Real.exp (cell (2*d) (4*n+r) 1 + 2*d) < supportEnd d n := by
  apply lt_of_le_of_lt _ (cutoff_gt (4*d) (8*d) n)
  apply Real.exp_le_exp.mpr
  have h : (r:ℝ) < 4 := by exact_mod_cast mem_range.mp hr
  unfold cell
  push_cast
  nlinarith

theorem signed_margin {d : ℝ} (hd : 0 < d) (n : ℕ) :
    budget d n - lowThree (profile (4*d) (8*d) n) =
    ∑ i ∈ range (supportEnd d n), ∑ j ∈ range (supportEnd d n), pairMargin d n i j := by
  have hc := power_pairs (N := supportEnd d n) (by positivity : 0 < 4*d) n
  rw [show 2*(4*d)=8*d by ring] at hc
  have ht := cutoff_gt (4*d) (8*d) n
  rw [show 2*(4*d)=8*d by ring] at ht
  rw [hc ht,budget]
  have hf := sum_congr (show range 4 = range 4 from rfl)
    (fun r hr => power_pairs hd (4*n+r) (common_cutoff hd n r hr))
  rw [hf]
  simp only [pairMargin,sum_sub_distrib, ← sum_div]
  congr 2
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]

def diagMargin (d : ℝ) (n : ℕ) :=
  ∑ i ∈ range (supportEnd d n), pairMargin d n i i

def offMargin (d : ℝ) (n : ℕ) :=
  ∑ i ∈ range (supportEnd d n),
    ∑ j ∈ (range (supportEnd d n)).erase i, pairMargin d n i j

theorem split_margin {d : ℝ} (hd : 0 < d) (n : ℕ) :
    budget d n - lowThree (profile (4*d) (8*d) n) = diagMargin d n + offMargin d n := by
  rw [signed_margin hd,diagMargin,offMargin,← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  exact (add_sum_erase _ (pairMargin d n i) hi).symm

theorem pair_test {d : ℝ} (hd : 0 < d) (n : ℕ) :
    lowThree (profile (4*d) (8*d) n) ≤ budget d n ↔
      -diagMargin d n ≤ offMargin d n := by
  constructor <;> intro h <;> linarith only [split_margin hd n,h]

theorem eventual_pair_test {d : ℝ} (hd : 0 < d) :
    (∀ᶠ n : ℕ in atTop, lowThree (profile (4*d) (8*d) n) ≤ budget d n) ↔
      ∀ᶠ n : ℕ in atTop, -diagMargin d n ≤ offMargin d n := by
  simp_rw [pair_test hd]

def sharedBase (d : ℝ) (n : ℕ) :=
  ∑ i ∈ range (supportEnd d n), ∑ j ∈ (range (supportEnd d n)).erase i,
    if i.minFac = j.minFac then pairMargin d n i j else 0

def distinctBase (d : ℝ) (n : ℕ) :=
  ∑ i ∈ range (supportEnd d n), ∑ j ∈ (range (supportEnd d n)).erase i,
    if i.minFac = j.minFac then 0 else pairMargin d n i j

theorem base_split (d : ℝ) (n : ℕ) :
    offMargin d n = sharedBase d n + distinctBase d n := by
  unfold offMargin sharedBase distinctBase
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  split <;> simp

theorem base_test {d : ℝ} (hd : 0 < d) (n : ℕ) :
    lowThree (profile (4*d) (8*d) n) ≤ budget d n ↔
      -(diagMargin d n + sharedBase d n) ≤ distinctBase d n := by
  rw [pair_test hd,base_split]
  constructor <;> intro h <;> linarith

theorem correlation_suffices {d : ℝ} (hd : 0 < d) (C : ℝ)
    (h1 : ∀ᶠ n : ℕ in atTop, C*n ≤ diagMargin d n + sharedBase d n)
    (h2 : ∀ᶠ n : ℕ in atTop, -(C*n) ≤ distinctBase d n) :
    ∀ᶠ n : ℕ in atTop, lowThree (profile (4*d) (8*d) n) ≤ budget d n := by
  filter_upwards [h1,h2] with n h₁ h₂
  exact (base_test hd n).mpr ((neg_le_neg h₁).trans h₂)

def linearMain (d J : ℝ) (n : ℕ) := J*((8*(n:ℝ)+4)*d)

theorem centered_suffices {d : ℝ} (hd : 0 < d) (J : ℝ)
    (hdiag : Tendsto (fun n : ℕ => diagMargin d n - linearMain d J n) atTop (nhds 0))
    (hshare : Tendsto (sharedBase d) atTop (nhds 0))
    {δ : ℝ} (hδ : 0 < δ)
    (hpair : ∀ᶠ n : ℕ in atTop, δ ≤ distinctBase d n + linearMain d J n) :
    ∀ᶠ n : ℕ in atTop, lowThree (profile (4*d) (8*d) n) ≤ budget d n := by
  have h := hdiag.add hshare
  rw [add_zero] at h
  have he := h.eventually (eventually_gt_nhds (neg_neg_of_pos hδ))
  filter_upwards [he,hpair] with n h₁ h₂
  change -δ < diagMargin d n - linearMain d J n + sharedBase d n at h₁
  exact (base_test hd n).mpr (by linarith)

#print axioms atom_cont
#print axioms finite_residual
#print axioms finite_modes
#print axioms complex_pairs
#print axioms power_pairs
#print axioms common_cutoff
#print axioms signed_margin
#print axioms split_margin
#print axioms pair_test
#print axioms eventual_pair_test
#print axioms base_split
#print axioms base_test
#print axioms correlation_suffices
#print axioms centered_suffices
end Theorem11.Energy.FullPowers
