import PrimeCorrelation

/-! The single translated prime difference and its surviving spectral modes. -/
noncomputable section
open Filter MeasureTheory
namespace Theorem11.Energy

def vTest (d : ℝ) : Prop :=
  ∀ᶠ n : ℕ in atTop, energy (2*d) (incoming d) n + energy (2*d) (outgoing d) n ≤
    8 * sameMean d (2*d) n

theorem single_window (d h : ℝ) (n : ℕ) :
    energy h (incoming d) n = Real.exp (-d) *
      energy h (fun t => outgoing d (t-d)) n := by
  unfold energy
  rw [← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [edge_lag, norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs,
    backward, pow_two, ← Real.exp_add, show -(d/2) + -(d/2) = -d by ring]

lemma v_cont (d : ℝ) : Continuous (outgoing d) := by
  have hc := continuous_prime_error d
  unfold outgoing
  fun_prop

theorem v_subexp_of_test {d : ℝ} (hd : 0 < d) (ht : vTest d) :
    Subexp d (outgoing d) := by
  intro ε he
  obtain ⟨C,hC,hb⟩ := diagonal_subexp hd (by positivity : 0 < 2*d) ε he
  obtain ⟨N,hN⟩ := eventually_atTop.1 (ht.and hb)
  refine ⟨16*C, by positivity, eventually_atTop.2 ⟨2*N, ?_⟩⟩
  intro k hk
  let n := k/2
  obtain ⟨ha,hb'⟩ := hN n (by unfold n; omega)
  change sameMean d (2*d) n ≤ _ at hb'
  rw [split_energy (v_cont d)] at ha
  have hs : energy d (outgoing d) k ≤ 16*C*Real.exp (ε*(2*d)*n) := by
    rcases (show k = 2*n ∨ k = 2*n+1 by unfold n; omega) with h | h <;> rw [h] <;>
      linarith [energy_nonneg (2*d) (incoming d) n, energy_nonneg d (outgoing d) (2*n),
        energy_nonneg d (outgoing d) (2*n+1)]
  refine hs.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (by positivity))
  rw [show ε*(2*d)*n = ε*d*(↑(2*n : ℕ):ℝ) by push_cast; ring]
  have hn : 2*n ≤ k := by unfold n; omega
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast hn) (by positivity)

def vDiff (d : ℝ) (F : ℝ → ℂ) (t : ℝ) := F (t+d) - forward d * F t

theorem v_control {d : ℝ} {F : ℝ → ℂ} (hf : Controlled d F) :
    Controlled d (vDiff d F) := by
  obtain ⟨hc,B,hB,hb⟩ := hf
  have h1 : Controlled d (fun t => F (t+d)) := by
    refine ⟨by fun_prop,B,hB,fun n => ?_⟩
    convert hb (n+1) using 1
    unfold energy
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only
    rw [show cell d n r + d = cell d (n+1) r by unfold cell; push_cast; ring]
  have h2 : Controlled d (fun t => (forward d : ℂ) * F t) := by
    refine ⟨by fun_prop,‖(forward d : ℂ)‖^2 * B, by positivity, fun n => ?_⟩
    unfold energy
    simp only [norm_mul,mul_pow]
    rw [intervalIntegral.integral_const_mul]
    exact mul_le_mul_of_nonneg_left (hb n) (sq_nonneg _)
  exact control_sub h1 h2

def vCoeff (d : ℝ) (m : ZeroPoint → ℕ) (i : ZeroPoint) :=
  coeff d center m i * (Complex.exp (center i * d) - forward d)

variable {d : ℝ} {m : ZeroPoint → ℕ}

lemma exponent_lt (hd : 0 < d) {z : ℂ} (hz : z.re < 1/2) :
    ‖Complex.exp (z * d)‖ < forward d := by
  rw [Complex.norm_exp,forward,Real.exp_lt_exp,Complex.mul_re,Complex.ofReal_re,
    Complex.ofReal_im,mul_zero,sub_zero]
  nlinarith

