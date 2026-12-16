import PowerPairs
import GammaCells
import Mathlib.Analysis.InnerProductSpace.PiL2

/-! Joint mismatch on the actual prime-power support. -/
noncomputable section
open Filter Finset
namespace Theorem11.Energy.FullPowers

abbrev Modes := EuclideanSpace ℂ (Fin 3)

def pack (f : ℤ → ℂ) : Modes := !₂[f 0, f 1, f (-1)]

lemma pack_power (f : ℝ → ℂ) : ‖pack (cycleCoeff f)‖^2 = lowThree f := by
  rw [EuclideanSpace.norm_sq_eq]
  simp [pack, Fin.sum_univ_succ, lowThree, add_assoc]

def inFineSupport (d : ℝ) (n i : ℕ) : Prop :=
  8*d*n-2*d ≤ Real.log i ∧ Real.log i ≤ 8*d*n+10*d

def part (d : ℝ) (n : ℕ) (p : ℕ → Prop) : Modes := by
  classical
  exact pack (fun k => ∑ i ∈ range (supportEnd d n),
    if p i then component (4*d) n i k else 0)

def central (d : ℝ) (n : ℕ) := part d n (inFineSupport d n)
def outer (d : ℝ) (n : ℕ) := part d n (fun i => ¬ inFineSupport d n i)

theorem parent_parts {d : ℝ} (hd : 0 < d) (n : ℕ) :
    central d n + outer d n = pack (cycleCoeff (profile (4*d) (8*d) n)) := by
  classical
  have ht := cutoff_gt (4*d) (8*d) n
  rw [show 2*(4*d)=8*d by ring] at ht
  have hc := finite_modes (N := supportEnd d n) (by positivity : 0 < 4*d) n
  rw [show 2*(4*d)=8*d by ring] at hc
  ext i
  fin_cases i <;> simp [central, outer, part, pack, hc ht] <;>
    rw [← sum_add_distrib] <;> apply sum_congr rfl <;> intro j _ <;>
    by_cases h : inFineSupport d n j <;> simp [h]

def radial (u v : Modes) := (‖u‖ - ‖v‖)^2
def angular (u v : Modes) := 2 * (‖u‖ * ‖v‖ + inner ℝ u v)

theorem joint (u v : Modes) : radial u v + angular u v = ‖u+v‖^2 := by
  rw [radial, angular, norm_add_sq_real]
  ring

theorem angular_nonneg (u v : Modes) : 0 ≤ angular u v := by
  have h := abs_norm_sub_norm_le u (-v)
  rw [norm_neg, sub_neg_eq_add] at h
  have h' := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs, ← joint] at h'
  unfold radial at h'
  linarith

theorem gamma_rotation (a : ℝ) (u v : Modes) :
    radial (cyclePhase a • u) (cyclePhase a • v) = radial u v ∧
    angular (cyclePhase a • u) (cyclePhase a • v) = angular u v := by
  have hr : radial (cyclePhase a • u) (cyclePhase a • v) = radial u v := by
    simp only [radial, norm_smul, gamma_unit, one_mul]
  have h := joint (cyclePhase a • u) (cyclePhase a • v)
  rw [hr, ← smul_add, norm_smul, gamma_unit, one_mul, ← joint] at h
  exact ⟨hr, add_left_cancel h⟩

def mismatch (d : ℝ) (n : ℕ) :=
  radial (central d n) (outer d n) + angular (central d n) (outer d n)

theorem mismatch_energy {d : ℝ} (hd : 0 < d) (n : ℕ) :
    mismatch d n = lowThree (profile (4*d) (8*d) n) := by
  rw [mismatch, joint, parent_parts hd, pack_power]

theorem gamma_test {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) :
    (∀ᶠ n : ℕ in atTop, mismatch (gammaWidth (height a)) n ≤ budget (gammaWidth (height a)) n) ↔
      ∀ᶠ n : ℕ in atTop, lowThree (profile (4*(1/(4*a))) (8*(1/(4*a))) n) ≤
        budget (1/(4*a)) n := by
  have ha' := ha.1
  simp only [gamma_width ha, mismatch_energy (by positivity : 0 < 1/(4*a))]

theorem signed_test {d : ℝ} (hd : 0 < d) (n : ℕ) :
    mismatch d n ≤ budget d n ↔ -(diagMargin d n + sharedBase d n) ≤ distinctBase d n := by
  rw [mismatch_energy hd, base_test hd]

def gramLoss (u v : Modes) := (‖u‖ * ‖v‖)^2 - (inner ℝ u v)^2

theorem angular_gram (u v : Modes) :
    angular u v * (‖u‖ * ‖v‖ - inner ℝ u v) = 2 * gramLoss u v := by
  unfold angular gramLoss
  ring

theorem gram_bounds (u v : Modes) (h : inner ℝ u v ≤ 0) :
    gramLoss u v ≤ angular u v * (‖u‖ * ‖v‖) ∧
    angular u v * (‖u‖ * ‖v‖) ≤ 2 * gramLoss u v := by
  constructor
  · unfold angular gramLoss
    nlinarith [sq_nonneg (‖u‖ * ‖v‖ + inner ℝ u v)]
  · rw [← angular_gram]
    exact mul_le_mul_of_nonneg_left (by linarith) (angular_nonneg u v)

theorem gram_suffices {u v : Modes} {B : ℝ}
    (hp : 0 < ‖u‖ * ‖v‖) (hs : inner ℝ u v ≤ 0)
    (hg : 2 * gramLoss u v ≤ (B - radial u v) * (‖u‖ * ‖v‖)) :
    radial u v + angular u v ≤ B := by
  have h := le_of_mul_le_mul_right ((gram_bounds u v hs).2.trans hg) hp
  linarith

theorem eventual_gram {d : ℝ} (hd : 0 < d)
    (hp : ∀ᶠ n : ℕ in atTop, 0 < ‖central d n‖ * ‖outer d n‖)
    (hs : ∀ᶠ n : ℕ in atTop, inner ℝ (central d n) (outer d n) ≤ 0)
    (hg : ∀ᶠ n : ℕ in atTop, 2 * gramLoss (central d n) (outer d n) ≤
      (budget d n - radial (central d n) (outer d n)) * (‖central d n‖ * ‖outer d n‖)) :
    ∀ᶠ n : ℕ in atTop, lowThree (profile (4*d) (8*d) n) ≤ budget d n := by
  filter_upwards [hp, hs, hg] with n p s g
  rw [← mismatch_energy hd]
  exact gram_suffices p s g

#print axioms pack_power
#print axioms parent_parts
#print axioms joint
#print axioms angular_nonneg
#print axioms gamma_rotation
#print axioms mismatch_energy
#print axioms gamma_test
#print axioms signed_test
#print axioms angular_gram
#print axioms gram_bounds
#print axioms gram_suffices
#print axioms eventual_gram
end Theorem11.Energy.FullPowers
