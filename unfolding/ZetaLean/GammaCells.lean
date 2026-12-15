import ZetaLean
import PrimeShift

/-! Connect the principal half-angle calibration to successive translated cells. -/
noncomputable section
open Filter
namespace Theorem11.Energy

def gammaWidth (t : ℝ) := 1/(4*principal t)
def retention (t : ℝ) := overlap (gammaWidth t)

theorem gamma_width {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) :
    gammaWidth (height a) = 1/(4*a) := by
  rw [gammaWidth, Theorem11.inverse ha]

theorem gamma_width_pos {t : ℝ} (ht : 0 < t) : 0 < gammaWidth t := by
  have hp := (principal_mem ht).1
  unfold gammaWidth
  positivity

theorem retention_decreases : StrictAntiOn retention (Set.Ioi 0) := by
  intro t ht u hu htu
  have hlt : principal u < principal t := by
    by_contra! h
    have he := decreasing.antitoneOn (principal_mem ht) (principal_mem hu) h
    rw [roundtrip ht,roundtrip hu] at he
    exact htu.not_ge he
  have hp := (principal_mem hu).1
  unfold retention overlap gammaWidth
  apply Real.exp_lt_exp.mpr
  exact neg_lt_neg (one_div_lt_one_div_of_lt (by positivity) (by linarith))

theorem gamma_lattice {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) (n : ℕ) (r : ℝ) :
    cell (2*gammaWidth (height a)) n r = latticeBase a (n : ℤ) r := by
  rw [gamma_width ha,cell,latticeBase]
  push_cast
  ring

theorem gamma_next {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi) (n : ℕ) :
    cellB (1/(4*a)) (n+1) =
      retention (height a) * carried (1/(4*a)) n + fresh (1/(4*a)) (n+1) := by
  rw [retention,gamma_width ha,next_cell]

/-- The optional oscillatory modulation at the calibrated height has unit modulus. -/
def cyclePhase (a : ℝ) := Complex.exp (Complex.I * ((height a / (2*a) : ℝ) : ℂ))

theorem gamma_unit (a : ℝ) : ‖cyclePhase a‖ = 1 := by
  rw [cyclePhase,Complex.norm_exp,Complex.mul_re,Complex.ofReal_im,Complex.I_re]
  simp

theorem gamma_shift_energy {a : ℝ} (ha : a ∈ Set.Ioo 0 Real.pi)
    (F : ℝ → ℂ) (n : ℕ) :
    energy (2*gammaWidth (height a))
      (fun x => cyclePhase a * F (x + 1/(2*a))) n =
    energy (2*gammaWidth (height a)) F (n+1) := by
  rw [gamma_width ha]
  unfold energy
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [norm_mul,gamma_unit,one_mul,
    show cell (2*(1/(4*a))) n r + 1/(2*a) = cell (2*(1/(4*a))) (n+1) r by
      unfold cell; push_cast; ring]

def GammaDrift (t : ℝ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n : ℕ in atTop, fresh (gammaWidth t) (n+1) + δ ≤
    8*(cellA (gammaWidth t) (n+1) - retention t * cellA (gammaWidth t) n)

theorem gamma_drift_suffices {t : ℝ} (ht : 0 < t) (hf : GammaDrift t) :
    vTest (gammaWidth t) := by
  obtain ⟨δ,hδ,he⟩ := hf
  exact drift_suffices (gamma_width_pos ht) hδ he

theorem gamma_drift_implies_rh {t : ℝ} (ht : 0 < t) {m : ZeroPoint → ℕ}
    (D : ContourData (gammaWidth t) m) (hg : Controlled (gammaWidth t) (higherPowers (gammaWidth t)))
    (hf : GammaDrift t) : RiemannHypothesis :=
  v_test_implies_rh D hg (gamma_drift_suffices ht hf)

theorem gamma_drift_iff_rh {t : ℝ} (ht : 0 < t) {m : ZeroPoint → ℕ}
    (D : ContourData (gammaWidth t) m) (hg : Controlled (gammaWidth t) (higherPowers (gammaWidth t)))
    (ha : Tendsto (fun n => cellA (gammaWidth t) (n+1) -
      retention t * cellA (gammaWidth t) n) atTop atTop) :
    GammaDrift t ↔ RiemannHypothesis := by
  refine ⟨gamma_drift_implies_rh ht D hg,fun rh => ?_⟩
  obtain ⟨C,hC⟩ := (fresh_iff_rh D hg).mpr rh
  refine ⟨1,zero_lt_one,?_⟩
  filter_upwards [ha.eventually (eventually_ge_atTop ((C+1)/8))] with n hn
  linarith [hC (n+1)]

#print axioms gamma_width
#print axioms retention_decreases
#print axioms gamma_lattice
#print axioms gamma_next
#print axioms gamma_unit
#print axioms gamma_shift_energy
#print axioms gamma_drift_suffices
#print axioms gamma_drift_implies_rh
#print axioms gamma_drift_iff_rh
end Theorem11.Energy