theorem v_detects (hd : 0 < d) {z : ℂ} (hl : 0 < z.re) (hu : z.re < 1/2) :
    weight d z * (Complex.exp (z*d) - forward d) ≠ 0 := by
  apply mul_ne_zero (weight_ne hd hl.ne')
  apply sub_ne_zero.mpr
  intro h
  have he := exponent_lt hd hu
  rw [h,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (show 0 < forward d from Real.exp_pos _)] at he
  exact lt_irrefl _ he

lemma v_strip (D : ContourData d m) (i : ZeroPoint) :
    -1/2 ≤ (center i).re ∧ (center i).re < 1/2 := by
  simp [center]
  constructor <;> linarith [(D.strip i).1,(D.strip i).2]

lemma v_mass (D : ContourData d m) : Summable (fun i => ‖vCoeff d m i‖) := by
  have hc := mass_coeff D.width D.mult D.mass
    (fun i => ⟨(v_strip D i).1,(v_strip D i).2.le⟩)
  refine Summable.of_nonneg_of_le (fun i => norm_nonneg _) ?_ (hc.mul_right (forward d + forward d))
  intro i
  rw [vCoeff,norm_mul]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  refine (norm_sub_le _ _).trans ?_
  rw [Complex.norm_real,Real.norm_eq_abs,abs_of_pos (show 0 < forward d from Real.exp_pos _)]
  exact add_le_add (exponent_lt D.width (v_strip D i).2).le le_rfl

lemma v_modes (D : ContourData d m) :
    vDiff d (signal d m) = modes center (vCoeff d m) := by
  have hc := mass_coeff D.width D.mult D.mass
    (fun i => ⟨(v_strip D i).1,(v_strip D i).2.le⟩)
  have hs (t : ℝ) : Summable (fun i => coeff d center m i * Complex.exp (center i * t)) := by
    apply Summable.of_norm
    refine Summable.of_nonneg_of_le (fun i => norm_nonneg _) ?_ (hc.mul_right (Real.exp |t|))
    intro i
    rw [norm_mul,Complex.norm_exp]
    apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
    rw [Real.exp_le_exp,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,mul_zero,sub_zero]
    refine (le_abs_self _).trans ?_
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (abs_le.mpr (by
      constructor <;> linarith [(v_strip D i).1,(v_strip D i).2]))
  funext t
  unfold vDiff signal modes
  rw [← tsum_mul_left, ← (hs (t+d)).tsum_sub ((hs t).mul_left (forward d : ℂ))]
  apply tsum_congr
  intro i
  rw [Complex.ofReal_add,mul_add,Complex.exp_add,vCoeff]
  ring

#print axioms single_window
#print axioms v_subexp_of_test
#print axioms v_control
#print axioms v_detects
#print axioms v_mass
#print axioms v_modes

theorem v_implies_rh (D : ContourData d m) (hg : Controlled d (higherPowers d))
    (hv : Subexp d (outgoing d)) : RiemannHypothesis := by
  have htail := v_control (control_add D.tail hg)
  have he : vDiff d (discrepancy d - signal d m + higherPowers d) =
      outgoing d - modes center (vCoeff d m) := by
    rw [← v_modes D]
    funext t
    simp only [Pi.sub_apply,Pi.add_apply,vDiff,outgoing,primeOnly]
    ring
  rw [he] at htail
  haveI : Countable ZeroPoint := by
    apply Set.countable_univ_iff.mp
    refine (show Summable _ from D.mass).countable_support.mono ?_
    intro i _
    simp only [Function.mem_support]
    have := D.mult i
    positivity
  have hup (i : ZeroPoint) : i.val.re ≤ 1/2 := by
    by_contra! hn
    have hp : 0 < (center i).re := by simpa [center] using sub_pos.mpr hn
    let b := (center i).re/2
    have hb : 0 ≤ b := (half_pos hp).le
    have hr : Rate d (outgoing d) b := by
      unfold Rate
      rw [show 2*b = (center i).re by unfold b; ring]
      exact hv _ hp
    have ht := damp_control D.width hb htail
    rw [damp_sub] at ht
    have hc := control_sub (damp_of_rate D.width hb (v_cont d) hr) ht
    rw [sub_sub_cancel] at hc
    have hdamp : damp b (modes center (vCoeff d m)) = modes (shifted b) (vCoeff d m) := by
      funext t
      unfold damp modes shifted
      rw [← tsum_mul_right]
      apply tsum_congr
      intro j
      rw [mul_assoc,Complex.ofReal_exp,← Complex.exp_add,sub_mul]
      push_cast
      ring_nf
    rw [hdamp] at hc
    have hi : Function.Injective (shifted b) := by
      intro j k hj
      exact Subtype.ext (sub_left_inj.mp (sub_left_inj.mp hj))
    have hu (j : ZeroPoint) : (shifted b j).re ≤ 1/2 := by
      rw [shifted,Complex.sub_re,Complex.ofReal_re]
      linarith [(v_strip D j).2]
    have hpos : 0 < (shifted b i).re := by
      rw [shifted,Complex.sub_re,Complex.ofReal_re]
      exact sub_pos.mpr (half_lt_self hp)
    have hzero := no_right_pole D.width (v_mass D) (shift_sep hb (mass_separated D.mult D.mass))
      hi (initial_of_strip D.width (v_mass D) hu) hc i hpos
    rw [vCoeff,coeff,mul_assoc] at hzero
    exact (mul_ne_zero (Nat.cast_ne_zero.mpr (D.mult i).ne')
      (v_detects D.width hp (v_strip D i).2)) hzero
  intro s h0 hn h1
  let i : ZeroPoint := ⟨s,h0,hn,h1⟩
  obtain ⟨j,hj⟩ := reflect_point D.strip i
  have ht := hup j
  rw [hj,Complex.sub_re,Complex.one_re] at ht
  change i.val.re = 1/2
  linarith [hup i]

theorem v_test_implies_rh (D : ContourData d m) (hg : Controlled d (higherPowers d))
    (ht : vTest d) : RiemannHypothesis :=
  v_implies_rh D hg (v_subexp_of_test D.width ht)

#print axioms v_implies_rh
#print axioms v_test_implies_rh

theorem v_control_of_rh (D : ContourData d m) (hg : Controlled d (higherPowers d))
    (rh : RiemannHypothesis) : Controlled d (outgoing d) := by
  have hs := (rh_iff_energy D.width D.strip D.mult D.mass).mp rh
  have hc := control_add D.tail hs
  rw [sub_add_cancel] at hc
  exact v_control (control_add hc hg)

theorem v_test_of_control (hc : Controlled d (outgoing d))
    (ha : Tendsto (sameMean d (2*d)) atTop atTop) : vTest d := by
  obtain ⟨hf,B,hB,hb⟩ := hc
  have hi : Continuous (incoming d) := by
    have hp := continuous_prime_error d
    unfold incoming
    fun_prop
  have hl (k : ℕ) : energy d (incoming d) (k+1) ≤ Real.exp (-d)*B := by
    rw [single_window]
    apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
    refine le_trans (le_of_eq ?_) (hb k)
    unfold energy
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only
    rw [show cell d (k+1) r - d = cell d k r by unfold cell; push_cast; ring]
  unfold vTest
  filter_upwards [eventually_ge_atTop 1, ha.eventually (eventually_ge_atTop (Real.exp (-d)*B+B))]
    with n hn hn'
  rw [split_energy hi,split_energy hf]
  have hx := hl (2*n-1)
  rw [show 2*n-1+1 = 2*n by omega] at hx
  have hq : 0 ≤ Real.exp (-d)*B := by positivity
  linarith [hl (2*n), hb (2*n), hb (2*n+1)]

theorem v_test_iff_rh (D : ContourData d m) (hg : Controlled d (higherPowers d))
    (ha : Tendsto (sameMean d (2*d)) atTop atTop) :
    vTest d ↔ RiemannHypothesis :=
  ⟨v_test_implies_rh D hg, fun rh => v_test_of_control (v_control_of_rh D hg rh) ha⟩

#print axioms v_control_of_rh
#print axioms v_test_of_control
#print axioms v_test_iff_rh

/-- No diagonal asymptotic is needed for either of these two criteria. -/
theorem v_subexp_iff_rh (D : ContourData d m) (hg : Controlled d (higherPowers d)) :
    Subexp d (outgoing d) ↔ RiemannHypothesis := by
  refine ⟨v_implies_rh D hg, fun rh ε he => ?_⟩
  obtain ⟨_,B,hB,hb⟩ := v_control_of_rh D hg rh
  refine ⟨B,hB,Eventually.of_forall fun n => (hb n).trans ?_⟩
  have hd := D.width
  exact le_mul_of_one_le_right hB (Real.one_le_exp_iff.mpr (by positivity))

theorem v_control_iff_rh (D : ContourData d m) (hg : Controlled d (higherPowers d)) :
    Controlled d (outgoing d) ↔ RiemannHypothesis := by
  refine ⟨fun hc => (v_subexp_iff_rh D hg).mp ?_, v_control_of_rh D hg⟩
  obtain ⟨_,B,hB,hb⟩ := hc
  intro ε he
  refine ⟨B,hB,Eventually.of_forall fun n => (hb n).trans ?_⟩
  have hd := D.width
  exact le_mul_of_one_le_right hB (Real.one_le_exp_iff.mpr (by positivity))

#print axioms v_subexp_iff_rh
#print axioms v_control_iff_rh
end Theorem11.Energy
