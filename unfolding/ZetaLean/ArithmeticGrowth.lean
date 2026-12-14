import NormalizedEnergy

/-! Growth of the translated triangular prime-power discrepancy.
The arithmetic-to-spectral input is isolated in ContourData below. -/
noncomputable section
open Set Filter MeasureTheory
open scoped Topology
namespace Theorem11.Energy

def damp (b : ℝ) (F : ℝ → ℂ) (t : ℝ) := F t * (Real.exp (-b*t) : ℂ)
def Rate (h : ℝ) (F : ℝ → ℂ) (b : ℝ) :=
  ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ n : ℕ in atTop, energy h F n ≤ C * Real.exp (2*b*h*n)
def Subexp (h : ℝ) (F : ℝ → ℂ) :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ n : ℕ in atTop,
    energy h F n ≤ C * Real.exp (ε*h*n)
def slope (h : ℝ) (F : ℝ → ℂ) (n : ℕ) :=
  Real.log (1 + energy h F n) / (2*h*n)

variable {F G : ℝ → ℂ} {h b : ℝ}

lemma energy_nonneg (h : ℝ) (F : ℝ → ℂ) (n : ℕ) : 0 ≤ energy h F n :=
  intervalIntegral.integral_nonneg zero_le_one (fun _ _ => sq_nonneg _)

lemma damp_cont (b : ℝ) (hf : Continuous F) : Continuous (damp b F) := by
  unfold damp
  fun_prop

lemma damp_norm (F : ℝ → ℂ) (b t : ℝ) :
    ‖damp b F t‖^2 = ‖F t‖^2 * Real.exp (2*(-b*t)) := by
  rw [damp,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (Real.exp_pos _),
    mul_pow,two_mul,Real.exp_add,pow_two (Real.exp _)]

theorem damp_of_rate (hh : 0 < h) (hb : 0 ≤ b) (hf : Continuous F)
    (hr : Rate h F b) : Controlled h (damp b F) := by
  obtain ⟨C,hC,hr⟩ := hr
  obtain ⟨N,hN⟩ := hr.exists_forall_of_atTop
  obtain ⟨D,hD⟩ := Finite.bddAbove_range (fun i : Fin N => energy h (damp b F) i.val)
  have hd := damp_cont b hf
  refine ⟨hd,max C D,hC.trans (le_max_left _ _),fun n => ?_⟩
  by_cases hn : n < N
  · exact (hD (mem_range_self (⟨n,hn⟩ : Fin N))).trans (le_max_right _ _)
  apply le_trans _ (le_max_left C D)
  let q := Real.exp (-(2*b*h*n))
  have i1 : Continuous (fun r => ‖damp b F (cell h n r)‖^2) := by unfold cell; fun_prop
  have i2 : Continuous (fun r => ‖F (cell h n r)‖^2 * q) := by unfold cell; fun_prop
  refine (intervalIntegral.integral_mono_on zero_le_one (i1.intervalIntegrable _ _)
    (i2.intervalIntegrable _ _) (fun r hr => ?_)).trans ?_
  · rw [damp_norm]
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    apply Real.exp_le_exp.mpr
    unfold cell
    nlinarith [mul_nonneg (mul_nonneg hb hh.le) hr.1]
  · rw [intervalIntegral.integral_mul_const]
    refine (mul_le_mul_of_nonneg_right (hN n (le_of_not_gt hn)) (Real.exp_pos _).le).trans ?_
    rw [mul_assoc, ← Real.exp_add, add_neg_cancel,Real.exp_zero,mul_one]

