import PrimeSingle

/-! Exact overlap and the two incoming fine-cell energies at each coarse shift. -/
noncomputable section
open Filter
namespace Theorem11.Energy

def cellB (d : ℝ) (n : ℕ) :=
  energy (2*d) (incoming d) n + energy (2*d) (outgoing d) n
def cellA (d : ℝ) (n : ℕ) := sameMean d (2*d) n
def overlap (d : ℝ) := Real.exp (-d)
def vFine (d : ℝ) := energy d (outgoing d)
def fresh (d : ℝ) (n : ℕ) :=
  ((1+overlap d)*vFine d (2*n) + vFine d (2*n+1))/2
def carried (d : ℝ) (n : ℕ) := vFine d (2*n+1)/2

theorem overlap_range {d : ℝ} (hd : 0 < d) : 0 < overlap d ∧ overlap d < 1 :=
  ⟨Real.exp_pos _,Real.exp_lt_one_iff.mpr (neg_neg_of_pos hd)⟩

lemma incoming_fine (d : ℝ) (k : ℕ) :
    energy d (incoming d) (k+1) = overlap d * vFine d k := by
  rw [single_window]
  unfold overlap vFine energy
  congr 1
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [show cell d (k+1) r - d = cell d k r by unfold cell; push_cast; ring]

theorem next_cell (d : ℝ) (n : ℕ) :
    cellB d (n+1) = overlap d * carried d n + fresh d (n+1) := by
  have hi : Continuous (incoming d) := by
    have hc := continuous_prime_error d
    unfold incoming
    fun_prop
  rw [cellB,split_energy hi,split_energy (v_cont d),fresh,carried,
    show 2*(n+1) = 2*n+1+1 by omega, incoming_fine,incoming_fine]
  unfold vFine
  ring

theorem carried_le (d : ℝ) (n : ℕ) : carried d n ≤ cellB d n := by
  rw [cellB, split_energy (v_cont d),carried,vFine]
  linarith [energy_nonneg (2*d) (incoming d) n,energy_nonneg d (outgoing d) (2*n)]

theorem next_upper (d : ℝ) (n : ℕ) :
    cellB d (n+1) ≤ overlap d * cellB d n + fresh d (n+1) := by
  rw [next_cell]
  exact add_le_add (mul_le_mul_of_nonneg_left (carried_le d n) (Real.exp_pos _).le) le_rfl

theorem next_criterion (d : ℝ) (n : ℕ) :
    cellB d (n+1) ≤ 8*cellA d (n+1) ↔
      fresh d (n+1) ≤ 8*cellA d (n+1) - overlap d * carried d n := by
  rw [next_cell]
  constructor <;> intro h <;> linarith

/-- A fixed positive margin eventually absorbs any initial excess. -/
theorem drift_suffices {d δ : ℝ} (hd : 0 < d) (hδ : 0 < δ)
    (hf : ∀ᶠ n : ℕ in atTop, fresh d (n+1) + δ ≤
      8*(cellA d (n+1) - overlap d * cellA d n)) : vTest d := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 hf
  let X := fun n => cellB d n - 8*cellA d n
  have hs (n : ℕ) (hn : N ≤ n) : X (n+1) ≤ overlap d * X n - δ := by
    unfold X
    linarith [next_upper d n,hN n hn]
  obtain ⟨hp,hq⟩ := overlap_range hd
  have persist (n : ℕ) (hn : N ≤ n) (hx : X n ≤ 0) : X (n+1) ≤ 0 :=
    (hs n hn).trans (by linarith [mul_nonpos_of_nonneg_of_nonpos hp.le hx])
  have hit : ∃ m : ℕ, N ≤ m ∧ X m ≤ 0 := by
    by_contra! h
    have hh (k : ℕ) : X (N+k) ≤ X N - k*δ := by
      induction k with
      | zero => simp
      | succ k ih =>
        rw [← Nat.add_assoc]
        push_cast
        linarith [hs (N+k) (by omega),mul_lt_of_lt_one_left (h (N+k) (by omega)) hq]
    obtain ⟨k,hk⟩ := exists_nat_gt (X N / δ)
    linarith [hh k,h (N+k) (by omega),(div_lt_iff₀ hδ).mp hk]
  obtain ⟨m,hm,hx⟩ := hit
  apply eventually_atTop.2
  refine ⟨m,fun n hn => ?_⟩
  change cellB d n ≤ 8*cellA d n
  apply sub_nonpos.mp
  change X n ≤ 0
  induction n, hn using Nat.le_induction with
  | base => exact hx
  | succ n hn ih => exact persist n (hm.trans hn) ih