lemma undamp_of_control (hh : 0 < h) (hb : 0 ≤ b) (hf : Continuous F)
    (hd : Controlled h (damp b F)) : Rate h F b := by
  obtain ⟨hc,B,hB,hd⟩ := hd
  refine ⟨B * Real.exp (2*b*h),by positivity,Eventually.of_forall fun n => ?_⟩
  let q := Real.exp (2*b*h+2*b*h*n)
  have i1 : Continuous (fun r => ‖F (cell h n r)‖^2) := by unfold cell; fun_prop
  have i2 : Continuous (fun r => ‖damp b F (cell h n r)‖^2 * q) := by unfold cell; fun_prop
  refine (intervalIntegral.integral_mono_on zero_le_one (i1.intervalIntegrable _ _)
    (i2.intervalIntegrable _ _) (fun r hr => ?_)).trans ?_
  · unfold q
    rw [damp_norm,mul_assoc,← Real.exp_add]
    apply le_mul_of_one_le_right (sq_nonneg _)
    apply Real.one_le_exp_iff.mpr
    unfold cell
    nlinarith [mul_nonneg (mul_nonneg hb hh.le) (sub_nonneg.mpr hr.2)]
  · rw [intervalIntegral.integral_mul_const, mul_assoc B, ← Real.exp_add]
    exact mul_le_mul_of_nonneg_right (hd n) (Real.exp_pos _).le

lemma damp_control (hh : 0 < h) (hb : 0 ≤ b) (hg : Controlled h G) :
    Controlled h (damp b G) := by
  apply damp_of_rate hh hb hg.1
  obtain ⟨_,B,hB,hg⟩ := hg
  exact ⟨B,hB,Eventually.of_forall fun n => (hg n).trans
    (le_mul_of_one_le_right hB (Real.one_le_exp_iff.mpr (by positivity)))⟩

lemma damp_sub (b : ℝ) (F G : ℝ → ℂ) : damp b (F-G) = damp b F - damp b G := by
  ext t
  all_goals simp only [damp, Pi.sub_apply,sub_mul]

def shifted (b : ℝ) (i : ZeroPoint) := center i - (b : ℂ)

lemma damp_signal (h b : ℝ) (m : ZeroPoint → ℕ) :
    damp b (signal h m) = modes (shifted b) (coeff h center m) := by
  funext t
  unfold damp signal modes shifted
  rw [← tsum_mul_right]
  apply tsum_congr
  intro i
  rw [mul_assoc,Complex.ofReal_exp,← Complex.exp_add,sub_mul]
  push_cast
  ring_nf

lemma shift_sep (hb : 0 ≤ b) (hs : separated center) : separated (shifted b) := by
  intro x hx
  obtain ⟨d,hd,h⟩ := hs (x+b) (by simp; linarith)
  refine ⟨d, hd,fun i hi => ?_⟩
  rw [shifted, show x-(center i-b) = x+b-center i by ring]
  exact h i (fun he => hi (sub_eq_iff_eq_add.mpr he))



/-- The same prime-power coefficient as in Mathlib's von Mangoldt definition. -/
def vm (n : ℕ) : ℝ := if IsPrimePow n then Real.log n.minFac else 0

def primeTerm (h : ℝ) (n : ℕ) (t : ℝ) : ℝ :=
  vm n / Real.sqrt n * (max 0 (h - |t - Real.log n|) / h^2)

def primeSum (h t : ℝ) : ℝ := ∑' n : ℕ, primeTerm h n t

def discrepancy (h t : ℝ) : ℂ :=
  weight h (1/2) * (Real.exp (t/2) : ℂ) - (primeSum h t : ℂ)

theorem primeSum_finite {t : ℝ} {N : ℕ} (hn : Real.exp (t+h) < N) :
    primeSum h t = ∑ i ∈ Finset.range N, primeTerm h i t := by
  apply tsum_eq_sum
  intro i hi
  have hi' : N ≤ i := le_of_not_gt (by simpa using hi)
  have hl : Real.exp (t+h) < i := hn.trans_le (by exact_mod_cast hi')
  have hp := (Real.exp_pos _).trans hl
  have ht := (Real.log_le_iff_le_exp hp).not.mpr (not_le.mpr hl)
  have hh : h - |t - Real.log i| ≤ 0 := by linarith [neg_le_abs (t-Real.log i)]
  rw [primeTerm,max_eq_left hh,zero_div,mul_zero]

theorem continuous_discrepancy (h : ℝ) : Continuous (discrepancy h) := by
  have hc : Continuous (primeSum h) := by
    rw [continuous_iff_continuousAt]
    intro t
    obtain ⟨N,hN⟩ := exists_nat_gt (Real.exp (t+h))
    have hf : Continuous (fun u => ∑ i ∈ Finset.range N, primeTerm h i u) := by
      unfold primeTerm
      fun_prop
    apply hf.continuousAt.congr_of_eventuallyEq
    have ho : IsOpen {u : ℝ | Real.exp (u+h) < N} := isOpen_lt (by fun_prop) continuous_const
    filter_upwards [ho.mem_nhds hN] with u hu
    exact primeSum_finite hu
  unfold discrepancy
  fun_prop

/-- Explicit inputs for the arithmetic application. The error is controlled
only after subtracting the spectral sum, not for the discrepancy itself. -/
structure ContourData (h : ℝ) (m : ZeroPoint → ℕ) : Prop where
  width : 0 < h
  strip : Strip
  mult : ∀ i, 0 < m i
  mass : Mass center m
  tail : Controlled h (discrepancy h - signal h m)

variable {m : ZeroPoint → ℕ}

theorem arithmetic_rate_iff (D : ContourData h m) (hb : 0 ≤ b) :
    Rate h (discrepancy h) b ↔ ∀ i, (center i).re ≤ b := by
  have hz (i : ZeroPoint) : -1/2 ≤ (center i).re ∧ (center i).re ≤ 1/2 := by
    simp [center]
    constructor <;> linarith [(D.strip i).1,(D.strip i).2]
  have hc := mass_coeff D.width D.mult D.mass hz
  have hi : Function.Injective (shifted b) := by
    intro i j he
    exact Subtype.ext (sub_left_inj.mp (sub_left_inj.mp he))
  haveI : Countable ZeroPoint := by
    apply countable_univ_iff.mp
    refine (show Summable _ from D.mass).countable_support.mono ?_
    intro i _
    simp only [Function.mem_support]
    have := D.mult i
    positivity
  have ht := damp_control D.width hb D.tail
  rw [damp_sub,damp_signal] at ht
  have hf := continuous_discrepancy h
  constructor
  · intro hr i
    have hd := control_sub (damp_of_rate D.width hb hf hr) ht
    rw [sub_sub_cancel] at hd
    by_contra! he
    have hp : 0 < (shifted b i).re := by simpa [shifted] using sub_pos.mpr he
    have hu (j : ZeroPoint) : (shifted b j).re ≤ 1/2 := by
      rw [shifted,Complex.sub_re,Complex.ofReal_re]
      linarith [(hz j).2]
    have hn := no_right_pole D.width hc (shift_sep hb (mass_separated D.mult D.mass)) hi
      (initial_of_strip D.width hc hu) hd i hp
    exact (mul_ne_zero (Nat.cast_ne_zero.mpr (D.mult i).ne')
      (weight_ne D.width (hb.trans_lt he).ne')) hn
  intro hu
  have hs : Controlled h (modes (shifted b) (coeff h center m)) := by
    have he := (damp_cont b hf).sub ht.1
    simp only [Pi.sub_apply,sub_sub_cancel] at he
    refine control_of_bound (M := ∑' i, ‖coeff h center m i‖) he ?_
    intro n r hr
    have hp : 0 ≤ cell h n r := mul_nonneg D.width.le (add_nonneg (Nat.cast_nonneg _) hr.1)
    have hbnd (i : ZeroPoint) : ‖coeff h center m i * Complex.exp
        (shifted b i * (cell h n r : ℂ))‖ ≤ ‖coeff h center m i‖ := by
      rw [norm_mul,Complex.norm_exp]
      apply mul_le_of_le_one_right (norm_nonneg _) (Real.exp_le_one_iff.mpr _)
      simpa [Complex.mul_re,shifted] using mul_nonpos_of_nonpos_of_nonneg
        (sub_nonpos.mpr (hu i)) hp
    exact (norm_tsum_le_tsum_norm (Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hbnd hc)).trans
      (Summable.tsum_le_tsum hbnd (Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hbnd hc) hc)
  apply undamp_of_control D.width hb hf
  simpa using control_add ht hs

theorem arithmetic_subexp_iff_rh (D : ContourData h m) :
    Subexp h (discrepancy h) ↔ RiemannHypothesis := by
  constructor
  · intro hs
    have hup (i : ZeroPoint) : i.val.re ≤ 1/2 := by
      by_contra! hn
      have hp : 0 < (center i).re := by simpa [center] using sub_pos.mpr hn
      have hr : Rate h (discrepancy h) ((center i).re/2) := by
        unfold Rate
        rw [show 2*((center i).re/2) = (center i).re by ring]
        exact hs _ hp
      exact (not_le.mpr (half_lt_self hp)) ((arithmetic_rate_iff D (half_pos hp).le).mp hr i)
    intro s h0 hn h1
    let i : ZeroPoint := ⟨s,h0,hn,h1⟩
    obtain ⟨j,hj⟩ := reflect_point D.strip i
    have ht := hup j
    rw [hj,Complex.sub_re,Complex.one_re] at ht
    change i.val.re = 1/2
    linarith [hup i]
  · intro rh ε he
    have hr := (arithmetic_rate_iff D (half_pos he).le).mpr (fun i => by
      simpa [center,rh i.val i.property.1 i.property.2.1 i.property.2.2] using (half_pos he).le)
    unfold Rate at hr
    simpa only [show 2*(ε/2) = ε by ring] using hr

#print axioms arithmetic_subexp_iff_rh

lemma slope_nonneg (hh : 0 < h) (F : ℝ → ℂ) (n : ℕ) : 0 ≤ slope h F n :=
  div_nonneg (Real.log_nonneg (le_add_of_nonneg_right (energy_nonneg _ _ _))) (by positivity)

lemma rate_of_slope (hh : 0 < h) (he : ∀ᶠ n in atTop, slope h F n ≤ b) :
    Rate h F b := by
  refine ⟨1, zero_le_one, ?_⟩
  filter_upwards [he, eventually_gt_atTop (0:ℕ)] with n hn hn'
  unfold slope at hn
  rw [div_le_iff₀ (by positivity : 0 < 2*h*n), Real.log_le_iff_le_exp
    (by linarith [energy_nonneg h F n] : 0 < 1 + energy h F n)] at hn
  rw [one_mul,show 2*b*h*n = b*(2*h*n) by ring]
  exact (le_add_of_nonneg_left zero_le_one).trans hn

lemma slope_of_rate (hh : 0 < h) (hb : 0 ≤ b) (hr : Rate h F b)
    {d : ℝ} (hd : b < d) : ∀ᶠ n in atTop, slope h F n ≤ d := by
  obtain ⟨C,hC,he⟩ := hr
  have hpos : 0 < (d-b)*(2*h) := mul_pos (sub_pos.mpr hd) (by positivity)
  obtain ⟨N,hN⟩ := exists_nat_gt (Real.log (1+C) / ((d-b)*(2*h)))
  filter_upwards [he,eventually_ge_atTop N,eventually_gt_atTop (0:ℕ)] with n hn hN' hn'
  have hle : Real.log (1+C) ≤ (d-b)*(2*h*n) := by
    rw [← mul_assoc,mul_comm _ (n:ℝ)]
    exact (div_le_iff₀ hpos).mp (hN.le.trans (by exact_mod_cast hN'))
  have hc := (Real.log_le_iff_le_exp (by positivity : 0 < 1+C)).mp hle
  unfold slope
  rw [div_le_iff₀ (by positivity : 0 < 2*h*n), Real.log_le_iff_le_exp
    (by linarith [energy_nonneg h F n] : 0 < 1 + energy h F n)]
  calc
    _ ≤ Real.exp (2*b*h*n) + C*Real.exp (2*b*h*n) :=
      add_le_add (Real.one_le_exp_iff.mpr (by positivity)) hn
    _ = (1+C)*Real.exp (2*b*h*n) := by ring
    _ ≤ Real.exp ((d-b)*(2*h*n))*Real.exp (2*b*h*n) :=
      mul_le_mul_of_nonneg_right hc (Real.exp_pos _).le
    _ = _ := by rw [← Real.exp_add]; ring_nf

/-- Include zero to avoid requiring a separate existence theorem for a zeta zero. -/
def displacements := insert (0:ℝ) (Set.range fun i => (center i).re)

theorem arithmetic_growth (D : ContourData h m) :
    limsup (slope h (discrepancy h)) atTop = sSup displacements := by
  have hhalf : ∀ i, (center i).re ≤ 1/2 := by
    intro i
    simp [center]
    linarith [(D.strip i).2]
  have hbd := isBoundedUnder_of_eventually_le
    (slope_of_rate D.width (by norm_num : (0:ℝ) ≤ 1/2)
      ((arithmetic_rate_iff D (by norm_num : (0:ℝ) ≤ 1/2)).mpr hhalf)
      (by norm_num : (1:ℝ)/2 < 1))
  have hn := slope_nonneg D.width (discrepancy h)
  have hc := isCoboundedUnder_le_of_le atTop hn
  symm
  refine IsLUB.csSup_eq (s := displacements) ?_ ⟨0,Or.inl rfl⟩
  rw [isLUB_iff_le_iff]
  intro b
  constructor
  · intro hl x hx
    apply le_trans _ hl
    apply le_limsup_of_le hbd
    intro d hd
    obtain ⟨n,hn'⟩ := hd.exists
    have hp := (hn n).trans hn'
    rcases hx with he | ⟨i,rfl⟩
    · exact le_trans (le_of_eq he) hp
    · exact (arithmetic_rate_iff D hp).mp (rate_of_slope D.width hd) i
  · intro hu
    have hb : 0 ≤ b := hu (Or.inl rfl)
    have hr := (arithmetic_rate_iff D hb).mpr (fun i => hu (Or.inr ⟨i,rfl⟩))
    by_contra! hn'
    obtain ⟨d,hd,hle⟩ := exists_between hn'
    exact (not_le.mpr hle) (limsup_le_of_le hc (slope_of_rate D.width hb hr hd))

#print axioms arithmetic_rate_iff
#print axioms arithmetic_growth



/-- Unconditional residue of the actual logarithmic derivative at the pole. -/
theorem zeta_log_residue :
    Tendsto (fun s : ℂ => (s-1)*(deriv riemannZeta s / riemannZeta s))
      (𝓝[≠] 1) (𝓝 (-1)) := by
  classical
  let f := fun s : ℂ => (s-1)*riemannZeta s
  let g := Function.update f 1 1
  have hg1 : g 1 = 1 := by simp [g]
  have he (s : ℂ) (hs : s ≠ 1) : g =ᶠ[𝓝 s] f := by
    filter_upwards [eventually_ne_nhds hs] with y hy
    exact Function.update_of_ne hy _ _
  have hd (s : ℂ) (hs : s ≠ 1) : HasDerivAt g
      (1 * riemannZeta s + (s-1)*deriv riemannZeta s) s :=
    (((hasDerivAt_id' s).sub_const 1).mul
      (differentiableAt_riemannZeta hs).hasDerivAt).congr_of_eventuallyEq (he s hs)
  have ha : AnalyticAt ℂ g 1 := by
    apply Complex.analyticAt_of_differentiable_on_punctured_nhds_of_continuousAt
    · filter_upwards [self_mem_nhdsWithin] with s hs
      exact (hd s hs).differentiableAt
    · exact continuousAt_update_same.mpr riemannZeta_residue_one
  have hc : ContinuousAt (fun s : ℂ => (s-1)*(deriv g s / g s) - 1) 1 :=
    ((continuousAt_id.sub continuousAt_const).mul (ha.deriv.continuousAt.div
      ha.continuousAt (by rw [hg1]; exact one_ne_zero))).sub continuousAt_const
  have ht : Tendsto (fun s : ℂ => (s-1)*(deriv g s / g s) - 1) (𝓝[≠] 1) (𝓝 (-1)) := by
    simpa using hc.tendsto.mono_left (nhdsWithin_le_nhds (s := {(1:ℂ)}ᶜ))
  apply ht.congr'
  filter_upwards [self_mem_nhdsWithin, riemannZeta_residue_one.eventually_ne one_ne_zero] with s hs hn
  have hn' : riemannZeta s ≠ 0 := right_ne_zero_of_mul hn
  have hn'' : s-1 ≠ 0 := sub_ne_zero.mpr hs
  rw [(hd s hs).deriv, (he s hs).eq_of_nhds]
  unfold f
  field_simp
  ring

/-- The pole term and the weighted zeta logarithmic derivative have opposite residues.
No contour or zero-distribution hypothesis is needed here. -/
theorem weighted_pole_cancels (hh : 0 < h) :
    Tendsto (fun s : ℂ => (s-1) * (weight h (1/2) / (s-1) +
      weight h (s-1/2) * (deriv riemannZeta s / riemannZeta s))) (𝓝[≠] 1) (𝓝 0) := by
  have hn : (1:ℂ)-1/2 ≠ 0 := by norm_num
  have hw : ContinuousAt (fun s : ℂ => weight h (s-1/2)) 1 := by
    have hh' : (h:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hh.ne'
    have hd : (h:ℂ)*(1-1/2)/2 ≠ 0 := div_ne_zero (mul_ne_zero hh' hn) (by norm_num)
    have hc : ContinuousAt (fun s : ℂ => (Complex.sinh (h*(s-1/2)/2) / (h*(s-1/2)/2))^2) 1 := by
      apply ContinuousAt.pow
      have hu : ContinuousAt (fun s : ℂ => (h:ℂ)*(s-1/2)/2) 1 := by fun_prop
      have hv : ContinuousAt (fun s : ℂ => Complex.sinh ((h:ℂ)*(s-1/2)/2)) 1 := by
        simp only [Complex.sinh]
        fun_prop
      exact hv.div hu hd
    apply hc.congr_of_eventuallyEq
    filter_upwards [(continuousAt_id.sub continuousAt_const).tendsto.eventually_ne hn] with s hs
    exact if_neg hs
  have hw' : Tendsto (fun s : ℂ => weight h (s-1/2)) (𝓝[≠] 1) (𝓝 (weight h (1/2))) := by
    simpa only [show (1:ℂ)-1/2 = 1/2 by norm_num] using
      hw.tendsto.mono_left (nhdsWithin_le_nhds (s := {(1:ℂ)}ᶜ))
  have ht := (hw'.mul zeta_log_residue).const_add (weight h (1/2))
  rw [mul_neg_one,add_neg_cancel] at ht
  apply ht.congr'
  filter_upwards [self_mem_nhdsWithin] with s hs
  rw [mul_add, mul_div_cancel₀ _ (sub_ne_zero.mpr hs)]
  ring

#print axioms zeta_log_residue
#print axioms weighted_pole_cancels
/-- Sufficient fixed-contour inputs. Equality is needed only for nonnegative t. -/
theorem contour_of_left (hh : 0 < h) (hs : Strip) (hm : ∀ i, 0 < m i)
    (ht : Mass center m) (hc : Continuous (signal h m))
    {M : ℝ} (hM : 0 ≤ M) {R : ℝ → ℂ}
    (he : ∀ t : ℝ, 0 ≤ t → discrepancy h t = signal h m t + R t)
    (hr : ∀ t : ℝ, 0 ≤ t → ‖R t‖ ≤ M * Real.exp (-(3/2)*t)) :
    ContourData h m := by
  refine ⟨hh,hs,hm,ht,control_left hh (by norm_num : (0:ℝ) ≤ 3/2) hM
    ((continuous_discrepancy h).sub hc) ?_⟩
  intro t hp
  simpa [he t hp] using hr t hp

lemma rate_add_controlled (hh : 0 < h) (hb : 0 ≤ b) (hf : Continuous F)
    (hg : Controlled h G) : Rate h (F+G) b ↔ Rate h F b := by
  have hd := damp_control hh hb hg
  have he : damp b (F+G) = damp b F + damp b G := by
    funext t
    simp only [damp, Pi.add_apply, add_mul]
  constructor
  · intro hr
    have hs := damp_of_rate hh hb (show Continuous (F+G) from hf.add hg.1) hr
    rw [he] at hs
    apply undamp_of_control hh hb hf
    simpa using control_sub hs hd
  · intro hr
    apply undamp_of_control hh hb (show Continuous (F+G) from hf.add hg.1)
    rw [he]
    exact control_add (damp_of_rate hh hb hf hr) hd

def higherPowers (h t : ℝ) : ℂ :=
  ↑(∑' n : ℕ, if Nat.Prime n then (0:ℝ) else primeTerm h n t)

/-- Adding the higher powers back to main minus all prime powers leaves main minus primes. -/
def primeOnly (h : ℝ) := discrepancy h + higherPowers h

theorem primeOnly_finite {t : ℝ} {N : ℕ} (hn : Real.exp (t+h) < N) :
    primeOnly h t = weight h (1/2) * (Real.exp (t/2) : ℂ) -
      ↑(∑ i ∈ Finset.range N, if Nat.Prime i then primeTerm h i t else (0:ℝ)) := by
  have he : higherPowers h t =
      ↑(∑ i ∈ Finset.range N, if Nat.Prime i then (0:ℝ) else primeTerm h i t) := by
    unfold higherPowers
    congr 1
    apply tsum_eq_sum
    intro i hi
    have hi' : N ≤ i := le_of_not_gt (by simpa using hi)
    have hl : Real.exp (t+h) < i := hn.trans_le (by exact_mod_cast hi')
    have ht := (Real.log_le_iff_le_exp ((Real.exp_pos _).trans hl)).not.mpr (not_le.mpr hl)
    have hh : h - |t - Real.log i| ≤ 0 := by linarith [neg_le_abs (t-Real.log i)]
    simp [primeTerm,max_eq_left hh]
  have hd : (∑ i ∈ Finset.range N, primeTerm h i t) =
      (∑ i ∈ Finset.range N, if Nat.Prime i then primeTerm h i t else (0:ℝ)) +
      (∑ i ∈ Finset.range N, if Nat.Prime i then (0:ℝ) else primeTerm h i t) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    split <;> simp
  rw [primeOnly,Pi.add_apply,he,discrepancy,primeSum_finite hn,hd,Complex.ofReal_add]
  ring

theorem primeOnly_subexp_iff_rh (D : ContourData h m) (hg : Controlled h (higherPowers h)) :
    Subexp h (primeOnly h) ↔ RiemannHypothesis := by
  rw [← arithmetic_subexp_iff_rh D]
  unfold Subexp
  apply forall_congr'
  intro ε
  apply forall_congr'
  intro he
  have hr := rate_add_controlled D.width (half_pos he).le (continuous_discrepancy h) hg
  unfold Rate at hr
  rw [show 2*(ε/2) = ε by ring] at hr
  exact hr

#print axioms contour_of_left
#print axioms primeOnly_finite
#print axioms primeOnly_subexp_iff_rh
end Theorem11.Energy