def FreshBound (d : ℝ) : Prop := ∃ C : ℝ, ∀ n : ℕ, fresh d n ≤ C

theorem fresh_iff_control {d : ℝ} : FreshBound d ↔ Controlled d (outgoing d) := by
  have hp : 0 < overlap d := Real.exp_pos _
  constructor
  · rintro ⟨C,hC⟩
    refine ⟨v_cont d, max 0 (2*C), le_max_left _ _, fun k => ?_⟩
    refine le_trans ?_ (le_max_right 0 (2*C))
    let n := k/2
    have he := hC n
    unfold fresh vFine at he
    have h0 := energy_nonneg d (outgoing d) (2*n)
    have h1 := energy_nonneg d (outgoing d) (2*n+1)
    rcases (show k = 2*n ∨ k = 2*n+1 by unfold n; omega) with h | h <;>
      rw [h] <;> linarith [mul_nonneg hp.le h0]
  · rintro ⟨_,B,_,hb⟩
    refine ⟨((1+overlap d)*B+B)/2,fun n => ?_⟩
    exact div_le_div_of_nonneg_right (add_le_add
      (mul_le_mul_of_nonneg_left (hb (2*n)) (by positivity)) (hb (2*n+1))) (by norm_num)

theorem fresh_iff_rh {d : ℝ} {m : ZeroPoint → ℕ} (D : ContourData d m)
    (hg : Controlled d (higherPowers d)) : FreshBound d ↔ RiemannHypothesis :=
  fresh_iff_control.trans (v_control_iff_rh D hg)

#print axioms overlap_range
#print axioms incoming_fine
#print axioms next_cell
#print axioms carried_le
#print axioms next_upper
#print axioms next_criterion
#print axioms drift_suffices
#print axioms fresh_iff_control
#print axioms fresh_iff_rh

/-- Margin on the transition from n to n+1. Its sign may vary. -/
def shiftMargin (d : ℝ) (n : ℕ) :=
  8*(cellA d (n+1) - overlap d * cellA d n) - fresh d (n+1)

def weightedMargin (d : ℝ) (n : ℕ) :=
  ∑ j ∈ Finset.range n, (overlap d)^(n-1-j) * shiftMargin d j

theorem weighted_update (d : ℝ) (n : ℕ) :
    weightedMargin d (n+1) = overlap d * weightedMargin d n + shiftMargin d n := by
  unfold weightedMargin
  rw [Finset.sum_range_succ,Finset.mul_sum,show n+1-1-n = 0 by omega,pow_zero,one_mul]
  congr 1
  apply Finset.sum_congr rfl
  intro j hj
  have hj' := Finset.mem_range.mp hj
  rw [show n+1-1-j = n-1-j+1 by omega, pow_succ]
  ring

theorem weighted_excess (d : ℝ) (n : ℕ) :
    cellB d n - 8*cellA d n ≤
      overlap d ^ n * (cellB d 0 - 8*cellA d 0) - weightedMargin d n := by
  induction n with
  | zero => simp [weightedMargin]
  | succ n ih =>
    have hp : 0 ≤ overlap d := (Real.exp_pos _).le
    rw [weighted_update,pow_succ,shiftMargin]
    linarith [next_upper d n,mul_le_mul_of_nonneg_left ih hp]

theorem weighted_suffices (d : ℝ) (hw : ∀ᶠ n : ℕ in atTop,
    overlap d ^ n * (cellB d 0 - 8*cellA d 0) ≤ weightedMargin d n) :
    vTest d := by
  unfold vTest
  filter_upwards [hw] with n hn
  change cellB d n ≤ 8*cellA d n
  linarith [weighted_excess d n]

#print axioms weighted_update
#print axioms weighted_excess
#print axioms weighted_suffices
end Theorem11.Energy
