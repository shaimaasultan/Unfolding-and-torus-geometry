import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.SpecialFunctions.Gamma.Beta
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/-! Shaimaa Said Soltan, Unfolding and torus geometry, §§17.5–17.8.
The parameter a here is the lattice parameter, not a horizontal displacement.
All equations concern exact real or complex numbers. -/
noncomputable section
open Real Set
namespace Theorem11

def c (a : ℝ) := (Real.tan (a / 2))⁻¹
def height (a : ℝ) := c a * (c a + 1)
def root (t : ℝ) := (√(1 + 4*t) - 1) / 2
def principal (t : ℝ) := 2 * Real.arctan (root t)⁻¹
def excluded (t : ℝ) := 2 * π - 2 * Real.arctan (root t + 1)⁻¹

variable {a b t : ℝ}

lemma root_pos (ht : 0 < t) : 0 < root t := by
  have h := Real.sq_sqrt (show 0 ≤ 1 + 4*t by linarith)
  have hn := Real.sqrt_nonneg (1 + 4*t)
  unfold root
  nlinarith

lemma root_eq (ht : 0 < t) : root t * (root t + 1) = t := by
  unfold root
  nlinarith [Real.sq_sqrt (show 0 ≤ 1 + 4*t by linarith)]

/-- Rationalized form used in parameters_from_height. -/
theorem stable_root (ht : 0 < t) :
    root t = t / (√(t + 1/4) + 1/2) := by
  have h : √(t + 1/4) = root t + 1/2 := by
    apply (Real.sqrt_eq_iff_mul_self_eq_of_pos (by linarith [root_pos ht] : 0 < root t + 1/2)).mpr
    nlinarith [root_eq ht]
  rw [h, show root t + 1/2 + 1/2 = root t + 1 by ring]
  exact (eq_div_iff (by linarith [root_pos ht] : root t + 1 ≠ 0)).2 (root_eq ht)

lemma c_pos (ha : a ∈ Ioo 0 π) : 0 < c a :=
  inv_pos.mpr (Real.tan_pos_of_pos_of_lt_pi_div_two (by linarith [ha.1]) (by linarith [ha.2]))

theorem height_pos (ha : a ∈ Ioo 0 π) : 0 < height a :=
  mul_pos (c_pos ha) (by linarith [c_pos ha])

theorem decreasing : StrictAntiOn height (Ioo 0 π) := by
  intro a ha b hb hab
  have h : c b < c a := by
    apply inv_strictAnti₀
      (Real.tan_pos_of_pos_of_lt_pi_div_two (by linarith [ha.1] : 0 < a/2) (by linarith [ha.2]))
    exact Real.strictMonoOn_tan
      ⟨by linarith [ha.1, Real.pi_pos], by linarith [ha.2]⟩
      ⟨by linarith [hb.1, Real.pi_pos], by linarith [hb.2]⟩ (by linarith)
  unfold height
  nlinarith [c_pos hb, c_pos ha]

theorem principal_mem (ht : 0 < t) : principal t ∈ Ioo 0 π := by
  unfold principal
  exact ⟨mul_pos (by norm_num) (Real.arctan_pos.mpr (inv_pos.mpr (root_pos ht))),
    by linarith [Real.arctan_lt_pi_div_two (root t)⁻¹]⟩

@[simp] lemma c_principal (t : ℝ) : c (principal t) = root t := by
  unfold principal c
  rw [mul_div_cancel_left₀ _ (by norm_num : (2 : ℝ) ≠ 0), Real.tan_arctan, inv_inv]

theorem roundtrip (ht : 0 < t) : height (principal t) = t := by
  rw [height, c_principal, root_eq ht]

theorem inverse (ha : a ∈ Ioo 0 π) : principal (height a) = a :=
  decreasing.injOn (principal_mem (height_pos ha)) ha (roundtrip (height_pos ha))

theorem unique_parameter (ht : 0 < t) : ∃! a, a ∈ Ioo 0 π ∧ height a = t :=
  ⟨principal t, ⟨principal_mem ht, roundtrip ht⟩,
    fun _ h => decreasing.injOn h.1 (principal_mem ht) (h.2.trans (roundtrip ht).symm)⟩

theorem periodic (a : ℝ) (k : ℤ) : height (a + 2*π*k) = height a := by
  unfold height c
  rw [show (a + 2*π*k)/2 = a/2 + k*π by ring, Real.tan_add_int_mul_pi]

theorem branches (ht : 0 < t) : height a = t ↔ c a = root t ∨ c a = -1 - root t := by
  have h : height a - t = (c a - root t) * (c a - (-1 - root t)) := by
    unfold height
    nlinarith [root_eq ht]
  rw [← sub_eq_zero, h, mul_eq_zero, sub_eq_zero, sub_eq_zero]

theorem excluded_branch (ht : 0 < t) :
    height (excluded t) = t ∧ c (excluded t) < -1 := by
  have h : c (excluded t) = -1 - root t := by
    unfold c excluded
    rw [show (2*π - 2*Real.arctan (root t + 1)⁻¹)/2 =
      π - Real.arctan (root t + 1)⁻¹ by ring, Real.tan_pi_sub, Real.tan_arctan,
      inv_neg, inv_inv]
    ring
  exact ⟨(branches ht).2 (.inr h), by linarith [root_pos ht]⟩

/-- The complex product evaluated before taking abs in eta_residual. -/
def eta (s : ℂ) := (1 - (2 : ℂ) ^ (1 - s)) * riemannZeta s
def line (t : ℝ) : ℂ := 1/2 + (t : ℂ) * Complex.I
def C (t : ℝ) := (eta (line t)).re
def D (t : ℝ) := -(eta (line t)).im

@[simp] theorem line_re (t : ℝ) : (line t).re = 1/2 := by simp [line]
@[simp] theorem line_im (t : ℝ) : (line t).im = t := by simp [line]

theorem eta_zero_iff {s : ℂ} (hs : s.re < 1) : eta s = 0 ↔ riemannZeta s = 0 := by
  have h : 1 < ‖(2 : ℂ) ^ (1 - s)‖ := by
    have he := Complex.norm_cpow_eq_rpow_re_of_pos (by norm_num : (0 : ℝ) < 2) (1 - s)
    rw [Complex.ofReal_ofNat] at he
    rw [he]
    exact Real.one_lt_rpow (by norm_num) (by simpa using sub_pos.mpr hs)
  have hn : 1 - (2 : ℂ) ^ (1 - s) ≠ 0 := by
    intro hz
    rw [← sub_eq_zero.mp hz, norm_one] at h
    exact lt_irrefl _ h
  simp [eta, mul_eq_zero, hn]

theorem balance (t : ℝ) : C t = 0 ∧ D t = 0 ↔ riemannZeta (line t) = 0 := by
  rw [← eta_zero_iff (s := line t) (by rw [line_re]; norm_num)]
  simp [C, D, Complex.ext_iff]

theorem residual (t : ℝ) : ‖eta (line t)‖ = 0 ↔ riemannZeta (line t) = 0 := by
  rw [norm_eq_zero, eta_zero_iff (by rw [line_re]; norm_num)]

/-- Positive critical-line zeros correspond exactly to balanced principal parameters. -/
theorem zeta_lattice_iff (ht : 0 < t) :
    riemannZeta (line t) = 0 ↔
      ∃! a, a ∈ Ioo 0 π ∧ height a = t ∧ C (height a) = 0 ∧ D (height a) = 0 := by
  constructor
  · intro hz
    refine ⟨principal t, ⟨principal_mem ht, roundtrip ht, ?_⟩, ?_⟩
    · rw [roundtrip ht, balance]
      exact hz
    · exact fun a ha => decreasing.injOn ha.1 (principal_mem ht)
        (ha.2.1.trans (roundtrip ht).symm)
  · rintro ⟨a, ⟨_, ha, hcd⟩, _⟩
    rw [← ha]
    exact (balance _).mp hcd

/-- A reformulation only. The coverage of every nontrivial zero remains open.
The zero-height case is separated because the principal interval is open. -/
theorem rh_iff_coverage : RiemannHypothesis ↔
    ∀ s : ℂ, riemannZeta s = 0 → (¬ ∃ n : ℕ, s = -2 * (n + 1)) → s ≠ 1 →
      s = line 0 ∨ ∃ a ∈ Ioo 0 π, s = line (height a) ∨ s = line (-height a) := by
  constructor
  · intro rh s hz hnt h1
    have he : s = line s.im := by
      apply Complex.ext
      · rw [line_re]; exact rh s hz hnt h1
      · rw [line_im]
    rcases lt_trichotomy s.im 0 with h | h | h
    · have hp := neg_pos.mpr h
      exact Or.inr ⟨_, principal_mem hp, Or.inr (by rw [roundtrip hp, neg_neg]; exact he)⟩
    · exact Or.inl (he.trans (congrArg line h))
    · exact Or.inr ⟨_, principal_mem h, Or.inl (by rw [roundtrip h]; exact he)⟩
  · intro cover s hz hnt h1
    rcases cover s hz hnt h1 with h | ⟨a, _, h | h⟩ <;> rw [h, line_re]

/-- The exact implication behind a scan bracket. The hypotheses require a
continuous real test and an independently established link to zeta. -/
theorem bracket {lo hi : ℝ} {Z : ℝ → ℝ}
    (hp : 0 < lo) (hle : lo ≤ hi) (hc : ContinuousOn Z (Icc lo hi))
    (link : ∀ t ∈ Icc lo hi, Z t = 0 → riemannZeta (line t) = 0)
    (signs : (Z lo ≤ 0 ∧ 0 ≤ Z hi) ∨ (Z hi ≤ 0 ∧ 0 ≤ Z lo)) :
    ∃ a ∈ Ioo 0 π, height a ∈ Icc lo hi ∧ C (height a) = 0 ∧ D (height a) = 0 := by
  have h : (0 : ℝ) ∈ Z '' Icc lo hi := by
    rcases signs with h | h
    · exact intermediate_value_Icc hle hc h
    · exact intermediate_value_Icc' hle hc h
  obtain ⟨t, ht, hz⟩ := h
  have ht0 := lt_of_lt_of_le hp ht.1
  refine ⟨principal t, principal_mem ht0, ?_⟩
  rw [roundtrip ht0, balance]
  exact ⟨ht, link t ht hz⟩

theorem strip_balance {s : ℂ} (hs : s.re < 1) :
    (eta s).re = 0 ∧ -(eta s).im = 0 ↔ riemannZeta s = 0 := by
  rw [← eta_zero_iff hs]
  simp [Complex.ext_iff]

#print axioms zeta_lattice_iff
#print axioms rh_iff_coverage
/-! Section 17.13, equation (17.36), with the range in §17.15. -/
def factor (a x : ℝ) := (Real.tan (a*x))⁻¹
def phi (a x : ℝ) :=
  let A := factor a x
  let B := factor a (1-x)
  A*B + 2*A - √(A*B) - A*(A+1)

lemma angle_bounds (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    a*x ∈ Ioo 0 (π/2) :=
  ⟨mul_pos ha.1 hx.1, lt_of_lt_of_le (mul_lt_of_lt_one_right ha.1 hx.2) ha.2⟩

lemma kernel_algebra {A B : ℝ} (hp : 0 < A) (hab : 1 ≤ A*B) :
    A*B + 2*A - √(A*B) - A*(A+1) = 0 ↔ A = B := by
  have hs := Real.sq_sqrt (show 0 ≤ A*B by linarith)
  have h1 : 1 ≤ √(A*B) := by nlinarith [Real.sqrt_nonneg (A*B)]
  have hf : A*B + 2*A - √(A*B) - A*(A+1) =
      (√(A*B)-A)*(√(A*B)+A-1) := by nlinarith
  rw [hf, mul_eq_zero, or_iff_left (show √(A*B)+A-1 ≠ 0 by linarith), sub_eq_zero]
  constructor
  · intro h
    apply mul_left_cancel₀ hp.ne'
    rw [h, sq] at hs
    exact hs
  · rintro rfl
    exact Real.sqrt_mul_self hp.le

lemma factor_bound (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    1 ≤ factor a x * factor a (1-x) := by
  have h := angle_bounds ha hx
  have g := angle_bounds ha (show 1-x ∈ Ioo (0:ℝ) 1 from
    ⟨by linarith [hx.2], by linarith [hx.1]⟩)
  have hab : 1 ≤ factor a x * factor a (1-x) := by
    have hs := Real.sin_pos_of_pos_of_lt_pi h.1 (by linarith [h.2, Real.pi_pos])
    have ht := Real.sin_pos_of_pos_of_lt_pi g.1 (by linarith [g.2, Real.pi_pos])
    have hc := Real.cos_nonneg_of_mem_Icc
      (show a ∈ Icc (-(π/2)) (π/2) from ⟨by linarith [ha.1, Real.pi_pos], ha.2⟩)
    have sum : a*x + a*(1-x) = a := by ring
    rw [← sum, Real.cos_add] at hc
    unfold factor
    rw [Real.tan_eq_sin_div_cos, Real.tan_eq_sin_div_cos, inv_div, inv_div,
      div_mul_div_comm, le_div_iff₀ (mul_pos hs ht)]
    linarith
  exact hab

theorem midpoint_lock (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    phi a x = 0 ↔ x = 1/2 := by
  have h := angle_bounds ha hx
  have g := angle_bounds ha (show 1-x ∈ Ioo (0:ℝ) 1 from
    ⟨by linarith [hx.2], by linarith [hx.1]⟩)
  have hp : 0 < factor a x := inv_pos.mpr (Real.tan_pos_of_pos_of_lt_pi_div_two h.1 h.2)
  have hab := factor_bound ha hx
  change factor a x * factor a (1-x) + 2*factor a x -
    √(factor a x * factor a (1-x)) - factor a x * (factor a x + 1) = 0 ↔ _
  rw [kernel_algebra hp hab]
  constructor
  · intro he
    unfold factor at he
    have heq := Real.strictMonoOn_tan.injOn
      (show a*x ∈ Ioo (-(π/2)) (π/2) from ⟨by linarith [h.1, Real.pi_pos], h.2⟩)
      (show a*(1-x) ∈ Ioo (-(π/2)) (π/2) from ⟨by linarith [g.1, Real.pi_pos], g.2⟩)
      (inv_injective he)
    have := mul_left_cancel₀ ha.1.ne' heq
    linarith
  · intro he
    rw [show 1-x = x by linarith]

theorem lock_range (ht : 2 ≤ t) : principal t ∈ Ioc 0 (π/2) := by
  have h := principal_mem (show 0 < t by linarith)
  refine ⟨h.1, ?_⟩
  by_contra! hlt
  have hv : height (π/2) = 2 := by
    unfold height c
    rw [show π/2/2 = π/4 by ring, Real.tan_pi_div_four]
    norm_num
  have hd := decreasing (show π/2 ∈ Ioo 0 π from
    ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩) h hlt
  rw [roundtrip (by linarith : 0 < t), hv] at hd
  linarith

/-- The missing implication is equivalent to the desired conclusion in this range. -/
theorem balance_to_lock_iff {s : ℂ} (hx : s.re ∈ Ioo 0 1) (ht : 2 ≤ |s.im|) :
    (((eta s).re = 0 ∧ -(eta s).im = 0) → phi (principal |s.im|) s.re = 0) ↔
    (riemannZeta s = 0 → s.re = 1/2) := by
  rw [strip_balance hx.2, midpoint_lock (lock_range ht) hx]

#print axioms midpoint_lock
#print axioms balance_to_lock_iff
/-! Horizontal well test. The completion is used only inside the strip. -/
def xi (s : ℂ) : ℂ :=
  s * (s - 1) / 2 * (π : ℂ) ^ (-s/2) * Complex.Gamma (s/2) * riemannZeta s

def well (y x : ℝ) := ‖xi ((x : ℂ) + (y : ℂ)*Complex.I)‖ ^ 2

theorem stationary_at_zero {s : ℂ} (hz : riemannZeta s = 0) :
    deriv (well s.im) s.re = 0 := by
  have h : well s.im s.re = 0 := by
    unfold well
    rw [Complex.re_add_im, xi, hz]
    simp
  have hm : IsLocalMin (well s.im) s.re := by
    exact Filter.Eventually.of_forall (fun x => show well s.im s.re ≤ well s.im x by
      rw [h]; exact sq_nonneg _)
  exact hm.deriv_eq_zero

theorem balance_to_lock_of_positive {s : ℂ} (hx : s.re ∈ Ioo 0 1) (ht : 2 ≤ |s.im|)
    (test : s.re ≠ 1/2 → 0 < phi (principal |s.im|) s.re * deriv (well s.im) s.re)
    (hbal : (eta s).re = 0 ∧ -(eta s).im = 0) :
    phi (principal |s.im|) s.re = 0 ∧ s.re = 1/2 := by
  have hz := (strip_balance hx.2).mp hbal
  have he : s.re = 1/2 := by
    by_contra hn
    have h := test hn
    rw [stationary_at_zero hz, mul_zero] at h
    exact lt_irrefl _ h
  exact ⟨(midpoint_lock (lock_range ht) hx).mpr he, he⟩

lemma factor_anti (ha : a ∈ Ioc 0 (π/2)) : StrictAntiOn (factor a) (Ioo 0 1) := by
  intro x hx y hy hxy
  have u := angle_bounds ha hx
  have v := angle_bounds ha hy
  apply inv_strictAnti₀ (Real.tan_pos_of_pos_of_lt_pi_div_two u.1 u.2)
  exact Real.strictMonoOn_tan
    ⟨by linarith [u.1, Real.pi_pos], u.2⟩
    ⟨by linarith [v.1, Real.pi_pos], v.2⟩ (mul_lt_mul_of_pos_left hxy ha.1)

lemma phi_weight (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    ∃ w : ℝ, 0 < w ∧ phi a x = w * (factor a (1-x) - factor a x) := by
  have h := angle_bounds ha hx
  have hp : 0 < factor a x := inv_pos.mpr (Real.tan_pos_of_pos_of_lt_pi_div_two h.1 h.2)
  have hab := factor_bound ha hx
  let A := factor a x
  let B := factor a (1-x)
  let S := √(A*B)
  have hs : S^2 = A*B := Real.sq_sqrt (by change 0 ≤ factor a x * factor a (1-x); linarith)
  have h1 : 1 ≤ S := by
    change 1 ≤ A*B at hab
    have hn : 0 ≤ S := Real.sqrt_nonneg _
    nlinarith
  change 0 < A at hp
  refine ⟨A*(S+A-1)/(S+A), div_pos (mul_pos hp (by linarith)) (by linarith), ?_⟩
  change A*B + 2*A - S - A*(A+1) = _ * (B-A)
  rw [show A*B + 2*A - S - A*(A+1) = (S-A)*(S+A-1) by nlinarith,
    div_mul_eq_mul_div, eq_div_iff (by linarith : S+A ≠ 0)]
  linear_combination (S+A-1)*hs

/-- Multiplication by the kernel is equivalent to testing the outward slope. -/
theorem sign_reduction (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) (d : ℝ) :
    0 < phi a x * d ↔ 0 < (x-1/2)*d := by
  obtain ⟨w, hw, he⟩ := phi_weight ha hx
  have hr : 1-x ∈ Ioo (0:ℝ) 1 := ⟨by linarith [hx.2], by linarith [hx.1]⟩
  rw [he, mul_assoc, mul_pos_iff_of_pos_left hw]
  rcases lt_trichotomy x (1/2) with h | h | h
  · have hq := factor_anti ha hx hr (show x < 1-x by linarith)
    rw [← neg_mul_neg (factor a (1-x) - factor a x) d, ← neg_mul_neg (x-1/2) d,
      mul_pos_iff_of_pos_left (by linarith : 0 < -(factor a (1-x) - factor a x)),
      mul_pos_iff_of_pos_left (by linarith : 0 < -(x-1/2))]
  · rw [show 1-x = x by linarith, sub_self, h, sub_self]
  · have hq := factor_anti ha hr hx (show 1-x < x by linarith)
    rw [mul_pos_iff_of_pos_left (sub_pos.mpr hq), mul_pos_iff_of_pos_left (sub_pos.mpr h)]

#print axioms balance_to_lock_of_positive
#print axioms sign_reduction
/-- Moment estimate after integration by parts. M is the lower moment,
N the next even moment. The cosine bound also suffices for sin(z)/z. -/
lemma moment_positive {M N q L : ℝ} (hm : 0 < M) (hn : 0 ≤ N)
    (hr : 245*N ≤ 61*M) (hq : q ≤ 8) (hl : M - q*N/2 ≤ L) :
    0 < L := by
  nlinarith [mul_le_mul_of_nonneg_right hq hn]

/-- Scalar part of the theta estimate. U,V are the real and imaginary parts,
P,Q their horizontal derivatives. Each entry here is normalized as in the note. -/
theorem theta_scalar_test {u v p q d y : ℝ}
    (hd : d ≠ 0) (hu : 0 < u) (hv : 0 < v) (hp : 0 < p) (hq : 0 < q) :
    0 < d * (2 * (u * (d*p) + (d*y*v) * (y*q))) := by
  rw [show d * (2 * (u * (d*p) + (d*y*v) * (y*q))) =
    2 * d^2 * (u*p + y^2*v*q) by ring]
  exact mul_pos (mul_pos (by norm_num) (sq_pos_of_ne_zero hd))
    (add_pos_of_pos_of_nonneg (mul_pos hu hp)
      (mul_nonneg (mul_nonneg (sq_nonneg y) hv.le) hq.le))

#print axioms moment_positive
#print axioms theta_scalar_test
/-! JMR Theorems 13–14, calibrated to the cotangent phase of Theorem 11.
The calibration is a model choice. No identification with the explicit tail is assumed. -/
def harmonicIntegral (a x : ℝ) : ℝ :=
  ∫ u in (0:ℝ)..(x/2), (2*a)*Real.cos (2*a*u)

theorem harmonic_eval (a x : ℝ) : harmonicIntegral a x = Real.sin (a*x) := by
  have hd : ∀ u : ℝ, HasDerivAt (fun z => Real.sin (2*a*z))
      (2*a*Real.cos (2*a*u)) u := by
    intro u
    simpa only [mul_one, one_mul, mul_comm] using ((hasDerivAt_id' u).const_mul (2*a)).sin
  unfold harmonicIntegral
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => hd u)
    (by exact (continuous_const.mul (Real.continuous_cos.comp
      (continuous_const.mul continuous_id'))).intervalIntegrable _ _)]
  rw [show 2*a*(x/2) = a*x by ring, mul_zero, Real.sin_zero, sub_zero]

def reflectedTest (a x : ℝ) : ℝ :=
  harmonicIntegral a x * Real.cos (a*(1-x)) -
  Real.cos (a*x) * harmonicIntegral a (1-x)

theorem reflected_eval (a x : ℝ) :
    reflectedTest a x = Real.sin (a*(2*x-1)) := by
  rw [reflectedTest, harmonic_eval, harmonic_eval, ← Real.sin_sub]
  congr 1
  ring

theorem reflected_lock (ha : a ∈ Ioo 0 π) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    reflectedTest a x = 0 ↔ x = 1/2 := by
  have h1 : -π < a*(2*x-1) := by nlinarith [ha.1, ha.2, hx.1]
  have h2 : a*(2*x-1) < π := by nlinarith [ha.1, ha.2, hx.2]
  rw [reflected_eval, Real.sin_eq_zero_iff_of_lt_of_lt h1 h2, mul_eq_zero,
    or_iff_right ha.1.ne']
  constructor <;> intro h <;> linarith

def integralRatio (a x : ℝ) := Real.cos (a*x) / harmonicIntegral a x

theorem ratio_eq (a x : ℝ) : integralRatio a x = factor a x := by
  rw [integralRatio, harmonic_eval, factor, Real.tan_eq_sin_div_cos, inv_div]

theorem integral_height (a : ℝ) :
    integralRatio a (1/2) * (integralRatio a (1/2) + 1) = height a := by
  simp only [ratio_eq, factor, height, c, mul_one_div]

theorem integral_coordinates (ht : 0 < t) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    (reflectedTest (principal t) x = 0 ∧
     integralRatio (principal t) x * (integralRatio (principal t) x + 1) = t) ↔
    x = 1/2 := by
  rw [reflected_lock (principal_mem ht) hx]
  exact ⟨fun h => h.1, fun h => ⟨h, by rw [h, integral_height, roundtrip ht]⟩⟩

theorem integral_phi_iff (ha : a ∈ Ioc 0 (π/2)) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    reflectedTest a x = 0 ↔ phi a x = 0 := by
  rw [midpoint_lock ha hx, reflected_lock ⟨ha.1, by linarith [ha.2, Real.pi_pos]⟩ hx]

theorem integral_lattice (ha : 0 < a) (n : ℤ) :
    harmonicIntegral a ((n : ℝ)/(2*a)) = Real.sin ((n : ℝ)/2) := by
  rw [harmonic_eval, show a*((n : ℝ)/(2*a)) = (n : ℝ)/2 by field_simp]

theorem integral_zeta_iff (ht : 0 < t) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    (reflectedTest (principal t) x = 0 ∧
      C (height (principal t)) = 0 ∧ D (height (principal t)) = 0) ↔
    (x = 1/2 ∧ riemannZeta (line t) = 0) := by
  rw [reflected_lock (principal_mem ht) hx, roundtrip ht, balance]

#print axioms integral_coordinates
#print axioms integral_phi_iff
#print axioms integral_lattice
#print axioms integral_zeta_iff
/-- In centered coordinates the determinant is the odd model itself. -/
theorem centered_odd (a u : ℝ) :
    reflectedTest a (1/2 + u) = Real.sin (2*a*u) := by
  rw [reflected_eval, show a*(2*(1/2+u)-1) = 2*a*u by ring]

theorem cancellation_all (a s : ℝ) :
    harmonicIntegral a s - reflectedTest a (1/2+s/2) = 0 := by
  rw [harmonic_eval, centered_odd, show 2*a*(s/2) = a*s by ring, sub_self]

theorem centered_sample (ha : 0 < a) (n : ℤ) :
    reflectedTest a (1/2 + (n : ℝ)/(2*a)) = Real.sin (n : ℝ) := by
  rw [centered_odd, mul_div_cancel₀ _ (show 2*a ≠ 0 by positivity)]

theorem cancellation_without_odd_vanishing (ha : 0 < a) :
    (∀ s : ℝ, harmonicIntegral a s - reflectedTest a (1/2+s/2) = 0) ∧
    ¬ (∀ n : ℤ, reflectedTest a (1/2 + (n : ℝ)/(2*a)) = 0) := by
  refine ⟨cancellation_all a, ?_⟩
  intro h
  have h1 := h 1
  rw [centered_sample ha, Int.cast_one] at h1
  exact (Real.sin_pos_of_pos_of_lt_pi (by norm_num : (0:ℝ) < 1)
    (by linarith [Real.two_le_pi])).ne' h1

#print axioms cancellation_without_odd_vanishing
/-! Section 17.1 in the sense of equation (17.1), with positive vertical sign.
We use a free meridian angle u, then choose u = 2*a*t for the harmonic test. -/
def torusW (r B u : ℝ) := r * Real.exp (B * Real.sin u) * Real.sin u

theorem torus_div_sin (r B : ℝ) {u : ℝ} (hu : Real.sin u ≠ 0) :
    torusW r B u / Real.sin u = r * Real.exp (B * Real.sin u) := by
  exact mul_div_cancel_right₀ _ hu

theorem torus_height_readout {r u : ℝ} (hr : 0 < r) (hu : Real.sin u ≠ 0) (a : ℝ) :
    Real.log ((torusW r (height a) u / Real.sin u) / r) / Real.sin u =
      c a * (c a + 1) := by
  rw [torus_div_sin _ _ hu, mul_div_cancel_left₀ _ hr.ne', Real.log_exp,
    mul_div_cancel_right₀ _ hu]
  rfl

theorem torus_odd_ratio (r B : ℝ) {u : ℝ} (hu : Real.sin u ≠ 0) :
    ((torusW r B u - torusW r B (-u))/2) / Real.sin u =
    r * (Real.exp (B*Real.sin u) + Real.exp (-(B*Real.sin u)))/2 := by
  rw [div_eq_iff hu]
  unfold torusW
  rw [Real.sin_neg, mul_neg B]
  ring

theorem torus_normalized (hr : 0 < b) (a B t : ℝ) :
    torusW b B (2*a*t) / (b * Real.exp (B * Real.sin (2*a*t))) =
    reflectedTest a (1/2+t) := by
  rw [centered_odd, torusW, mul_div_cancel_left₀ _ (mul_pos hr (Real.exp_pos _)).ne']

/-- Theorem 14 H3 if the even part of the same centered remainder is one. -/
def unitEvenCancellation (O : ℝ → ℝ) : Prop :=
  ∀ s ∈ Icc (0:ℝ) 1, (∫ _u in (0:ℝ)..(s/2), (1:ℝ)) - O (s/2) = 0

theorem unit_even_forces_linear {O : ℝ → ℝ} (h : unitEvenCancellation O)
    (ht : t ∈ Icc (0:ℝ) (1/2)) : O t = t := by
  have e := h (2*t) ⟨by linarith [ht.1], by linarith [ht.2]⟩
  rw [intervalIntegral.integral_const, show 2*t/2 = t by ring, sub_zero,
    smul_eq_mul, mul_one, sub_eq_zero] at e
  exact e.symm

/-- Two samples strictly inside the window rule out a constant quotient. -/
theorem unit_even_quotient_gap {O : ℝ → ℝ} (h : unitEvenCancellation O)
    (ha : a ∈ Ioo 0 π) :
    O (1/8) / Real.sin (2*a*(1/8)) < O (1/4) / Real.sin (2*a*(1/4)) := by
  have hp := Real.sin_pos_of_pos_of_lt_pi (show 0 < a/4 by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  have hq := Real.sin_pos_of_pos_of_lt_pi (show 0 < a/2 by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  have hc : Real.cos (a/4) < 1 := by
    nlinarith [Real.sin_sq_add_cos_sq (a/4), sq_pos_of_pos hp]
  rw [unit_even_forces_linear h (by constructor <;> norm_num : (1:ℝ)/8 ∈ Icc 0 (1/2)),
      unit_even_forces_linear h (by constructor <;> norm_num : (1:ℝ)/4 ∈ Icc 0 (1/2)),
      show 2*a*(1/8) = a/4 by ring, show 2*a*(1/4) = a/2 by ring,
      div_lt_div_iff₀ hp hq, show a/2 = 2*(a/4) by ring, Real.sin_two_mul]
  nlinarith [mul_pos hp (sub_pos.mpr hc)]

theorem unit_even_excludes_harmonic {O : ℝ → ℝ} (h : unitEvenCancellation O)
    (ha : a ∈ Ioo 0 π) :
    ¬ ∃ k : ℝ, ∀ t ∈ Ioo (0:ℝ) (1/2), O t = k * Real.sin (2*a*t) := by
  rintro ⟨k, hk⟩
  have e := unit_even_quotient_gap h ha
  have h₁ := Real.sin_pos_of_pos_of_lt_pi (show 0 < 2*a*(1/8) by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  have h₂ := Real.sin_pos_of_pos_of_lt_pi (show 0 < 2*a*(1/4) by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  rw [hk (1/8) (by constructor <;> norm_num), hk (1/4) (by constructor <;> norm_num),
    mul_div_cancel_right₀ _ h₁.ne', mul_div_cancel_right₀ _ h₂.ne'] at e
  exact lt_irrefl _ e

#print axioms torus_height_readout
#print axioms torus_odd_ratio
#print axioms torus_normalized
#print axioms unit_even_quotient_gap
#print axioms unit_even_excludes_harmonic
/-- Extend the recovered logarithmic radius through the zeros of sine. -/
def logRadius (r a t : ℝ) :=
  Real.log ((r * Real.exp (height a * Real.sin (2*a*t))) / r)

theorem log_from_quotient (b : ℝ) (a t : ℝ) (hu : Real.sin (2*a*t) ≠ 0) :
    Real.log ((torusW b (height a) (2*a*t) / Real.sin (2*a*t)) / b) =
      logRadius b a t := by
  rw [torus_div_sin _ _ hu, logRadius]

theorem log_harmonic (hr : 0 < b) (a t : ℝ) :
    logRadius b a t = height a * Real.sin (2*a*t) := by
  rw [logRadius, mul_div_cancel_left₀ _ hr.ne', Real.log_exp]

theorem log_cancellation (hr : 0 < b) (a s : ℝ) :
    (∫ u in (0:ℝ)..(s/2), height a * ((2*a) * Real.cos (2*a*u))) -
      logRadius b a (s/2) = 0 := by
  rw [intervalIntegral.integral_const_mul, log_harmonic hr]
  change height a * harmonicIntegral a s - _ = 0
  rw [harmonic_eval, show 2*a*(s/2) = a*s by ring, sub_self]

theorem log_lock (hr : 0 < b) (ha : a ∈ Ioo 0 π) {x : ℝ} (hx : x ∈ Ioo 0 1) :
    logRadius b a (x-1/2) = 0 ↔ x = 1/2 := by
  rw [log_harmonic hr, mul_eq_zero, or_iff_right (height_pos ha).ne',
    ← centered_odd, show (1:ℝ)/2+(x-1/2) = x by ring, reflected_lock ha hx]

#print axioms log_from_quotient
#print axioms log_cancellation
#print axioms log_lock
/-! Samples at nkπ. The integer product counts half turns. -/
def cycleTime (a : ℝ) (n k : ℤ) := ((n*k : ℤ) : ℝ) * π / (2*a)

theorem cycle_phase (ha : 0 < a) (n k : ℤ) :
    2*a*cycleTime a n k = ((n*k : ℤ) : ℝ)*π :=
  mul_div_cancel₀ _ (by positivity : 2*a ≠ 0)

theorem cycle_node (ha : 0 < a) (hr : 0 < b) (n k : ℤ) :
    torusW b (height a) (2*a*cycleTime a n k) = 0 ∧
    b * Real.exp (height a * Real.sin (2*a*cycleTime a n k)) = b ∧
    logRadius b a (cycleTime a n k) = 0 := by
  rw [log_harmonic hr, torusW, cycle_phase ha, Real.sin_int_mul_pi]
  simp

theorem cycle_return_iff (ha : 0 < a) (n k : ℤ) :
    Real.cos (2*a*cycleTime a n k) = 1 ↔ Even (n*k) := by
  rw [cycle_phase ha, Real.cos_eq_one_iff, even_iff_two_dvd]
  constructor
  · rintro ⟨j, hj⟩
    refine ⟨j, ?_⟩
    have he : ((n*k : ℤ) : ℝ) = 2*(j : ℝ) := by
      apply mul_right_cancel₀ Real.pi_pos.ne'
      rw [← hj]
      ring
    exact_mod_cast he
  · rintro ⟨j, hj⟩
    refine ⟨j, ?_⟩
    rw [hj]
    push_cast
    ring

theorem even_cycle_exists (ha : 0 < a) {k : ℤ} (hk : 0 < k) :
    ∃ t : ℝ, 0 < t ∧ 2*a*t = 2*k*π ∧
      Real.sin (2*a*t) = 0 ∧ Real.cos (2*a*t) = 1 := by
  refine ⟨cycleTime a 2 k, ?_, ?_, ?_, ?_⟩
  · unfold cycleTime
    positivity
  · rw [cycle_phase ha]
    push_cast
    ring
  · rw [cycle_phase ha, Real.sin_int_mul_pi]
  · exact (cycle_return_iff ha 2 k).mpr (even_iff_two_dvd.mpr ⟨k, rfl⟩)

/-- The integral vanishes at both half and full returns. -/
theorem cycle_integral (ha : 0 < a) (n k : ℤ) :
    (∫ u in (0:ℝ)..(cycleTime a n k), height a * ((2*a)*Real.cos (2*a*u))) = 0 := by
  have h := log_cancellation (show (0:ℝ) < 1 by norm_num) a (2*cycleTime a n k)
  rw [show 2*cycleTime a n k/2 = cycleTime a n k by ring,
      (cycle_node ha (show (0:ℝ) < 1 by norm_num) n k).2.2, sub_zero] at h
  exact h

#print axioms cycle_node
#print axioms cycle_return_iff
#print axioms even_cycle_exists
#print axioms cycle_integral
/-! Centered changes of scale and the two frequency conventions. -/
def centeredScale (r x : ℝ) := 1/2 + r*(x-1/2)

theorem scale_reflection (r x : ℝ) :
    centeredScale r (1-x) = 1-centeredScale r x := by
  unfold centeredScale
  ring

theorem scale_order {r : ℝ} (hr : 0 < r) : StrictMono (centeredScale r) := by
  intro x y h
  unfold centeredScale
  nlinarith [mul_pos hr (sub_pos.mpr h)]

theorem scale_midpoint {r : ℝ} (hr : r ≠ 0) (x : ℝ) :
    centeredScale r x = 1/2 ↔ x = 1/2 := by
  rw [centeredScale, add_eq_left, mul_eq_zero, or_iff_right hr, sub_eq_zero]

theorem scale_lattice (a : ℝ) (n k : ℤ) :
    centeredScale ((k : ℝ)*π) (1/2 + (n : ℝ)/(2*a)) =
      1/2 + cycleTime a n k := by
  unfold centeredScale cycleTime
  push_cast
  ring

/-- Rescale both the harmonic phase and the integration variable. -/
theorem scale_integral {r : ℝ} (hr : r ≠ 0) (a s : ℝ) :
    harmonicIntegral (a/r) (r*s) = harmonicIntegral a s := by
  rw [harmonic_eval, harmonic_eval, ← mul_assoc, div_mul_cancel₀ _ hr]

theorem scale_phase {r : ℝ} (hr : r ≠ 0) (a x : ℝ) :
    a/r * (2*centeredScale r x-1) = a*(2*x-1) := by
  rw [show 2*centeredScale r x-1 = r*(2*x-1) by unfold centeredScale; ring,
    ← mul_assoc, div_mul_cancel₀ _ hr]

theorem scale_reflected {r : ℝ} (hr : r ≠ 0) (a x : ℝ) :
    reflectedTest (a/r) (centeredScale r x) = reflectedTest a x := by
  rw [reflected_eval, reflected_eval, scale_phase hr]

/-- Only the harmonic parameter changes. The spectral height still uses principal t. -/
theorem scaled_zeta_iff {r x : ℝ} (hr : r ≠ 0) (ht : 0 < t) (hx : x ∈ Ioo 0 1) :
    (reflectedTest (principal t/r) (centeredScale r x) = 0 ∧
      C (height (principal t)) = 0 ∧ D (height (principal t)) = 0) ↔
    (centeredScale r x = 1/2 ∧ riemannZeta (line t) = 0) := by
  rw [scale_reflected hr, scale_midpoint hr, integral_zeta_iff ht hx]

/-- Evaluate both frequencies on the very same scaled grid. -/
theorem scaled_sample_pair (ha : 0 < a) (n k : ℤ) (hk : k ≠ 0) :
    reflectedTest (a/((k : ℝ)*π)) (1/2 + cycleTime a n k) = Real.sin (n : ℝ) ∧
    reflectedTest a (1/2 + cycleTime a n k) = 0 := by
  have hr : (k : ℝ)*π ≠ 0 := mul_ne_zero (by exact_mod_cast hk) Real.pi_pos.ne'
  constructor
  · rw [← scale_lattice, scale_reflected hr, centered_sample ha]
  · rw [centered_odd, cycle_phase ha, Real.sin_int_mul_pi]

theorem scaled_full_return (ha : 0 < a) (n k : ℤ) :
    Real.cos (a*(2*centeredScale ((k : ℝ)*π) (1/2+(n : ℝ)/(2*a))-1)) = 1 ↔
      Even (n*k) := by
  rw [scale_lattice, show a*(2*(1/2+cycleTime a n k)-1) = 2*a*cycleTime a n k by ring,
    cycle_return_iff ha]

#print axioms scale_reflection
#print axioms scale_order
#print axioms scale_integral
#print axioms scaled_zeta_iff
#print axioms scaled_sample_pair
#print axioms scaled_full_return
/-! Theorem 5 (4.8)–(4.9). Use HasSum for the cosine series so that
a divergent series is never silently interpreted as zero. -/
def oddAtHalf (f : ℝ → ℝ) (u : ℝ) :=
  (f (1/2+u) - f (1/2-u))/2

def poleMode (a p q d x : ℝ) :=
  d + p * Real.cos (a*x) + q * Real.sin (a*x)

def T5Shape (a p q d : ℝ) (coeff : ℕ → ℝ) (tail rem : ℝ → ℝ) : Prop :=
  ∀ x : ℝ, HasSum (fun m : ℕ => coeff m * Real.cos (2*(m:ℝ)*a*x))
    (rem x - poleMode a p q d x - tail x)

theorem cycle_cosine_pair (ha : 0 < a) (n k : ℤ) (m : ℕ) :
    Real.cos (2*(m:ℝ)*a*(1/2+cycleTime a n k)) =
    Real.cos (2*(m:ℝ)*a*(1/2-cycleTime a n k)) := by
  have he : 2*(m:ℝ)*a*(1/2+cycleTime a n k) =
      2*(m:ℝ)*a*(1/2-cycleTime a n k) + (((m:ℤ)*(n*k) : ℤ) : ℝ)*(2*π) := by
    rw [Int.cast_mul, Int.cast_natCast]
    linear_combination 2*(m:ℝ) * cycle_phase ha n k
  rw [he, Real.cos_add_int_mul_two_pi]

theorem pole_projection (a p q d u : ℝ) :
    oddAtHalf (poleMode a p q d) u =
    (q*Real.cos (a/2) - p*Real.sin (a/2))*Real.sin (a*u) := by
  unfold oddAtHalf poleMode
  rw [show a*(1/2+u) = a/2+a*u by ring, show a*(1/2-u) = a/2-a*u by ring,
    Real.cos_add, Real.cos_sub, Real.sin_add, Real.sin_sub]
  ring

variable {p q d : ℝ} {coeff : ℕ → ℝ} {tail rem : ℝ → ℝ}

theorem t5_cycle_projection (ha : 0 < a) (h : T5Shape a p q d coeff tail rem)
    (n k : ℤ) :
    oddAtHalf rem (cycleTime a n k) = oddAtHalf tail (cycleTime a n k) +
      (q*Real.cos (a/2)-p*Real.sin (a/2))*Real.sin (a*cycleTime a n k) := by
  have hp := h (1/2+cycleTime a n k)
  simp_rw [cycle_cosine_pair ha n k] at hp
  have he := hp.unique (h (1/2-cycleTime a n k))
  rw [← pole_projection a p q d]
  unfold oddAtHalf
  linarith

theorem t5_full_return (ha : 0 < a) (h : T5Shape a p q d coeff tail rem)
    (n k : ℤ) (hev : Even (n*k)) :
    oddAtHalf rem (cycleTime a n k) = oddAtHalf tail (cycleTime a n k) := by
  obtain ⟨j, hj⟩ := even_iff_two_dvd.mp hev
  have he := cycle_phase ha n k
  rw [hj] at he
  push_cast at he
  rw [t5_cycle_projection ha h, show a*cycleTime a n k = (j:ℝ)*π by linarith,
    Real.sin_int_mul_pi, mul_zero, add_zero]

theorem t5_scaled_iff (ha : 0 < a) (h : T5Shape a p q d coeff tail rem)
    (n k : ℤ) (hev : Even (n*k)) :
    let X := centeredScale ((k:ℝ)*π) (1/2 + (n:ℝ)/(2*a))
    rem X = rem (1-X) ↔ tail X = tail (1-X) := by
  dsimp only
  rw [scale_lattice, show 1-(1/2+cycleTime a n k) = 1/2-cycleTime a n k by ring]
  have he := t5_full_return ha h n k hev
  unfold oddAtHalf at he
  constructor <;> intro e <;> linarith

theorem t5_origin_even_iff (ha : 0 < a) (h : T5Shape a p q d coeff tail rem)
    (he : ∀ x, tail (-x) = tail x) (n k : ℤ) (hev : Even (n*k)) :
    oddAtHalf rem (cycleTime a n k) = 0 ↔
    tail (cycleTime a n k + 1/2) = tail (cycleTime a n k - 1/2) := by
  rw [t5_full_return ha h n k hev, oddAtHalf,
    show 1/2-cycleTime a n k = -(cycleTime a n k - 1/2) by ring, he,
    add_comm (1/2:ℝ)]
  constructor <;> intro e <;> linarith

theorem even_tail_obstruction (u : ℝ) :
    (∀ x : ℝ, (-x)^2 = x^2) ∧ oddAtHalf (fun x => x^2) u = u := by
  constructor
  · intro x; ring
  · unfold oddAtHalf; ring

#print axioms t5_cycle_projection
#print axioms t5_full_return
#print axioms t5_scaled_iff
#print axioms t5_origin_even_iff
#print axioms even_tail_obstruction
/-! The k-sum paper, §§5.3 and 6.1, with real residue S. -/
open scoped ComplexConjugate

theorem ksum_forced_kernel {z K : ℂ} {S : ℝ}
    (osc : Complex.exp (-z) = (S : ℂ))
    (cancel : (S : ℂ) + K * Complex.exp z = 0) :
    S ≠ 0 ∧ K = -(S : ℂ)^2 := by
  have hs : S ≠ 0 := by
    intro he
    apply Complex.exp_ne_zero (-z)
    rw [osc, he, Complex.ofReal_zero]
  have h := congrArg (fun w : ℂ => w * Complex.exp (-z)) cancel
  dsimp at h
  rw [add_mul, mul_assoc, ← Complex.exp_add, add_neg_cancel, Complex.exp_zero,
    mul_one, zero_mul, osc] at h
  exact ⟨hs, by linear_combination h⟩

def cotPair (a : ℝ) (s : ℂ) :=
  (Complex.tan ((a:ℂ)*s))⁻¹ * (Complex.tan ((a:ℂ)*(1-s)))⁻¹

theorem cotPair_line (a y : ℝ) :
    cotPair a (line y) = (Complex.normSq ((Complex.tan ((a:ℂ)*line y))⁻¹) : ℂ) := by
  have he : 1-line y = conj (line y) := by
    apply Complex.ext <;> simp
    norm_num
  unfold cotPair
  rw [he, show (a:ℂ)*conj (line y) = conj ((a:ℂ)*line y) by simp,
    Complex.tan_conj, ← map_inv₀, Complex.mul_conj]

theorem ksum_incompatible (a y : ℝ) (z : ℂ) (S : ℝ)
    (osc : Complex.exp (-z) = (S : ℂ)) :
    (S : ℂ) + cotPair a (line y) * Complex.exp z ≠ 0 := by
  intro hc
  obtain ⟨hs, hk⟩ := ksum_forced_kernel osc hc
  rw [cotPair_line] at hk
  have h : Complex.normSq ((Complex.tan ((a:ℂ)*line y))⁻¹) = -S^2 := by
    exact_mod_cast hk
  linarith [Complex.normSq_nonneg ((Complex.tan ((a:ℂ)*line y))⁻¹), sq_pos_of_ne_zero hs]

def ksumWave (y x : ℝ) := Complex.exp (-(line y * (x:ℂ)))

theorem ksum_modulus (y x : ℝ) : ‖ksumWave y x‖ = Real.exp (-x/2) := by
  rw [ksumWave, Complex.norm_exp]
  congr 1
  simp
  ring

theorem ksum_pair_iff (y u : ℝ) :
    ksumWave y (1/2+u) = ksumWave y (1/2-u) ↔ u = 0 := by
  constructor
  · intro h
    have e := congrArg (fun z : ℂ => ‖z‖) h
    dsimp at e
    rw [ksum_modulus, ksum_modulus, Real.exp_injective.eq_iff] at e
    linarith
  · intro h; simp [h]

#print axioms ksum_forced_kernel
#print axioms cotPair_line
#print axioms ksum_incompatible
#print axioms ksum_pair_iff
/-! The same half-angle in Theorem 11, the integral and Theorem 5. -/
theorem half_angle_integral (a : ℝ) :
    harmonicIntegral (a/2) 1 = harmonicIntegral a (1/2) ∧
    integralRatio (a/2) 1 = c a := by
  constructor
  · rw [harmonic_eval, harmonic_eval, mul_one, mul_one_div]
  · rw [ratio_eq, factor, mul_one, c]

theorem half_angle_coeff (ha : a ∈ Ioo 0 π) (p q : ℝ) :
    q*Real.cos (a/2) - p*Real.sin (a/2) = 0 ↔ p = q*c a := by
  have hs := Real.sin_pos_of_pos_of_lt_pi (show 0 < a/2 by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  rw [c, Real.tan_eq_sin_div_cos, inv_div, ← mul_div_assoc,
      eq_div_iff hs.ne', sub_eq_zero, eq_comm]

/-- The first half-turn detects the coefficient that full turns cannot see. -/
theorem t5_every_node_iff (ha : a ∈ Ioo 0 π) (h : T5Shape a p q d coeff tail rem) :
    (∀ n k : ℤ, oddAtHalf rem (cycleTime a n k) = oddAtHalf tail (cycleTime a n k)) ↔
      p = q*c a := by
  rw [← half_angle_coeff ha]
  constructor
  · intro hall
    have he := hall 1 1
    have hp := cycle_phase ha.1 1 1
    norm_num at hp
    rw [t5_cycle_projection ha.1 h, show a*cycleTime a 1 1 = π/2 by linarith,
      Real.sin_pi_div_two, mul_one] at he
    linarith
  · intro he n k
    rw [t5_cycle_projection ha.1 h, he, zero_mul, add_zero]

theorem half_angle_height_iff (ha : a ∈ Ioo 0 π) (hq : q ≠ 0) :
    p = q*c a ↔ 0 < p/q ∧ (p/q)*(p/q+1) = height a := by
  constructor
  · intro he
    rw [he, mul_div_cancel_left₀ _ hq, height]
    exact ⟨c_pos ha, rfl⟩
  · rintro ⟨hp, he⟩
    unfold height at he
    have hf : (p/q - c a)*(p/q + c a + 1) = 0 := by nlinarith
    have hz := (mul_eq_zero.mp hf).resolve_right
      (show p/q + c a + 1 ≠ 0 by linarith [c_pos ha])
    rw [mul_comm q, ← div_eq_iff hq]
    exact sub_eq_zero.mp hz

theorem t5_height_test (ht : 0 < t) (hq : q ≠ 0)
    (h : T5Shape (principal t) p q d coeff tail rem) :
    (∀ n k : ℤ, oddAtHalf rem (cycleTime (principal t) n k) =
      oddAtHalf tail (cycleTime (principal t) n k)) ↔
    0 < p/q ∧ (p/q)*(p/q+1) = t := by
  rw [t5_every_node_iff (principal_mem ht) h, half_angle_height_iff (principal_mem ht) hq,
    roundtrip ht]

/-- Halving the common exponent in both k-sum equations leaves the sign constraint. -/
theorem half_ksum (a y : ℝ) (z : ℂ) (S : ℝ)
    (osc : Complex.exp (-(z/2)) = (S : ℂ)) :
    (S : ℂ) + cotPair a (line y) * Complex.exp (z/2) ≠ 0 :=
  ksum_incompatible a y (z/2) S osc

#print axioms half_angle_integral
#print axioms half_angle_coeff
#print axioms t5_every_node_iff
#print axioms t5_height_test
#print axioms half_ksum
/-! Positive normalized coefficients and the centered odd residue. -/
theorem normalized_unique (ha : a ∈ Ioo 0 π) (hunit : p^2+q^2=1) (hq : 0 < q) :
    p = q*c a ↔ p = Real.cos (a/2) ∧ q = Real.sin (a/2) := by
  rw [← half_angle_coeff ha]
  constructor
  · intro h
    have hs := Real.sin_pos_of_pos_of_lt_pi (show 0 < a/2 by linarith [ha.1])
      (by linarith [ha.2, Real.pi_pos])
    have he : q^2 = Real.sin (a/2)^2 := by
      linear_combination (q*Real.cos (a/2)+p*Real.sin (a/2))*h +
        Real.sin (a/2)^2*hunit - q^2*Real.sin_sq_add_cos_sq (a/2)
    have eq : q = Real.sin (a/2) := by nlinarith
    rw [eq] at h
    exact ⟨mul_right_cancel₀ hs.ne' (by linarith : p*Real.sin (a/2) =
      Real.cos (a/2)*Real.sin (a/2)), eq⟩
  · rintro ⟨rfl,rfl⟩; ring

theorem normalized_height (ha : a ∈ Ioo 0 π) (hunit : p^2+q^2=1)
    (hp : 0 < p) (hq : 0 < q) :
    (p/q)*(p/q+1) = height a ↔ p = Real.cos (a/2) ∧ q = Real.sin (a/2) := by
  rw [← normalized_unique ha hunit hq, half_angle_height_iff ha hq.ne',
    and_iff_right (div_pos hp hq)]

theorem balanced_cosine (a x : ℝ) :
    poleMode a (Real.cos (a/2)) (Real.sin (a/2)) 0 x =
    Real.cos (a*(x-1/2)) := by
  rw [poleMode, show a*(x-1/2) = a*x-a/2 by ring, Real.cos_sub]
  ring

theorem normalized_midpoint_iff (a : ℝ) (hunit : p^2+q^2=1) :
    poleMode a p q 0 (1/2) = 1 ↔ p = Real.cos (a/2) ∧ q = Real.sin (a/2) := by
  rw [poleMode, zero_add, mul_one_div]
  constructor
  · intro h
    have he : (p-Real.cos (a/2))^2 + (q-Real.sin (a/2))^2 = 0 := by
      nlinarith [Real.sin_sq_add_cos_sq (a/2)]
    constructor <;> nlinarith [sq_nonneg (p-Real.cos (a/2)),sq_nonneg (q-Real.sin (a/2))]
  · rintro ⟨rfl,rfl⟩
    nlinarith [Real.sin_sq_add_cos_sq (a/2)]

theorem angular_odd (a e u : ℝ) :
    oddAtHalf (poleMode a (Real.cos (a/2+e)) (Real.sin (a/2+e)) d) u =
      Real.sin e * Real.sin (a*u) := by
  rw [pole_projection, ← Real.sin_sub, add_sub_cancel_left]

theorem normalized_t5 (ha : a ∈ Ioo 0 π) (hunit : p^2+q^2=1) (hq : 0 < q)
    (h : T5Shape a p q d coeff tail rem) :
    (∀ n k : ℤ, oddAtHalf rem (cycleTime a n k) = oddAtHalf tail (cycleTime a n k)) ↔
    p = Real.cos (a/2) ∧ q = Real.sin (a/2) := by
  rw [t5_every_node_iff ha h, normalized_unique ha hunit hq]

/-- A cosine can move into an origin-even tail without changing the same remainder. -/
theorem t5_shift (h : T5Shape a p q d coeff tail rem) (he : ∀ x, tail (-x) = tail x)
    (b : ℝ) :
    let R := fun x => tail x + (p-b)*Real.cos (a*x)
    T5Shape a b q d coeff R rem ∧ (∀ x, R (-x) = R x) := by
  dsimp only
  constructor
  · intro x
    rw [show rem x - poleMode a b q d x - (tail x + (p-b)*Real.cos (a*x)) =
      rem x - poleMode a p q d x - tail x by unfold poleMode; ring]
    exact h x
  · intro x
    rw [he, mul_neg, Real.cos_neg]

/-! The entire xi with removable singularities filled, using mathlib's Λ₀.
The earlier product xi is used only inside the strip. -/
def entireXi (s : ℂ) := (1 + s*(s-1)*completedRiemannZeta₀ s)/2

theorem entireXi_agrees {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) :
    entireXi s = s*(s-1)/2 * completedRiemannZeta s := by
  rw [entireXi, completedRiemannZeta_eq]
  have hn : 1-s ≠ 0 := sub_ne_zero.mpr h1.symm
  field_simp
  ring

theorem entireXi_diff : Differentiable ℂ entireXi := by
  have h := differentiable_completedZeta₀
  unfold entireXi
  fun_prop

theorem xi_endpoint_regular {s : ℂ} (hs : s = 0 ∨ s = 1) :
    entireXi s = 1/2 ∧ AnalyticAt ℂ (fun z => deriv entireXi z / entireXi z) s := by
  have hv : entireXi s = 1/2 := by rcases hs with rfl | rfl <;> simp [entireXi]
  have ha := entireXi_diff.analyticAt s
  exact ⟨hv, ha.deriv.div ha (by rw [hv]; norm_num)⟩

theorem endpoint_integrand_regular {s : ℂ} (hs : s = 0 ∨ s = 1)
    {K : ℂ → ℂ} (hK : AnalyticAt ℂ K s) (x : ℂ) :
    AnalyticAt ℂ (fun z => K z * (deriv entireXi z / entireXi z) *
      Complex.exp (Complex.I*z*x)) s := by
  have hf : Differentiable ℂ (fun z : ℂ => Complex.exp (Complex.I*z*x)) :=
    by fun_prop
  exact (hK.mul (xi_endpoint_regular hs).2).mul (hf.analyticAt s)

#print axioms normalized_height
#print axioms balanced_cosine
#print axioms normalized_midpoint_iff
#print axioms angular_odd
#print axioms normalized_t5
#print axioms t5_shift
#print axioms entireXi_agrees
#print axioms xi_endpoint_regular
#print axioms endpoint_integrand_regular
/-- A constant plus one positive-frequency exponential cannot represent
a real sine mode on the whole real line unless its coefficient is zero. -/
theorem single_wave_forces_zero_sine (ha : 0 < a) (A B : ℂ)
    (h : ∀ x : ℝ, A + B * Complex.exp ((x:ℂ)*Complex.I) = (poleMode a p q d x : ℂ)) :
    q = 0 := by
  have hi (x : ℝ) : (A + B * Complex.exp ((x:ℂ)*Complex.I)).im = 0 := by
    rw [h, Complex.ofReal_im]
  have hz := hi 0
  have hp := hi π
  have hh := hi (π/2)
  rw [Complex.ofReal_zero, zero_mul, Complex.exp_zero, mul_one, Complex.add_im] at hz
  rw [Complex.exp_pi_mul_I, mul_neg_one, Complex.add_im, Complex.neg_im] at hp
  rw [Complex.ofReal_div, Complex.ofReal_ofNat, Complex.exp_pi_div_two_mul_I,
    Complex.add_im, Complex.mul_I_im] at hh
  have hb : B = 0 := by
    apply Complex.ext
    · rw [Complex.zero_re]; linarith
    · rw [Complex.zero_im]; linarith
  have he : poleMode a p q d (π/2/a) = poleMode a p q d (-(π/2/a)) := by
    apply Complex.ofReal_injective
    rw [← h, ← h, hb, zero_mul, zero_mul]
  unfold poleMode at he
  rw [mul_neg, mul_div_cancel₀ _ ha.ne', Real.cos_neg, Real.sin_neg, Real.sin_pi_div_two] at he
  linarith

#print axioms single_wave_forces_zero_sine
/-! Residues at 0 and 1 for the bare reflected cotangent product.
We specify the Laurent coefficient by its punctured limit, including
the case of a removable singularity with zero coefficient. -/
open Filter Topology

def ResidueLimit (f : ℂ → ℂ) (w r : ℂ) : Prop :=
  Tendsto (fun z => (z-w)*f z) (𝓝[≠] w) (𝓝 r)

lemma quotient_limit {f g : ℂ → ℂ} {w v : ℂ} (hf : ContinuousAt f w)
    (hg : HasDerivAt g v w) (hz : g w = 0) (hv : v ≠ 0) :
    ResidueLimit (fun z => f z / g z) w (f w / v) := by
  have h := hasDerivAt_iff_tendsto_slope.mp hg
  rw [slope_fun_def_field, hz] at h
  have he := (hf.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto.div h hv
  unfold ResidueLimit
  apply he.congr'
  exact Filter.Eventually.of_forall (fun z => by
    change f z / ((g z - 0) / (z-w)) = (z-w)*(f z/g z)
    rw [sub_zero, div_div_eq_mul_div, mul_comm (f z), mul_div_assoc])

lemma ResidueLimit.times {f g : ℂ → ℂ} {w r : ℂ} (h : ResidueLimit f w r)
    (hg : ContinuousAt g w) : ResidueLimit (fun z => f z*g z) w (r*g w) := by
  unfold ResidueLimit at *
  simp only [← mul_assoc]
  exact h.mul hg.continuousWithinAt.tendsto

def endpointWeight (a : ℝ) : ℂ := Complex.cos a / ((a:ℂ)*Complex.sin a)
def cotNumer (a : ℝ) (z : ℂ) := Complex.cos (a*z) * Complex.cos (a*(1-z))
def cotDenom (a : ℝ) (z : ℂ) := Complex.sin (a*z) * Complex.sin (a*(1-z))

lemma cot_quot (a : ℝ) : cotPair a = fun z => cotNumer a z / cotDenom a z := by
  funext z
  simp only [cotPair, Complex.tan_eq_sin_div_cos, inv_div, div_mul_div_comm, cotNumer, cotDenom]

lemma denom_slope (a : ℝ) (z : ℂ) :
    HasDerivAt (cotDenom a)
    (Complex.cos (a*z) * a * Complex.sin (a*(1-z)) +
      Complex.sin (a*z) * (Complex.cos (a*(1-z)) * (-(a:ℂ)))) z := by
  have h := (((hasDerivAt_id' z).const_mul (a:ℂ)).csin).mul
    ((((hasDerivAt_id' z).const_sub (1:ℂ)).const_mul (a:ℂ)).csin)
  unfold cotDenom
  convert h using 1
  simp

theorem bare_residues (ha : a ∈ Ioo 0 π) :
    ResidueLimit (cotPair a) 0 (endpointWeight a) ∧
    ResidueLimit (cotPair a) 1 (-endpointWeight a) := by
  have hn : (a:ℂ)*Complex.sin a ≠ 0 := by
    rw [← Complex.ofReal_sin]
    exact mul_ne_zero (Complex.ofReal_ne_zero.mpr ha.1.ne')
      (Complex.ofReal_ne_zero.mpr (Real.sin_pos_of_pos_of_lt_pi ha.1 ha.2).ne')
  have hc : Continuous (cotNumer a) := by unfold cotNumer; fun_prop
  have h0 : HasDerivAt (cotDenom a) ((a:ℂ)*Complex.sin a) 0 := by
    simpa using denom_slope a 0
  have h1 : HasDerivAt (cotDenom a) (-((a:ℂ)*Complex.sin a)) 1 := by
    simpa [mul_comm] using denom_slope a 1
  rw [cot_quot]
  constructor
  · simpa [cotNumer, endpointWeight] using quotient_limit (hc.continuousAt) h0
      (by simp [cotDenom]) hn
  · simpa [cotNumer, endpointWeight, div_neg] using quotient_limit (hc.continuousAt) h1
      (by simp [cotDenom]) (neg_ne_zero.mpr hn)

def xiSlope (z : ℂ) := deriv entireXi z / entireXi z

theorem xiSlope_opposite : xiSlope 1 = -xiSlope 0 := by
  have hf : (fun z : ℂ => entireXi (1-z)) = entireXi := by
    funext z
    rw [entireXi, completedRiemannZeta₀_one_sub, entireXi]
    ring
  have hd := ((entireXi_diff (1-(0:ℂ))).hasDerivAt).comp (0:ℂ)
    ((hasDerivAt_id' (0:ℂ)).const_sub 1)
  change HasDerivAt (fun z => entireXi (1-z)) _ _ at hd
  rw [hf] at hd
  have he := hd.deriv
  simp at he
  rw [xiSlope, xiSlope, (xi_endpoint_regular (.inr rfl)).1,
    (xi_endpoint_regular (.inl rfl)).1, he]
  ring

def commonWeight (a : ℝ) := endpointWeight a * xiSlope 0
def contourWave (a : ℝ) (x z : ℂ) :=
  cotPair a z * xiSlope z * Complex.exp (Complex.I*z*x)

theorem contour_residues (ha : a ∈ Ioo 0 π) (x : ℂ) :
    ResidueLimit (contourWave a x) 0 (commonWeight a) ∧
    ResidueLimit (contourWave a x) 1 (commonWeight a * Complex.exp (Complex.I*x)) := by
  have h0 : ContinuousAt xiSlope 0 := (xi_endpoint_regular (.inl rfl)).2.continuousAt
  have h1 : ContinuousAt xiSlope 1 := (xi_endpoint_regular (.inr rfl)).2.continuousAt
  have hw : Continuous (fun z : ℂ => Complex.exp (Complex.I*z*x)) := by fun_prop
  constructor
  · simpa [commonWeight, contourWave] using
      (((bare_residues ha).1.times h0).times hw.continuousAt)
  · simpa [commonWeight, contourWave, xiSlope_opposite] using
      (((bare_residues ha).2.times h1).times hw.continuousAt)

/-- Euler reflection gives the squared product, away from integer arguments. -/
theorem gamma_cot_link (z : ℂ) (hs : Complex.sin (π*z) ≠ 0) :
    cotPair π z = 1 - (Complex.Gamma z * Complex.Gamma (1-z) / π)^2 := by
  have hp : (π:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr Real.pi_pos.ne'
  rw [Complex.Gamma_mul_Gamma_one_sub, cotPair,
    show (π:ℂ)*(1-z) = π-π*z by ring, Complex.tan_pi_sub, inv_neg,
    Complex.tan_eq_sin_div_cos, inv_div]
  field_simp
  linear_combination -(Complex.sin_sq_add_cos_sq (π*z))

#print axioms bare_residues
#print axioms xiSlope_opposite
#print axioms contour_residues
#print axioms gamma_cot_link
/-- Sum from the two endpoints only, evaluated at the rescaled argument ax. -/
def endpointSum (a x : ℝ) :=
  commonWeight a + commonWeight a * Complex.exp (Complex.I * ((a*x : ℝ) : ℂ))

def realMode (a x : ℝ) := (endpointSum a x / commonWeight a - 1).re

lemma realMode_eq (hw : commonWeight a ≠ 0) (x : ℝ) :
    realMode a x = Real.cos (a*x) := by
  unfold realMode endpointSum
  rw [add_div, div_self hw, mul_div_cancel_left₀ _ hw,
    add_sub_cancel_left, mul_comm Complex.I, Complex.exp_ofReal_mul_I_re]

def projectedMode (a x : ℝ) :=
  (realMode a x + realMode a (1-x)) / (2*Real.cos (a/2))

theorem projected_balance (ha : a ∈ Ioo 0 π) (hw : commonWeight a ≠ 0) (x : ℝ) :
    projectedMode a x = poleMode a (Real.cos (a/2)) (Real.sin (a/2)) 0 x := by
  have hc : 0 < Real.cos (a/2) := Real.cos_pos_of_mem_Ioo
    ⟨by linarith [ha.1, Real.pi_pos], by linarith [ha.2]⟩
  rw [projectedMode, realMode_eq hw, realMode_eq hw, balanced_cosine,
    div_eq_iff (by positivity : 2*Real.cos (a/2) ≠ 0)]
  have he (u v : ℝ) : Real.cos (u+v) + Real.cos (u-v) =
      Real.cos v * (2*Real.cos u) := by rw [Real.cos_add, Real.cos_sub]; ring
  have h := he (a/2) (a*(x-1/2))
  rw [show a/2+a*(x-1/2) = a*x by ring, show a/2-a*(x-1/2) = a*(1-x) by ring] at h
  exact h

theorem projected_unique (ha : a ∈ Ioo 0 π) (hw : commonWeight a ≠ 0)
    (hunit : p^2+q^2=1) (h : ∀ x, projectedMode a x = poleMode a p q 0 x) :
    p = Real.cos (a/2) ∧ q = Real.sin (a/2) := by
  apply (normalized_midpoint_iff a hunit).mp
  rw [← h, projected_balance ha hw, balanced_cosine, sub_self, mul_zero, Real.cos_zero]

#print axioms projected_balance
#print axioms projected_unique
theorem half_pi_no_weight : commonWeight (π/2) = 0 := by
  unfold commonWeight endpointWeight
  rw [← Complex.ofReal_cos, Real.cos_pi_div_two, Complex.ofReal_zero, zero_div, zero_mul]

#print axioms half_pi_no_weight
/-! Odd cancellation in the real normalized model after the endpoint calculation.
The contour expansion and the identification of a single harmonic are hypotheses. -/

theorem endpoint_odd (hw : commonWeight a ≠ 0) (u : ℝ) :
    oddAtHalf (realMode a) u = -Real.sin (a/2)*Real.sin (a*u) := by
  have he : realMode a = poleMode a 1 0 0 := by
    funext x
    simp [realMode_eq hw, poleMode]
  rw [he, pole_projection]
  ring

/-- The entire sum of contributions other than the extracted real endpoint mode. -/
def otherTerms (a : ℝ) (rem : ℝ → ℝ) (x : ℝ) := rem x - realMode a x

theorem complete_cancel_iff (hw : commonWeight a ≠ 0) (rem : ℝ → ℝ) (u : ℝ) :
    oddAtHalf rem u = 0 ↔
      oddAtHalf (otherTerms a rem) u = Real.sin (a/2)*Real.sin (a*u) := by
  have he := endpoint_odd hw u
  unfold oddAtHalf otherTerms at *
  constructor <;> intro h <;> linarith

theorem cycle_tail_iff (ha : 0 < a) (h : T5Shape a 1 0 d coeff tail rem) (n k : ℤ) :
    oddAtHalf rem (cycleTime a n k) = 0 ↔
    oddAtHalf tail (cycleTime a n k) =
      Real.sin (a/2)*Real.sin (((n*k : ℤ):ℝ)*π/2) := by
  have he := cycle_phase ha n k
  have hp := t5_cycle_projection ha h n k
  rw [show a*cycleTime a n k = ((n*k : ℤ):ℝ)*π/2 by linarith, zero_mul, one_mul,
    zero_sub, neg_mul] at hp
  constructor <;> intro hv <;> linarith

/-- Consequence of the calibrated odd harmonic hypothesis of Theorems 13–14. -/
def OddMode (a B : ℝ) (rem : ℝ → ℝ) : Prop :=
  ∀ u : ℝ, oddAtHalf rem u = B * Real.sin (2*a*u)

theorem mode_cycle_cancel {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem) (n k : ℤ) :
    oddAtHalf rem (cycleTime a n k) = 0 := by
  rw [hm, cycle_phase ha, Real.sin_int_mul_pi, mul_zero]

theorem forced_tail_samples {B : ℝ} (ha : 0 < a)
    (h : T5Shape a 1 0 d coeff tail rem) (hm : OddMode a B rem) (n k : ℤ) :
    oddAtHalf tail (cycleTime a n k) =
      Real.sin (a/2)*Real.sin (((n*k : ℤ):ℝ)*π/2) :=
  (cycle_tail_iff ha h n k).mp (mode_cycle_cancel ha hm n k)

theorem first_half_turn {B : ℝ} (ha : a ∈ Ioo 0 π)
    (h : T5Shape a 1 0 d coeff tail rem) (hm : OddMode a B rem) :
    oddAtHalf tail (cycleTime a 1 1) = Real.sin (a/2) ∧
    0 < oddAtHalf tail (cycleTime a 1 1) := by
  have he := forced_tail_samples ha.1 h hm 1 1
  simp only [one_mul, Int.cast_one, Real.sin_pi_div_two, mul_one] at he
  rw [he]
  exact ⟨rfl, Real.sin_pos_of_pos_of_lt_pi (by linarith [ha.1]) (by linarith [ha.2, Real.pi_pos])⟩

/-- A sample on the original grid tests the mode that is invisible after scaling. -/
theorem original_grid_test {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem) :
    oddAtHalf rem (1/(2*a)) = 0 ↔ ∀ u : ℝ, oddAtHalf rem u = 0 := by
  constructor
  · intro h
    rw [hm, mul_div_cancel₀ _ (by positivity : 2*a ≠ 0)] at h
    have hb := (mul_eq_zero.mp h).resolve_right
      (Real.sin_pos_of_pos_of_lt_pi (by norm_num : (0:ℝ) < 1)
        (by linarith [Real.two_le_pi])).ne'
    intro u
    rw [hm, hb, zero_mul]
  · exact fun h => h _

/-- Even a smooth origin-even tail can give cancellation at every scaled
node without cancelling the odd part between nodes. -/
def exampleTail (a x : ℝ) := Real.cos (2*a*x) - Real.cos (a*x)
def exampleRem (a x : ℝ) := Real.cos (2*a*x)

theorem example_shape (a : ℝ) :
    T5Shape a 1 0 0 (fun _ => 0) (exampleTail a) (exampleRem a) ∧
    (∀ x, exampleTail a (-x) = exampleTail a x) := by
  constructor
  · intro x
    simp [exampleTail, exampleRem, poleMode]
    exact hasSum_zero
  · intro x
    simp [exampleTail, mul_neg, Real.cos_neg]

theorem example_mode (a : ℝ) : OddMode a (-Real.sin a) (exampleRem a) := by
  intro u
  unfold oddAtHalf exampleRem
  rw [show 2*a*(1/2+u) = a+2*a*u by ring, show 2*a*(1/2-u) = a-2*a*u by ring,
    Real.cos_add, Real.cos_sub]
  ring

theorem scaled_grid_insufficient (ha : a ∈ Ioo 0 π) :
    (∀ n k : ℤ, oddAtHalf (exampleRem a) (cycleTime a n k) = 0) ∧
    oddAtHalf (exampleRem a) (1/4) ≠ 0 := by
  refine ⟨mode_cycle_cancel ha.1 (example_mode a), ?_⟩
  rw [example_mode a (1/4)]
  exact mul_ne_zero (neg_ne_zero.mpr (Real.sin_pos_of_pos_of_lt_pi ha.1 ha.2).ne')
    (Real.sin_pos_of_pos_of_lt_pi (by linarith [ha.1]) (by linarith [ha.2, Real.pi_pos])).ne'

/-- The full transform decomposes as zero sum + remainder (equation 4.8).
Evenness of the transform makes cancellation equivalent to a zero-sum test. -/
theorem zero_sum_test {A Z : ℝ → ℝ} (h : ∀ x, A x = Z x + rem x)
    (hs : ∀ x, A (1-x) = A x) (u : ℝ) :
    oddAtHalf rem u = 0 ↔ oddAtHalf Z u = 0 := by
  have he := hs (1/2+u)
  rw [show 1-(1/2+u) = 1/2-u by ring, h, h] at he
  unfold oddAtHalf
  constructor <;> intro e <;> linarith

#print axioms complete_cancel_iff
#print axioms cycle_tail_iff
#print axioms forced_tail_samples
#print axioms first_half_turn
#print axioms original_grid_test
#print axioms example_shape
#print axioms scaled_grid_insufficient
#print axioms zero_sum_test
/-- Origin symmetry from the real Theorem 5 series and an origin-even tail. -/
lemma t5_origin_symmetry (h : T5Shape a 1 0 d coeff tail rem)
    (he : ∀ x, tail (-x) = tail x) (x : ℝ) : rem (-x) = rem x := by
  have hm := h (-x)
  simp only [mul_neg, Real.cos_neg] at hm
  have hf := hm.unique (h x)
  simp only [poleMode, he, mul_neg, Real.cos_neg, zero_mul] at hf
  linarith

/-- Joint test for the SAME real remainder in the two coordinate systems.
A is the even amplitude divided by 2a. H3 at s = 1 already suffices. -/
theorem joint_rigidity (ha : a ∈ Ioc 0 (π/2))
    (h : T5Shape a 1 0 d coeff tail rem) (he : ∀ x, tail (-x) = tail x)
    {A B : ℝ}
    (harm : ∀ u : ℝ, rem (1/2+u) =
      A*(2*a)*Real.cos (2*a*u) + B*Real.sin (2*a*u))
    (h3 : (∫ u in (0:ℝ)..(1/2), A*((2*a)*Real.cos (2*a*u))) =
      B*Real.sin (2*a*(1/2))) :
    A = 0 ∧ B = 0 ∧ (∀ x, rem x = 0) := by
  have hs := Real.sin_pos_of_pos_of_lt_pi ha.1 (by linarith [ha.2, Real.pi_pos])
  have hc := Real.cos_nonneg_of_mem_Icc
    (show a ∈ Icc (-(π/2)) (π/2) from ⟨by linarith [ha.1, Real.pi_pos], ha.2⟩)
  rw [intervalIntegral.integral_const_mul] at h3
  change A*harmonicIntegral a 1 = _ at h3
  rw [harmonic_eval, mul_one, show 2*a*(1/2) = a by ring] at h3
  have hab : A = B := mul_right_cancel₀ hs.ne' h3
  have hx := t5_origin_symmetry h he (1/2)
  rw [show -((1:ℝ)/2) = 1/2 + (-1) by ring] at hx
  have hz := harm 0
  simp only [add_zero, mul_zero, Real.cos_zero, Real.sin_zero, mul_one] at hz
  rw [harm, hz, mul_neg_one, Real.cos_neg, Real.sin_neg, hab] at hx
  have hcos : Real.cos (2*a) = 1 - 2*Real.sin a^2 := by
    rw [Real.cos_two_mul]
    nlinarith [Real.sin_sq_add_cos_sq a]
  rw [hcos, Real.sin_two_mul] at hx
  have hv : B * (2*Real.sin a*(2*a*Real.sin a+Real.cos a)) = 0 := by
    linear_combination -hx
  have hpos : 0 < 2*Real.sin a*(2*a*Real.sin a+Real.cos a) :=
    mul_pos (by positivity) (add_pos_of_pos_of_nonneg (by have := ha.1; positivity) hc)
  have hb := (mul_eq_zero.mp hv).resolve_right hpos.ne'
  refine ⟨hab.trans hb, hb, ?_⟩
  intro x
  have hu := harm (x-1/2)
  rw [show (1:ℝ)/2+(x-1/2) = x by ring, hab, hb] at hu
  simpa using hu

#print axioms joint_rigidity
/-! Fixed-function refinements. The m parameter divides the step size.
It never changes the sampled function. -/
def refinedNode (a : ℝ) (n : ℤ) (m : ℕ) := (n:ℝ)*π/(2*a*(m:ℝ))

theorem refinement_unique {Y : Type*} [TopologicalSpace Y] [T2Space Y]
    {f g : ℝ → Y} (ha : 0 < a) (hf : Continuous f) (hg : Continuous g)
    (he : ∀ (n : ℤ) (m : ℕ), 0 < m → f (refinedNode a n m) = g (refinedNode a n m)) :
    f = g := by
  let D : ℝ → ℝ := fun x => x*π/(2*a)
  have hd : Continuous D := by unfold D; fun_prop
  have H : f ∘ D = g ∘ D := by
    apply (Rat.denseRange_cast (𝕜 := ℝ)).equalizer (hf.comp hd) (hg.comp hd)
    funext r
    have hnode : D (r:ℝ) = refinedNode a r.num r.den := by
      unfold D refinedNode
      rw [Rat.cast_def]
      ring
    simp only [Function.comp_apply, hnode]
    exact he r.num r.den r.den_pos
  funext x
  have h := congrFun H (x*(2*a)/π)
  have hi : D (x*(2*a)/π) = x := by
    unfold D
    rw [div_mul_cancel₀ _ Real.pi_pos.ne', mul_div_cancel_right₀ _ (by positivity : 2*a ≠ 0)]
  simpa only [Function.comp_apply, hi] using h

def refinedCancellation (a : ℝ) (M : ℝ → ℝ) : Prop :=
  ∀ (n : ℤ) (m : ℕ), 0 < m → oddAtHalf M (refinedNode a n m) = 0

theorem refined_iff_global (ha : 0 < a) (hc : Continuous (oddAtHalf rem)) :
    refinedCancellation a rem ↔ ∀ t : ℝ, oddAtHalf rem t = 0 := by
  constructor
  · intro h
    have he : oddAtHalf rem = fun _ => 0 :=
      refinement_unique ha hc continuous_const h
    exact fun t => congrFun he t
  · exact fun h n m _ => h _

theorem refined_iff_reflection (ha : 0 < a) (hc : Continuous rem) :
    refinedCancellation a rem ↔ ∀ x : ℝ, rem (1-x) = rem x := by
  have ho : Continuous (oddAtHalf rem) := by unfold oddAtHalf; fun_prop
  rw [refined_iff_global ha ho]
  constructor
  · intro h x
    have he := h (x-1/2)
    rw [oddAtHalf, show (1:ℝ)/2+(x-1/2) = x by ring,
      show (1:ℝ)/2-(x-1/2) = 1-x by ring] at he
    linarith
  · intro h t
    have he := h (1/2+t)
    rw [show 1-(1/2+t) = 1/2-t by ring] at he
    unfold oddAtHalf
    linarith

theorem refined_iff_period (ha : 0 < a) (hc : Continuous rem)
    (he : ∀ x, rem (-x) = rem x) :
    refinedCancellation a rem ↔ Function.Periodic rem 1 := by
  rw [refined_iff_reflection ha hc]
  constructor
  · intro h x
    rw [show x+1 = 1-(-x) by ring, h, he]
  · intro h x
    rw [show 1-x = -x+1 by ring, h (-x), he]

theorem refined_first_test {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem) :
    oddAtHalf rem (refinedNode a 1 2) = B := by
  rw [hm, show 2*a*refinedNode a 1 2 = π/2 by
    unfold refinedNode
    push_cast
    field_simp, Real.sin_pi_div_two, mul_one]

theorem refined_mode_iff {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem) :
    refinedCancellation a rem ↔ B = 0 := by
  constructor
  · intro h
    exact (refined_first_test ha hm).symm.trans (h 1 2 (by norm_num))
  · intro hb n m _
    rw [hm, hb, zero_mul]

theorem cycle_refinement_counterexample (ha : a ∈ Ioo 0 π) :
    (∀ n k : ℤ, oddAtHalf (exampleRem a) (cycleTime a n k) = 0) ∧
    ¬ refinedCancellation a (exampleRem a) := by
  refine ⟨(scaled_grid_insufficient ha).1, ?_⟩
  rw [refined_mode_iff ha.1 (example_mode a)]
  exact neg_ne_zero.mpr (Real.sin_pos_of_pos_of_lt_pi ha.1 ha.2).ne'

theorem refined_other_terms (ha : 0 < a) (hw : commonWeight a ≠ 0)
    (hc : Continuous (oddAtHalf rem)) :
    refinedCancellation a rem ↔ ∀ u : ℝ,
      oddAtHalf (otherTerms a rem) u = Real.sin (a/2)*Real.sin (a*u) := by
  rw [refined_iff_global ha hc]
  exact forall_congr' (fun u => complete_cancel_iff hw rem u)

theorem refined_zero_sum (ha : 0 < a) (hc : Continuous (oddAtHalf rem))
    {A Z : ℝ → ℝ} (h : ∀ x, A x = Z x + rem x)
    (hs : ∀ x, A (1-x) = A x) :
    refinedCancellation a rem ↔ ∀ u : ℝ, oddAtHalf Z u = 0 := by
  rw [refined_iff_global ha hc]
  exact forall_congr' (fun u => zero_sum_test h hs u)

/-- Odd projection for arbitrary complex spectral parameter and real offset. -/
def spectralWave (s : ℂ) (x : ℝ) := Complex.exp (Complex.I*s*(x:ℂ))

theorem wave_projection (s : ℂ) (u : ℝ) :
    (spectralWave s (1/2+u)-spectralWave s (1/2-u))/2 =
      Complex.I * Complex.exp (Complex.I*s/2) * Complex.sin (s*(u:ℂ)) := by
  unfold spectralWave
  push_cast
  rw [show Complex.I*s*(1/2+(u:ℂ)) = Complex.I*s/2+s*(u:ℂ)*Complex.I by ring,
    show Complex.I*s*(1/2-(u:ℂ)) = Complex.I*s/2+(-(s*(u:ℂ)))*Complex.I by ring,
    Complex.exp_add, Complex.exp_add, Complex.exp_mul_I, Complex.exp_mul_I,
    Complex.cos_neg, Complex.sin_neg]
  ring

open MeasureTheory in
theorem integral_projection {S : Type*} [MeasurableSpace S] {μ : Measure S}
    (H z : S → ℂ) (u : ℝ)
    (hp : Integrable (fun v => H v * spectralWave (z v) (1/2+u)) μ)
    (hm : Integrable (fun v => H v * spectralWave (z v) (1/2-u)) μ) :
    ((∫ v, H v * spectralWave (z v) (1/2+u) ∂μ) -
      (∫ v, H v * spectralWave (z v) (1/2-u) ∂μ))/2 =
    ∫ v, H v * (Complex.I * Complex.exp (Complex.I*z v/2) *
      Complex.sin (z v*(u:ℂ))) ∂μ := by
  rw [← integral_sub hp hm, ← integral_div]
  apply integral_congr_ae
  exact Filter.Eventually.of_forall (fun v => by
    dsimp only
    rw [← wave_projection, ← mul_sub, mul_div_assoc])

#print axioms refinement_unique
#print axioms refined_iff_global
#print axioms refined_iff_reflection
#print axioms refined_iff_period
#print axioms refined_mode_iff
#print axioms cycle_refinement_counterexample
#print axioms refined_other_terms
#print axioms refined_zero_sum
#print axioms integral_projection
/-- The integral rule H3 and global odd cancellation force the integrand
to vanish throughout the tested half-window. No frequency assumption. -/
theorem refinement_H3 (ha : 0 < a) (hc : Continuous (oddAtHalf rem))
    (hz : refinedCancellation a rem) {E : ℝ → ℝ} (he : Continuous E)
    (h3 : ∀ s ∈ Icc (0:ℝ) 1, (∫ v in (0:ℝ)..(s/2), E v) = oddAtHalf rem (s/2)) :
    ∀ t ∈ Icc (0:ℝ) (1/2), E t = 0 := by
  have ho := (refined_iff_global ha hc).mp hz
  have hsub : Ioo (0:ℝ) (1/2) ⊆ {t | E t = 0} := by
    intro t ht
    have hd := intervalIntegral.integral_hasDerivAt_right (he.intervalIntegrable 0 t)
      he.aestronglyMeasurable.stronglyMeasurableAtFilter he.continuousAt
    have hlocal : (fun _ : ℝ => (0:ℝ)) =ᶠ[𝓝 t] (fun y => ∫ v in (0:ℝ)..y, E v) := by
      filter_upwards [Ioo_mem_nhds ht.1 ht.2] with y hy
      have eq := h3 (2*y) ⟨by linarith [hy.1], by linarith [hy.2]⟩
      rw [ho, show 2*y/2 = y by ring] at eq
      exact eq.symm
    exact (hd.congr_of_eventuallyEq hlocal).unique (hasDerivAt_const t (0:ℝ))
  have hclosed := closure_minimal hsub (isClosed_eq he continuous_const)
  rw [closure_Ioo (by norm_num : (0:ℝ) ≠ 1/2)] at hclosed
  exact fun t ht => hclosed ht

theorem nonzero_midpoint_blocks_refinements (ha : 0 < a) (hc : Continuous rem)
    (h3 : ∀ s ∈ Icc (0:ℝ) 1,
      (∫ v in (0:ℝ)..(s/2), (rem (1/2+v)+rem (1/2-v))/2) = oddAtHalf rem (s/2))
    (hmid : rem (1/2) ≠ 0) : ¬ refinedCancellation a rem := by
  intro hz
  have h := refinement_H3 ha (by unfold oddAtHalf; fun_prop) hz
    (E := fun v => (rem (1/2+v)+rem (1/2-v))/2) (by fun_prop) h3 0
    ⟨le_rfl, by norm_num⟩
  simp only [add_zero, sub_zero] at h
  exact hmid (by linarith)

#print axioms refinement_H3
#print axioms nonzero_midpoint_blocks_refinements
/-- Single-mode differential residual at arbitrary frequency w. -/
theorem mode_residual (a B w t : ℝ) :
    deriv (deriv (fun u : ℝ => B*Real.sin (w*u))) t +
      4*a^2*(B*Real.sin (w*t)) = (4*a^2-w^2)*(B*Real.sin (w*t)) := by
  have h : deriv (fun u : ℝ => B*Real.sin (w*u)) =
      fun u => B*(Real.cos (w*u)*(w*1)) := by
    funext u
    exact ((((hasDerivAt_id' u).const_mul w).sin).const_mul B).deriv
  rw [h, (((((hasDerivAt_id' t).const_mul w).cos).mul_const (w*1)).const_mul B).deriv]
  ring

#print axioms mode_residual
/-! The first bisection m=2 in each harmonic cycle. -/
theorem bisect_phase (ha : 0 < a) (j : ℤ) :
    a * refinedNode a (2*j+1) 2 = π/4 + (j:ℝ)*(π/2) := by
  unfold refinedNode
  push_cast
  field_simp
  ring

theorem quarter_repeat (ha : 0 < a) (j : ℤ) :
    refinedNode a (4*j+1) 2 = refinedNode a 1 2 + (j:ℝ)*(π/a) ∧
    Real.sin (2*a*refinedNode a (4*j+1) 2) = 1 := by
  constructor
  · unfold refinedNode
    push_cast
    ring
  · have hp := bisect_phase ha (2*j)
    rw [show 2*(2*j)+1 = 4*j+1 by ring] at hp
    push_cast at hp
    rw [show 2*a*refinedNode a (4*j+1) 2 = π/2+(j:ℝ)*(2*π) by linarith,
      Real.sin_add_int_mul_two_pi, Real.sin_pi_div_two]

lemma quarter_product {x : ℝ} (hc : Real.cos a ≠ 0)
    (h : Real.cos (a*x - a*(1-x)) = 0) :
    factor a x * factor a (1-x) = -1 := by
  rw [Real.cos_sub] at h
  have he : Real.cos (a*x)*Real.cos (a*(1-x)) -
      Real.sin (a*x)*Real.sin (a*(1-x)) = Real.cos a := by
    rw [← Real.cos_add, show a*x + a*(1-x) = a by ring]
  have hn : Real.sin (a*x)*Real.sin (a*(1-x)) ≠ 0 := by
    intro hz
    apply hc
    linarith
  unfold factor
  rw [Real.tan_eq_sin_div_cos, Real.tan_eq_sin_div_cos, inv_div, inv_div,
    div_mul_div_comm, div_eq_iff hn]
  linarith

theorem bisect_kernel (ha : 0 < a) (hc : Real.cos a ≠ 0) (j : ℤ) :
    let x := 1/2 + refinedNode a (2*j+1) 2
    factor a x * factor a (1-x) = -1 := by
  dsimp only
  apply quarter_product hc
  rw [show a*(1/2+refinedNode a (2*j+1) 2) - a*(1-(1/2+refinedNode a (2*j+1) 2)) =
      π/2 + (j:ℝ)*π by linarith [bisect_phase ha j],
    Real.cos_add_int_mul_pi, Real.cos_pi_div_two, mul_zero]

lemma principal_cos_ne (ht : 0 < t) (hne : t ≠ 2) :
    Real.cos (principal t) ≠ 0 := by
  intro hz
  have h := principal_mem ht
  have hs : Real.sin (π/2-principal t) = 0 := by rw [Real.sin_pi_div_two_sub, hz]
  have he := (Real.sin_eq_zero_iff_of_lt_of_lt
    (show -π < π/2-principal t by linarith [h.2, Real.pi_pos])
    (by linarith [h.1, Real.pi_pos])).mp hs
  apply hne
  calc
    t = height (principal t) := (roundtrip ht).symm
    _ = 2 := by
      rw [show principal t = π/2 by linarith, height, c, show π/2/2 = π/4 by ring,
        Real.tan_pi_div_four]
      norm_num

/-- An existing critical-line zero retains its spectral height on every
first quarter-turn. Only the real sampling coordinate varies. -/
theorem zero_quarter_cycles (ht : 0 < t) (hne : t ≠ 2)
    (hz : riemannZeta (line t) = 0) (j : ℤ) :
    let b := principal t
    let u := refinedNode b (4*j+1) 2
    height b = t ∧ riemannZeta (line (height b)) = 0 ∧
    Real.sin (2*b*u) = 1 ∧ factor b (1/2+u) * factor b (1-(1/2+u)) = -1 := by
  dsimp only
  have hp := (principal_mem ht).1
  refine ⟨roundtrip ht, by rw [roundtrip ht]; exact hz, (quarter_repeat hp j).2, ?_⟩
  have he := bisect_kernel hp (principal_cos_ne ht hne) (2*j)
  rw [show 2*(2*j)+1 = 4*j+1 by ring] at he
  exact he

#print axioms bisect_phase
#print axioms quarter_repeat
#print axioms bisect_kernel
#print axioms zero_quarter_cycles
/-- The individual cotangent keeps the height information that the product loses. -/
theorem quarter_factor (ha : a ∈ Ioo 0 π) (j : ℤ) :
    factor a (1/2 + refinedNode a (4*j+1) 2) = (c a-1)/(c a+1) := by
  have hp := bisect_phase ha.1 (2*j)
  rw [show 2*(2*j)+1 = 4*j+1 by ring] at hp
  push_cast at hp
  have hs := Real.sin_pos_of_pos_of_lt_pi (show 0 < a/2 by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])
  have hcos : Real.cos (a/2) = c a * Real.sin (a/2) := by
    rw [c, Real.tan_eq_sin_div_cos, inv_div, div_mul_cancel₀ _ hs.ne']
  have hcp : 0 < c a + 1 := by linarith [c_pos ha]
  rw [factor, show a*(1/2 + refinedNode a (4*j+1) 2) =
    (a/2+π/4)+(j:ℝ)*π by linarith, Real.tan_add_int_mul_pi,
    Real.tan_eq_sin_div_cos, inv_div, Real.cos_add, Real.sin_add,
    Real.cos_pi_div_four, Real.sin_pi_div_four, hcos]
  have hns : 0 < Real.sin (a/2)*(√2/2) + c a * Real.sin (a/2)*(√2/2) := by
    have := c_pos ha
    positivity
  rw [div_eq_div_iff hns.ne' hcp.ne']
  ring

theorem quarter_height (ha : a ∈ Ioo 0 π) (j : ℤ) :
    let r := factor a (1/2 + refinedNode a (4*j+1) 2)
    2*(1+r)/(1-r)^2 = height a := by
  dsimp only
  rw [quarter_factor ha, height]
  have hc : c a+1 ≠ 0 := by linarith [c_pos ha]
  have hn : 1-(c a-1)/(c a+1) ≠ 0 := by
    rw [sub_ne_zero]
    intro he
    have h := (eq_div_iff hc).mp he
    linarith
  rw [div_eq_iff (pow_ne_zero 2 hn)]
  field_simp
  ring

#print axioms quarter_factor
#print axioms quarter_height
/-- First quarter-turn in any cycle detects the entire single odd mode. -/
theorem quarter_detect {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem) (j : ℤ) :
    (∀ u, oddAtHalf rem u = 0) ↔ oddAtHalf rem (refinedNode a (4*j+1) 2) = 0 := by
  refine ⟨fun h => h _, fun h u => ?_⟩
  rw [hm, (quarter_repeat ha j).2, mul_one] at h
  rw [hm, h, zero_mul]

def bareReal (a x : ℝ) := factor a x * factor a (1-x)

theorem bare_pair_quarter (ha : 0 < a) (hc : Real.cos a ≠ 0) (j : ℤ) :
    let u := refinedNode a (4*j+1) 2
    bareReal a (1/2+u) = -1 ∧ bareReal a (1/2-u) = -1 := by
  intro u
  have he := bisect_kernel ha hc (2*j)
  rw [show 2*(2*j)+1 = 4*j+1 by ring] at he
  have hp : bareReal a (1/2+u) = -1 := he
  refine ⟨hp, ?_⟩
  unfold bareReal at hp ⊢
  rw [show 1-(1/2+u) = 1/2-u by ring] at hp
  rw [show 1-(1/2-u) = 1/2+u by ring, mul_comm, hp]

/-- Only a local decomposition at the two sample points is needed. -/
theorem quarter_zero_sum_iff {B : ℝ} {Z : ℝ → ℝ} (ha : 0 < a) (hc : Real.cos a ≠ 0)
    (hm : OddMode a B rem) (j : ℤ) :
    let u := refinedNode a (4*j+1) 2
    bareReal a (1/2+u) = Z (1/2+u) + rem (1/2+u) →
    bareReal a (1/2-u) = Z (1/2-u) + rem (1/2-u) →
    ((∀ v, oddAtHalf rem v = 0) ↔ Z (1/2+u) = Z (1/2-u)) := by
  intro u hp hn
  rw [(bare_pair_quarter ha hc j).1] at hp
  rw [(bare_pair_quarter ha hc j).2] at hn
  rw [quarter_detect ha hm j]
  change oddAtHalf rem u = 0 ↔ _
  unfold oddAtHalf
  constructor <;> intro h <;> linarith

theorem quarter_compensation_iff {B : ℝ} (ha : 0 < a) (hw : commonWeight a ≠ 0)
    (hm : OddMode a B rem) :
    (∀ v, oddAtHalf rem v = 0) ↔
    oddAtHalf (otherTerms a rem) (refinedNode a 1 2) = Real.sin (a/2)*(√2/2) := by
  have hp := bisect_phase ha 0
  norm_num at hp
  rw [quarter_detect ha hm 0, show (4*(0:ℤ)+1) = 1 by norm_num,
    complete_cancel_iff hw, hp, Real.sin_pi_div_four]

/-- The actual weighted harmonic sum that survives the first refinement
    in the normalized Theorem 5 model. No interchange of limits is needed. -/
theorem t5_quarter_spectrum (ha : 0 < a) (h : T5Shape a 1 0 d coeff tail rem) :
    let u := refinedNode a 1 2
    HasSum (fun m : ℕ => coeff m * Real.sin ((m:ℝ)*a) * Real.sin ((m:ℝ)*π/2))
      (oddAtHalf tail u - Real.sin (a/2)*(√2/2) - oddAtHalf rem u) := by
  intro u
  have hu : a*u = π/4 := by
    have hp := bisect_phase ha 0
    norm_num at hp
    exact hp
  have hp := pole_projection a 1 0 d u
  rw [hu, Real.sin_pi_div_four] at hp
  have hs := ((h (1/2-u)).sub (h (1/2+u))).mul_left (1/2 : ℝ)
  convert hs using 1
  · funext m

    rw [show 2*(m:ℝ)*a*(1/2-u) = (m:ℝ)*a-(m:ℝ)*π/2 by
          linear_combination -2*(m:ℝ)*hu,
        show 2*(m:ℝ)*a*(1/2+u) = (m:ℝ)*a+(m:ℝ)*π/2 by
          linear_combination 2*(m:ℝ)*hu, Real.cos_sub, Real.cos_add]
    ring
  · unfold oddAtHalf at hp ⊢
    linarith

theorem t5_quarter_cancel_iff {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem)
    (h : T5Shape a 1 0 d coeff tail rem) :
    (∀ v, oddAtHalf rem v = 0) ↔
    HasSum (fun m : ℕ => coeff m * Real.sin ((m:ℝ)*a) * Real.sin ((m:ℝ)*π/2))
      (oddAtHalf tail (refinedNode a 1 2) - Real.sin (a/2)*(√2/2)) := by
  have hs := t5_quarter_spectrum ha h
  dsimp only at hs
  rw [quarter_detect ha hm 0, show (4*(0:ℤ)+1) = 1 by norm_num]
  constructor
  · intro hz
    rwa [hz, sub_zero] at hs
  · intro ht
    linarith [hs.unique ht]

/-- Even the entire m = 2 grid misses the next harmonic. -/
theorem quarter_grid_insufficient (ha : 0 < a) (hb : a < π/2) :
    (∀ n : ℤ, oddAtHalf (exampleRem (2*a)) (refinedNode a n 2) = 0) ∧
    oddAtHalf (exampleRem (2*a)) (1/4) ≠ 0 := by
  have hs := scaled_grid_insufficient (a := 2*a) ⟨by linarith, by linarith⟩
  refine ⟨fun n => ?_, hs.2⟩
  rw [show refinedNode a n 2 = cycleTime (2*a) n 1 by
    unfold refinedNode cycleTime
    push_cast
    ring]
  exact hs.1 n 1

#print axioms quarter_detect
#print axioms bare_pair_quarter
#print axioms quarter_zero_sum_iff
#print axioms quarter_compensation_iff
#print axioms t5_quarter_spectrum
#print axioms t5_quarter_cancel_iff
#print axioms quarter_grid_insufficient
/-- A constructed split with the same bare kernel, smooth origin-even tail,
    coarse cancellation and a nonzero first refinement in every cycle. -/
theorem quarter_split_obstruction (ha : a ∈ Ioo 0 π) :
    ∃ Z M R : ℝ → ℝ, (∀ x, bareReal a x = Z x + M x) ∧
      T5Shape a 1 0 0 (fun _ => 0) R M ∧ (∀ x, R (-x) = R x) ∧
      OddMode a (-Real.sin a) M ∧
      (∀ n k : ℤ, oddAtHalf M (cycleTime a n k) = 0) ∧
      (∀ j : ℤ, oddAtHalf M (refinedNode a (4*j+1) 2) ≠ 0) := by
  refine ⟨fun x => bareReal a x - exampleRem a x, exampleRem a, exampleTail a,
    fun x => (sub_add_cancel _ _).symm, (example_shape a).1, (example_shape a).2,
    example_mode a, (scaled_grid_insufficient ha).1, ?_⟩
  intro j
  rw [example_mode a _, (quarter_repeat ha.1 j).2, mul_one]
  exact neg_ne_zero.mpr (Real.sin_pos_of_pos_of_lt_pi ha.1 ha.2).ne'

#print axioms quarter_split_obstruction
/-! Figure 1, pp. 10–12. Separate the complementary pair from the
    variable-scale pair. Keep all zeta factors until nonvanishing is known. -/
def feBase (s : ℂ) := 2 * (2 * (π:ℂ)) ^ (-s) * Complex.Gamma s * riemannZeta s

def feRegular (s : ℂ) : Prop := (∀ n : ℕ, s ≠ -n) ∧ s ≠ 1

theorem fe_cosine {s : ℂ} (h : feRegular s) :
    riemannZeta (1-s) = feBase s * Complex.cos (π*s/2) := by
  rw [riemannZeta_one_sub h.1 h.2, feBase]
  ring

theorem fe_sine {s : ℂ} (h : feRegular (1-s)) :
    riemannZeta s = feBase (1-s) * Complex.sin (π*s/2) := by
  have he := fe_cosine h
  rw [show 1-(1-s) = s by ring, show (π:ℂ)*(1-s)/2 = π/2-π*s/2 by ring,
    Complex.cos_pi_div_two_sub] at he
  exact he

theorem figure_one_pair (s : ℂ) (hs : Complex.sin (π*s/2) ≠ 0)
    (hc : Complex.cos (π*s/2) ≠ 0) : cotPair (π/2) s = 1 := by
  rw [cotPair, Complex.ofReal_div, Complex.ofReal_ofNat,
    show (π:ℂ)/2*s = π*s/2 by ring, show (π:ℂ)/2*(1-s) = π/2-π*s/2 by ring,
    Complex.tan_eq_sin_div_cos, Complex.tan_eq_sin_div_cos,
    Complex.sin_pi_div_two_sub, Complex.cos_pi_div_two_sub, inv_div, inv_div]
  field_simp

theorem fe_zero_obstruction {s : ℂ} (h : feRegular s) (hz : riemannZeta s = 0) :
    riemannZeta (1-s) = 0 ∧ feBase s = 0 := by
  rw [fe_cosine h]
  simp [feBase, hz]

def scaledArg (a : ℝ) (s : ℂ) := 2*(a:ℂ)*s/π
def feTop (z : ℂ) := riemannZeta (1-z) * feBase (1-z)
def feBottom (z : ℂ) := riemannZeta z * feBase z

theorem scaled_cot_fe (a : ℝ) (s : ℂ)
    (h : feRegular (scaledArg a s)) (hr : feRegular (1-scaledArg a s))
    (hs : Complex.sin ((a:ℂ)*s) ≠ 0) :
    (Complex.tan ((a:ℂ)*s))⁻¹ * feBottom (scaledArg a s) = feTop (scaledArg a s) := by
  have hp : (π:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr Real.pi_pos.ne'
  have he : (π:ℂ)*scaledArg a s/2 = (a:ℂ)*s := by
    unfold scaledArg
    field_simp
  rw [feBottom, feTop, fe_cosine h, fe_sine hr, he, Complex.tan_eq_sin_div_cos, inv_div]
  field_simp

theorem variable_pair_fe (a : ℝ) (s : ℂ)
    (h : ∀ x ∈ ({s, 1-s} : Set ℂ), feRegular (scaledArg a x) ∧
      feRegular (1-scaledArg a x) ∧ Complex.sin ((a:ℂ)*x) ≠ 0) :
    cotPair a s * (feBottom (scaledArg a s) * feBottom (scaledArg a (1-s))) =
      feTop (scaledArg a s) * feTop (scaledArg a (1-s)) := by
  obtain ⟨h₁,h₂,h₃⟩ := h s (by simp)
  obtain ⟨h₄,h₅,h₆⟩ := h (1-s) (by simp)
  rw [cotPair, ← scaled_cot_fe a s h₁ h₂ h₃, ← scaled_cot_fe a (1-s) h₄ h₅ h₆]
  ring

#print axioms fe_cosine
#print axioms fe_sine
#print axioms figure_one_pair
#print axioms fe_zero_obstruction
#print axioms scaled_cot_fe
#print axioms variable_pair_fe
/-! The 2a-lattice and a candidate spectral weight for equation (5.1).
The taper is applied to the normalized spatial kernel before differentiation. -/
def phase2 (a x : ℝ) := 2*a*x-a
def window2 (a : ℝ) (K : ℝ → ℝ) (u : ℝ) := K (1/2+u/(2*a))
def normalized2 (a : ℝ) (N : ℝ → ℝ) (x : ℝ) := N x * bareReal a x

theorem phase2_lattice (ha : 0 < a) (n : ℤ) (r : ℝ) :
    phase2 a (((n:ℝ)+r)/(2*a)) = (n:ℝ)+r-a ∧
    (∀ x, phase2 a (1-x) = -phase2 a x) ∧
    phase2 a (1/2+refinedNode a 1 2) = π/2 := by
  unfold phase2 refinedNode
  refine ⟨by field_simp, fun x => by ring, ?_⟩
  push_cast
  field_simp
  ring

theorem window2_normalized (a : ℝ) (N : ℝ → ℝ)
    (hn : ∀ x, N (1-x) = N x) (hc : N (1/2) * factor a (1/2)^2 = -1/2) :
    window2 a (normalized2 a N) 0 = -1/2 ∧
    ∀ u, window2 a (normalized2 a N) (-u) = window2 a (normalized2 a N) u := by
  unfold window2 normalized2 bareReal
  constructor
  · rw [zero_div, add_zero, show (1:ℝ)-1/2 = 1/2 by norm_num, ← sq, hc]
  · intro u
    rw [show (1:ℝ)/2 + -u/(2*a) = 1-(1/2+u/(2*a)) by ring, hn, sub_sub_cancel]
    ring

variable {F : ℝ → ℝ}

theorem phase_derivative_odd (he : ∀ u, F (-u) = F u) (hd : Differentiable ℝ F)
    (u : ℝ) : deriv F (-u) = -deriv F u := by
  have h := (hd (-u)).hasDerivAt.comp u (hasDerivAt_id' u).neg
  change HasDerivAt (fun v => F (-v)) _ u at h
  rw [show (fun v => F (-v)) = F from funext he] at h
  linarith [h.deriv]

def phaseWave (s : ℂ) (u : ℝ) := Complex.exp ((1/2-s)*(u:ℂ))
def phaseWeight (a : ℝ) (F : ℝ → ℝ) (s : ℂ) :=
  ∫ u in -a..a, (F u : ℂ) * phaseWave s u

theorem odd_phase_weight (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (s : ℂ) :
    phaseWeight a (deriv F) (1-s) = -phaseWeight a (deriv F) s := by
  have h := intervalIntegral.integral_comp_neg (a := -a) (b := a)
    (fun u : ℝ => ((deriv F u : ℝ) : ℂ) * phaseWave s u)
  rw [neg_neg] at h
  unfold phaseWeight
  rw [← h, ← intervalIntegral.integral_neg]
  apply intervalIntegral.integral_congr
  intro u _
  simp only [phase_derivative_odd he hd, Complex.ofReal_neg, neg_mul, neg_neg]
  unfold phaseWave
  rw [Complex.ofReal_neg, show (1/2-(1-s))*(u:ℂ) = (1/2-s)* -(u:ℂ) by ring]

theorem phase_weight_parts (a : ℝ) (hd : Differentiable ℝ F)
    (hc : Continuous (deriv F)) (s : ℂ) :
    phaseWeight a (deriv F) s =
      (F a : ℂ)*phaseWave s a - (F (-a) : ℂ)*phaseWave s (-a) +
      (s-1/2)*phaseWeight a F s := by
  have hw (u : ℝ) : HasDerivAt (phaseWave s) (phaseWave s u * (1/2-s)) u := by
    have h := (((hasDerivAt_id' u).ofReal_comp).const_mul (1/2-s)).cexp
    simpa only [Complex.ofReal_one, mul_one, phaseWave] using h
  have cw : Continuous (phaseWave s) := continuous_iff_continuousAt.mpr fun u =>
    (hw u).continuousAt
  have h₁ := ((Complex.continuous_ofReal.comp hc).mul cw).intervalIntegrable (-a) a
    (μ := MeasureTheory.volume)
  have h₂ := (((Complex.continuous_ofReal.comp hd.continuous).mul cw).mul
    (continuous_const (y := (1/2-s)))).intervalIntegrable (-a) a (μ := MeasureTheory.volume)
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun u : ℝ => (F u : ℂ) * phaseWave s u)
    (fun u _ => by
      have hh := ((hd u).hasDerivAt.ofReal_comp).mul (hw u)
      rw [← mul_assoc (F u : ℂ)] at hh
      exact hh) (h₁.add h₂)
  simp only [Function.comp_apply] at h₁ h₂ h
  rw [intervalIntegral.integral_add h₁ h₂, intervalIntegral.integral_mul_const] at h
  unfold phaseWeight
  linear_combination h

theorem derivative_spectral_term (a : ℝ) (hd : Differentiable ℝ F)
    (hc : Continuous (deriv F)) (hp : F a = 0) (hn : F (-a) = 0)
    (s C x : ℂ) :
    let W := fun y : ℂ => phaseWeight a F s * C * Complex.exp (Complex.I*s*y)
    phaseWeight a (deriv F) s * C * Complex.exp (Complex.I*s*x) =
      -Complex.I * deriv W x - W x / 2 := by
  intro W
  have hW : deriv W x = phaseWeight a F s * C *
      (Complex.exp (Complex.I*s*x) * (Complex.I*s)) := by
    simpa only [W, mul_one] using
      ((((hasDerivAt_id' x).const_mul (Complex.I*s)).cexp).const_mul
        (phaseWeight a F s * C)).deriv
  rw [phase_weight_parts a hd hc, hp, hn, Complex.ofReal_zero, zero_mul, zero_mul,
    sub_zero, zero_add, hW]
  unfold W
  linear_combination phaseWeight a F s * C * Complex.exp (Complex.I*s*x) * s * Complex.I_sq

#print axioms phase2_lattice
#print axioms window2_normalized
#print axioms phase_derivative_odd
#print axioms odd_phase_weight
#print axioms phase_weight_parts
#print axioms derivative_spectral_term
theorem xiSlope_reflect (s : ℂ) : xiSlope (1-s) = -xiSlope s := by
  have hf : (fun z : ℂ => entireXi (1-z)) = entireXi := by
    funext z
    rw [entireXi, completedRiemannZeta₀_one_sub, entireXi]
    ring
  have hd := ((entireXi_diff (1-s)).hasDerivAt).comp s ((hasDerivAt_id' s).const_sub 1)
  change HasDerivAt (fun z => entireXi (1-z)) _ s at hd
  rw [hf] at hd
  have he := hd.deriv
  simp only [mul_neg, mul_one] at he
  have hv : entireXi (1-s) = entireXi s := congrFun hf s
  rw [xiSlope, xiSlope, hv, he, neg_div, neg_neg]

theorem phase_xi_even (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (s : ℂ) :
    xiSlope (1-s) * phaseWeight a (deriv F) (1-s) =
      xiSlope s * phaseWeight a (deriv F) s := by
  rw [xiSlope_reflect, odd_phase_weight a he hd, neg_mul_neg]

theorem phase_ratio_test (a : ℝ) (hd : Differentiable ℝ F)
    (hc : Continuous (deriv F)) (hp : F a = 0) (hn : F (-a) = 0)
    (s Ahat : ℂ) (hs : xiSlope s ≠ 0) :
    phaseWeight a (deriv F) s = Ahat / xiSlope s ↔
    Ahat = xiSlope s * ((s-1/2) * phaseWeight a F s) := by
  rw [phase_weight_parts a hd hc, hp, hn, Complex.ofReal_zero, zero_mul, zero_mul,
    sub_zero, zero_add, eq_div_iff hs, mul_comm _ (xiSlope s), eq_comm]

/-- If spatial symmetry also holds at the two spectral inputs of (5.7),
    interpolating both values forces the coefficient to vanish. -/
theorem phase_interpolation_obstruction (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (A : ℂ → ℂ) (ρ : ℂ)
    (hs : A (1-ρ) = A ρ)
    (hp : phaseWeight a (deriv F) ρ = A ρ)
    (hn : phaseWeight a (deriv F) (1-ρ) = A (1-ρ)) :
    phaseWeight a (deriv F) ρ = 0 ∧ A ρ = 0 := by
  rw [odd_phase_weight a he hd, hp, hs] at hn
  have hz : A ρ = 0 := by linear_combination (-1/2)*hn
  exact ⟨hp.trans hz, hz⟩

#print axioms xiSlope_reflect
#print axioms phase_xi_even
#print axioms phase_ratio_test
#print axioms phase_interpolation_obstruction
/-! Reflection for the actual exponential in (5.1) and (5.3).
No contour shift or convergence of the infinite integral is presumed. -/
def xiPhaseWave (a : ℝ) (F : ℝ → ℝ) (s x : ℂ) :=
  xiSlope s * phaseWeight a (deriv F) s * Complex.exp (Complex.I*s*x)

theorem xiPhase_reflect (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (s x : ℂ) :
    xiPhaseWave a F (1-s) x = Complex.exp (Complex.I*x) * xiPhaseWave a F s (-x) := by
  unfold xiPhaseWave
  rw [phase_xi_even a he hd,
    show Complex.I*(1-s)*x = Complex.I*x + Complex.I*s*(-x) by ring, Complex.exp_add]
  ring

def xiSegment (a : ℝ) (F : ℝ → ℝ) (c T : ℝ) (x : ℂ) :=
  ∫ t in -T..T, xiPhaseWave a F ((c:ℂ)+(t:ℂ)*Complex.I) x

theorem xiSegment_reflect (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (c T : ℝ) (x : ℂ) :
    xiSegment a F (1-c) T x = Complex.exp (Complex.I*x) * xiSegment a F c T (-x) := by
  have h := intervalIntegral.integral_comp_neg (a := -T) (b := T)
    (fun t : ℝ => xiPhaseWave a F ((c:ℂ)+(t:ℂ)*Complex.I) (-x))
  rw [neg_neg] at h
  unfold xiSegment
  rw [← h, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro t _
  simp only [Complex.ofReal_sub, Complex.ofReal_one, Complex.ofReal_neg]
  rw [show 1-(c:ℂ)+(t:ℂ)*Complex.I = 1-((c:ℂ) + -(t:ℂ)*Complex.I) by ring,
    xiPhase_reflect a he hd]

/-- The same contour relation holds for any two actual limits. -/
theorem xiSegment_limit (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (c : ℝ) (x L R : ℂ)
    (hl : Tendsto (fun T => xiSegment a F (1-c) T x) atTop (𝓝 L))
    (hr : Tendsto (fun T => xiSegment a F c T (-x)) atTop (𝓝 R)) :
    L = Complex.exp (Complex.I*x) * R := by
  simp only [xiSegment_reflect a he hd] at hl
  exact tendsto_nhds_unique hl (hr.const_mul _)

def zeroWave (a : ℝ) (F : ℝ → ℝ) (ρ x : ℂ) :=
  phaseWeight a (deriv F) ρ * Complex.exp (Complex.I*ρ*x)

theorem zeroWave_pair (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (ρ x : ℂ) :
    zeroWave a F ρ x + zeroWave a F (1-ρ) x =
    phaseWeight a (deriv F) ρ *
      (Complex.exp (Complex.I*ρ*x) - Complex.exp (Complex.I*(1-ρ)*x)) := by
  unfold zeroWave
  rw [odd_phase_weight a he hd]
  ring

theorem zeroWave_pair_test (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (ρ : ℂ) (hi : ρ.im ≠ 0) :
    (zeroWave a F ρ 1 + zeroWave a F (1-ρ) 1 =
     zeroWave a F ρ 0 + zeroWave a F (1-ρ) 0) ↔ phaseWeight a (deriv F) ρ = 0 := by
  have hne : Complex.exp (Complex.I*ρ) ≠ Complex.exp (Complex.I*(1-ρ)) := by
    intro h
    have ht := congrArg (fun z : ℂ => ‖z‖) h
    dsimp only at ht
    rw [Complex.norm_exp, Complex.norm_exp, Real.exp_injective.eq_iff] at ht
    simp [Complex.mul_re] at ht
    apply hi
    linarith
  rw [zeroWave_pair a he hd, zeroWave_pair a he hd]
  simp only [mul_one, mul_zero, sub_self, mul_eq_zero, sub_eq_zero, or_iff_left hne]

/-- Reflected nontrivial zeros are available independently of RH. -/
theorem xi_zero_reflected (ρ : ℂ) (hz : entireXi ρ = 0) : entireXi (1-ρ) = 0 := by
  have h : entireXi (1-ρ) = entireXi ρ := by
    rw [entireXi, completedRiemannZeta₀_one_sub, entireXi]
    ring
  exact h.trans hz

/-- Test (5.3) on an arbitrary family of actual xi zeros, with repetitions
    allowed. HasSum is a hypothesis, not a contour convergence claim. -/
theorem xi_remainder_test {ι : Type} (a : ℝ) (F : ℝ → ℝ) (ρ : ι → ℂ)
    (A M : ℂ → ℂ)
    (hs : ∀ x, HasSum (fun j => zeroWave a F (ρ j) x) (A x - M x))
    (x : ℂ) :
    M (1-x) = M x ↔
    HasSum (fun j => zeroWave a F (ρ j) (1-x) - zeroWave a F (ρ j) x)
      (A (1-x) - A x) := by
  have h := (hs (1-x)).sub (hs x)
  constructor
  · intro hm
    rw [hm, show A (1-x) - M x - (A x - M x) = A (1-x) - A x by ring] at h
    exact h
  · intro ht
    have he := h.unique ht
    linear_combination -he

/-- Conditional cancellation under (5.7) with symmetry at the complex zeros.
    This mechanism kills every coefficient, not just the odd projection. -/
theorem xi_interpolation_cancel {ι : Type} (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (ρ : ι → ℂ) (hz : ∀ j, entireXi (ρ j) = 0)
    (A M : ℂ → ℂ) (ha : ∀ x, A (1-x) = A x)
    (hint : ∀ z, entireXi z = 0 → phaseWeight a (deriv F) z = A z)
    (hs : ∀ x, HasSum (fun j => zeroWave a F (ρ j) x) (A x - M x)) :
    (∀ j, phaseWeight a (deriv F) (ρ j) = 0) ∧
    (∀ x, M x = A x) ∧ (∀ x, M (1-x) = M x) := by
  have hk (j : ι) : phaseWeight a (deriv F) (ρ j) = 0 :=
    (phase_interpolation_obstruction a he hd A (ρ j) (ha _)
      (hint _ (hz j)) (hint _ (xi_zero_reflected _ (hz j)))).1
  have hm (x : ℂ) : M x = A x := by
    have h := hs x
    simp only [zeroWave, hk, zero_mul] at h
    exact (sub_eq_zero.mp (h.unique hasSum_zero)).symm
  exact ⟨hk, hm, fun x => by rw [hm, hm, ha]⟩

#print axioms xiPhase_reflect
#print axioms xiSegment_reflect
#print axioms xiSegment_limit
#print axioms zeroWave_pair
#print axioms zeroWave_pair_test
#print axioms xi_zero_reflected
#print axioms xi_remainder_test
#print axioms xi_interpolation_cancel
/-! Collective phase under the involution ρ ↦ 1 - conj ρ.
Each cutoff may contain repetitions. No reordering of limits is needed. -/
theorem phaseWeight_conj (a : ℝ) (F : ℝ → ℝ) (s : ℂ) :
    phaseWeight a F (conj s) = conj (phaseWeight a F s) := by
  have h (u : ℝ) : (F u : ℂ) * phaseWave (conj s) u =
      conj ((F u : ℂ) * phaseWave s u) := by
    unfold phaseWave
    rw [map_mul, ← Complex.exp_conj]
    simp [map_ofNat]
  unfold phaseWeight
  simp_rw [h]
  unfold intervalIntegral
  rw [map_sub, ← integral_conj, ← integral_conj]

def spatialPhase (x : ℝ) := Complex.exp ((x:ℂ)*Complex.I)

theorem zeroWave_partner (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) (ρ : ℂ) (x : ℝ) :
    zeroWave a F (1-conj ρ) x = -spatialPhase x * conj (zeroWave a F ρ x) := by
  unfold zeroWave spatialPhase
  rw [odd_phase_weight a he hd, phaseWeight_conj, map_mul, ← Complex.exp_conj,
    map_mul, map_mul, Complex.conj_I, Complex.conj_ofReal,
    show Complex.I*(1-conj ρ)*(x:ℂ) =
      (x:ℂ)*Complex.I + -Complex.I*conj ρ*(x:ℂ) by ring, Complex.exp_add]
  ring

def spectralCut (a : ℝ) (F : ℝ → ℝ) {n : ℕ} (ρ : Fin n → ℂ) (x : ℝ) :=
  ∑ j, zeroWave a F (ρ j) x

theorem spectralCut_phase (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) {n : ℕ} (ρ : Fin n → ℂ)
    (p : Equiv.Perm (Fin n)) (hp : ∀ j, ρ (p j) = 1-conj (ρ j)) (x : ℝ) :
    spectralCut a F ρ x = -spatialPhase x * conj (spectralCut a F ρ x) := by
  unfold spectralCut
  calc
    _ = ∑ j, zeroWave a F (ρ (p j)) x :=
      (Equiv.sum_comp p (fun j => zeroWave a F (ρ j) x)).symm
    _ = _ := by
      simp_rw [hp, zeroWave_partner a he hd]
      rw [map_sum, Finset.mul_sum]

/-- Each cutoff uses the same permutation for all spatial inputs. -/
theorem spectrum_limit_phase (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) {count : ℕ → ℕ} (ρ : ∀ k, Fin (count k) → ℂ)
    (p : ∀ k, Equiv.Perm (Fin (count k))) (hp : ∀ k j, ρ k (p k j) = 1-conj (ρ k j))
    (x : ℝ) (z : ℂ) (hz : Tendsto (fun k => spectralCut a F (ρ k) x) atTop (𝓝 z)) :
    z = -spatialPhase x * conj z := by
  have ht := (Complex.continuous_conj.continuousAt.tendsto.comp hz).const_mul
    (-spatialPhase x)
  have hh : (fun k => spectralCut a F (ρ k) x) =
      fun k => -spatialPhase x * conj (spectralCut a F (ρ k) x) :=
    funext fun k => spectralCut_phase a he hd (ρ k) (p k) (hp k) x
  exact tendsto_nhds_unique hz (by rw [hh]; exact ht)

theorem spatialPhase_separate (u : ℝ) (hu : Real.sin u ≠ 0) :
    spatialPhase (1/2+u) ≠ spatialPhase (1/2-u) := by
  intro h
  unfold spatialPhase at h
  rw [Complex.ofReal_add, Complex.ofReal_sub, add_mul, sub_mul, sub_eq_add_neg,
    Complex.exp_add, Complex.exp_add, mul_right_inj' (Complex.exp_ne_zero _)] at h
  have hi := congrArg Complex.im h
  rw [← neg_mul, ← Complex.ofReal_neg, Complex.exp_ofReal_mul_I_im,
    Complex.exp_ofReal_mul_I_im, Real.sin_neg] at hi
  apply hu
  linarith

theorem collective_balance_iff (u : ℝ) (hu : Real.sin u ≠ 0) (z w : ℂ)
    (hz : z = -spatialPhase (1/2+u) * conj z)
    (hw : w = -spatialPhase (1/2-u) * conj w) :
    z = w ↔ z = 0 ∧ w = 0 := by
  constructor
  · intro h
    subst w
    have h0 : (-spatialPhase (1/2+u) - -spatialPhase (1/2-u)) * conj z = 0 := by
      rw [sub_mul, ← hz, ← hw, sub_self]
    have hne := sub_ne_zero.mpr (neg_injective.ne (spatialPhase_separate u hu))
    have hc := (mul_eq_zero.mp h0).resolve_left hne
    have hzero : z = 0 := by simpa using hc
    exact ⟨hzero, hzero⟩
  · rintro ⟨rfl, rfl⟩
    rfl

/-- A symmetric A makes complex remainder balance equivalent to two
    collective zeros, without any spectral interpolation hypothesis. -/
theorem collective_remainder_iff (a : ℝ) (he : ∀ u, F (-u) = F u)
    (hd : Differentiable ℝ F) {count : ℕ → ℕ} (ρ : ∀ k, Fin (count k) → ℂ)
    (p : ∀ k, Equiv.Perm (Fin (count k))) (hp : ∀ k j, ρ k (p k j) = 1-conj (ρ k j))
    (A M : ℝ → ℂ) (u : ℝ) (hu : Real.sin u ≠ 0)
    (ha : A (1/2+u) = A (1/2-u))
    (hl : ∀ x : ℝ, Tendsto (fun k => spectralCut a F (ρ k) x) atTop (𝓝 (A x - M x))) :
    M (1/2+u) = M (1/2-u) ↔ M (1/2+u) = A (1/2+u) ∧ M (1/2-u) = A (1/2-u) := by
  have hs (x : ℝ) := spectrum_limit_phase a he hd ρ p hp x _ (hl x)
  have h := collective_balance_iff u hu _ _ (hs (1/2+u)) (hs (1/2-u))
  rw [ha, sub_right_inj, sub_eq_zero, sub_eq_zero] at h
  rw [ha]
  simpa only [eq_comm] using h

#print axioms phaseWeight_conj
#print axioms zeroWave_partner
#print axioms spectralCut_phase
#print axioms spectrum_limit_phase
#print axioms spatialPhase_separate
#print axioms collective_balance_iff
#print axioms collective_remainder_iff
/-- Real projection retains one degree of freedom at each sample. -/
theorem collective_real_value (x : ℝ) (z : ℂ)
    (hz : z = -spatialPhase x * conj z) (hx : 1 + Real.cos x ≠ 0) :
    z.re = -(Real.sin x * z.im) / (1 + Real.cos x) := by
  have h := congrArg Complex.re hz
  rw [spatialPhase, neg_mul, Complex.neg_re, Complex.mul_re, Complex.conj_re,
    Complex.conj_im, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im] at h
  rw [eq_div_iff hx]
  linarith

/-- Use the earlier first-refinement theorem for a real remainder only.
    The phase condition can come from finite cuts or their paired limit. -/
theorem collective_quarter_real {B : ℝ} (ha : 0 < a) (hm : OddMode a B rem)
    (A : ℝ → ℝ) (Z : ℝ → ℂ) (j : ℤ)
    (hz : ∀ x, Z x = -spatialPhase x * conj (Z x))
    (hs : ∀ x, A x = (Z x).re + rem x) :
    let u := refinedNode a (4*j+1) 2
    let x := 1/2+u
    let y := 1/2-u
    A x = A y → 1 + Real.cos x ≠ 0 → 1 + Real.cos y ≠ 0 →
    ((∀ v, oddAtHalf rem v = 0) ↔
      Real.sin x * (Z x).im / (1 + Real.cos x) =
      Real.sin y * (Z y).im / (1 + Real.cos y)) := by
  intro u x y hA hx hy
  rw [hs x, hs y, collective_real_value x _ (hz x) hx,
    collective_real_value y _ (hz y) hy, neg_div, neg_div] at hA
  rw [quarter_detect ha hm j]
  change (rem x - rem y) / 2 = 0 ↔ _
  constructor <;> intro h <;> linarith

#print axioms collective_real_value
#print axioms collective_quarter_real
/-! Smooth multiplier on the 2a-lattice. E can be a Gaussian or a tapered window. -/
def smoothN (a : ℝ) (E : ℝ → ℝ) (x : ℝ) :=
  -E (phase2 a x) * Real.sin (a*x) * Real.sin (a*(1-x)) / (1 + Real.cos a)

theorem smoothN_product (a : ℝ) (E : ℝ → ℝ) (x : ℝ)
    (hp : Real.sin (a*x) ≠ 0) (hn : Real.sin (a*(1-x)) ≠ 0)
    (hc : 1 + Real.cos a ≠ 0) :
    normalized2 a (smoothN a E) x =
    -E (phase2 a x) * (Real.cos (phase2 a x) + Real.cos a) / (2*(1+Real.cos a)) := by
  have h : Real.cos (phase2 a x) + Real.cos a =
      2*Real.cos (a*x)*Real.cos (a*(1-x)) := by
    calc
      _ = Real.cos (a*x-a*(1-x)) + Real.cos (a*x+a*(1-x)) := by
        unfold phase2; congr 2 <;> ring
      _ = _ := by rw [Real.cos_sub, Real.cos_add]; ring
  rw [h]
  simp only [normalized2, smoothN, bareReal, factor, Real.tan_eq_sin_div_cos, inv_div]
  field_simp


theorem smoothN_midpoint (a : ℝ) (E : ℝ → ℝ) (hE : E 0 = 1)
    (hs : Real.sin (a/2) ≠ 0) (hc : 1+Real.cos a ≠ 0) :
    normalized2 a (smoothN a E) (1/2) = -1/2 := by
  rw [smoothN_product a E _ (by rwa [show a*(1/2) = a/2 by ring])
    (by rwa [show a*(1-1/2) = a/2 by ring]) hc,
    show phase2 a (1/2) = 0 by unfold phase2; ring, hE, Real.cos_zero]
  field_simp

/-- Real contribution of frequencies 1/2 ± it with coefficients ∓iw. -/
def pairSize (t x : ℝ) :=
  Real.sin (x/2) * (Real.exp (t*x) - Real.exp (-(t*x)))

theorem imaginary_pair_real (t w x : ℝ) :
    (-Complex.I * (w:ℂ) * Complex.exp (Complex.I*line t*x) +
      Complex.I * (w:ℂ) * Complex.exp (Complex.I*line (-t)*x)).re = -w * pairSize t x := by
  have he (v : ℝ) : (Complex.exp (Complex.I*line v*x)).im =
      Real.exp (-(v*x)) * Real.sin (x/2) := by
    rw [Complex.exp_im]
    simp [Complex.mul_re, Complex.mul_im, div_eq_mul_inv, mul_comm]
  simp only [Complex.add_re, Complex.mul_re]
  rw [he t, he (-t)]
  simp [Complex.mul_im, pairSize]
  ring

theorem pairSize_strict (ht : 0 < t) {x y : ℝ} (hy : 0 ≤ y) (hxy : y < x)
    (hx : x < π) : pairSize t y < pairSize t x := by
  have hs : Real.sin (y/2) < Real.sin (x/2) :=
    Real.strictMonoOn_sin ⟨by linarith [Real.pi_pos], by linarith⟩
      ⟨by linarith [Real.pi_pos], by linarith⟩ (by linarith)
  have hp := Real.sin_pos_of_pos_of_lt_pi (show 0 < x/2 by linarith)
    (by linarith [Real.pi_pos])
  have hty : 0 ≤ t*y := mul_nonneg ht.le hy
  have hm := mul_lt_mul_of_pos_left hxy ht
  have hn : 0 ≤ Real.exp (t*y) - Real.exp (-(t*y)) :=
    sub_nonneg.mpr (Real.exp_le_exp.mpr (by linarith))
  unfold pairSize
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right hs.le hn)
    (mul_lt_mul_of_pos_left (sub_lt_sub (Real.exp_lt_exp.mpr hm)
      (Real.exp_lt_exp.mpr (neg_lt_neg hm))) hp)

theorem pairSize_gap (ht : 0 < t) {x y : ℝ} (hxy : |y| < x) (hx : x < π) :
    pairSize t y < pairSize t x := by
  have h := pairSize_strict ht (abs_nonneg y) hxy hx
  rcases le_total 0 y with h0 | h0
  · rwa [abs_of_nonneg h0] at h
  · rw [abs_of_nonpos h0] at h
    have he : pairSize t (-y) = pairSize t y := by
      simp only [pairSize, neg_div, Real.sin_neg, mul_neg, neg_neg]
      ring
    rwa [he] at h

/-- Positive mixture of three Gaussian frequency profiles on the critical line. -/
def gaussianMass (a σ t : ℝ) :=
  Real.cos a * Real.exp (-(σ*t)^2/2) +
  (Real.exp (-(σ*(t-1))^2/2) + Real.exp (-(σ*(t+1))^2/2))/2

theorem gaussianMass_pos (ha : 0 ≤ Real.cos a) (σ t : ℝ) :
    0 < gaussianMass a σ t := by
  unfold gaussianMass
  positivity

theorem calibrated_gap (ht : 0 < t) {w u : ℝ} (hw : 0 < w) (hu : 0 < u)
    (hx : 1/2+u < π) :
    0 < w * (pairSize t (1/2+u) - pairSize t (1/2-u)) := by
  exact mul_pos hw (sub_pos.mpr (pairSize_gap ht (abs_lt.mpr ⟨by linarith, by linarith⟩) hx))

/-- An increasing sequence of cutoffs with one strictly positive gap cannot
    tend to zero. This does not assume convergence. -/
theorem gap_limit_ne_zero (g : ℕ → ℝ) (hg : Monotone g) (h0 : 0 < g 1) :
    ¬ Tendsto g atTop (𝓝 0) := by
  intro h
  have he := (h.eventually (gt_mem_nhds h0)).and (eventually_ge_atTop 1)
  obtain ⟨n, hn, hle⟩ := he.exists
  exact (not_lt_of_ge (hg hle)) hn

#print axioms smoothN_product
#print axioms smoothN_midpoint
#print axioms imaginary_pair_real
#print axioms pairSize_strict
#print axioms pairSize_gap
#print axioms gaussianMass_pos
#print axioms calibrated_gap
#print axioms gap_limit_ne_zero
/-- One mixing parameter balances two samples only when their two
    response vectors are linearly dependent. -/
theorem two_sample_mix (b p q r s : ℝ) (hp : b*p+(1-b)*q = 0)
    (hr : b*r+(1-b)*s = 0) : p*s-q*r = 0 := by
  linear_combination (s-r)*hp + (p-q)*hr

theorem tail_preserves_gap {g e B : ℝ} (hg : B < g) (he : |e| ≤ B) :
    0 < g + e := by
  linarith [(abs_le.mp he).1]

#print axioms two_sample_mix
#print axioms tail_preserves_gap
/-! Signed cell calibration in the phase u = 2ax-a. G is a freely chosen
    smooth taper, g its derivative. B is the regularized cotangent factor. -/
def cellB (a u : ℝ) := (Real.cos u + Real.cos a) / (1 + Real.cos a)
def cellD (a u : ℝ) := -Real.sin u / (1 + Real.cos a)

def cellPrimitive (a L : ℝ) (G : ℝ → ℝ) (u : ℝ) :=
  G u * cellB a u ^ 2 * (Real.sin (L*u) / L)

def cellCarrier (a L : ℝ) (G : ℝ → ℝ) (u : ℝ) :=
  G u * cellB a u * Real.cos (L*u)

def cellCorrection (a L : ℝ) (G g : ℝ → ℝ) (u : ℝ) :=
  (g u * cellB a u + 2 * G u * cellD a u) * (Real.sin (L*u) / L)

def cellEnvelope (a L : ℝ) (G g : ℝ → ℝ) (u : ℝ) :=
  cellCarrier a L G u + cellCorrection a L G g u

def signedN (a L : ℝ) (G g : ℝ → ℝ) := smoothN a (cellEnvelope a L G g)

theorem cell_midpoint (a L : ℝ) (G g : ℝ → ℝ) (h0 : G 0 = 1)
    (hs : Real.sin (a/2) ≠ 0) (hc : 1+Real.cos a ≠ 0) :
    normalized2 a (signedN a L G g) (1/2) = -1/2 := by
  refine smoothN_midpoint a _ ?_ hs hc
  simp [cellEnvelope, cellCarrier, cellCorrection, cellB, h0, div_self hc]

theorem cell_even (a L : ℝ) (G g : ℝ → ℝ) (he : ∀ u, G (-u) = G u)
    (ho : ∀ u, g (-u) = -g u) (u : ℝ) :
    cellEnvelope a L G g (-u) = cellEnvelope a L G g u := by
  simp only [cellEnvelope, cellCarrier, cellCorrection, cellB, cellD, he, ho,
    Real.cos_neg, Real.sin_neg, mul_neg]
  ring

theorem cell_sign (a L : ℝ) (G g : ℝ → ℝ) (hL : L ≠ 0)
    (hg : 0 < G (π/L)) (hb : 0 < cellB a (π/L)) :
    cellEnvelope a L G g (π/L) < 0 := by
  simp only [cellEnvelope, cellCarrier, cellCorrection, mul_div_cancel₀ _ hL,
    Real.sin_pi, Real.cos_pi, zero_div, mul_zero, add_zero, mul_neg_one]
  exact neg_neg_of_pos (mul_pos hg hb)

theorem cell_derivative (a L : ℝ) (G g : ℝ → ℝ) (hL : L ≠ 0)
    (hd : ∀ u, HasDerivAt G (g u) u) (u : ℝ) :
    HasDerivAt (cellPrimitive a L G) (cellB a u * cellEnvelope a L G g u) u := by
  have hb : HasDerivAt (cellB a) (cellD a u) u := by
    simpa only [cellB, cellD, mul_one] using
      (((hasDerivAt_id' u).cos.add_const (Real.cos a)).div_const (1+Real.cos a))
  have hw : HasDerivAt (fun v => Real.sin (L*v)/L) (Real.cos (L*u)) u := by
    simpa only [mul_one, mul_div_cancel_right₀ _ hL] using
      (((hasDerivAt_id' u).const_mul L).sin.div_const L)
  have h := ((hd u).mul (hb.pow 2)).mul hw
  convert h using 1
  unfold cellEnvelope cellCarrier cellCorrection
  norm_num
  ring

theorem cell_phase (ha : 0 < a) (n : ℤ) (m : ℕ) :
    phase2 a (1/2 + refinedNode a n m) = refinedNode (1/2) n m := by
  unfold phase2 refinedNode
  by_cases hm : m = 0
  · subst m
    simp
    ring
  · field_simp
    ring

theorem cell_node (a L : ℝ) (G : ℝ → ℝ) (n : ℤ) (m k : ℕ)
    (hm : 0 < m) (hk : L = (k:ℝ)*m) :
    cellPrimitive a L G (refinedNode (1/2) n m) = 0 := by
  have hp : L * refinedNode (1/2) n m = ((k*n : ℤ):ℝ)*π := by
    unfold refinedNode
    rw [hk]
    push_cast
    field_simp

  rw [cellPrimitive, hp, Real.sin_int_mul_pi, zero_div, mul_zero]

theorem cell_integral (a L : ℝ) (G g : ℝ → ℝ) (hL : L ≠ 0)
    (hd : ∀ u, HasDerivAt G (g u) u) (hg : Continuous g)
    (n j : ℤ) (m k : ℕ) (hm : 0 < m) (hk : L = (k:ℝ)*m) :
    (∫ u in refinedNode (1/2) n m..refinedNode (1/2) j m,
      cellB a u * cellEnvelope a L G g u) = 0 := by
  have hG : Continuous G := continuous_iff_continuousAt.mpr fun u => (hd u).continuousAt
  have hc : Continuous (fun u => cellB a u * cellEnvelope a L G g u) := by
    unfold cellEnvelope cellCarrier cellCorrection cellB cellD
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun u _ => cell_derivative a L G g hL hd u) (hc.intervalIntegrable _ _),
    cell_node a L G j m k hm hk, cell_node a L G n m k hm hk, sub_zero]

theorem cell_two_three (a : ℝ) (G g : ℝ → ℝ)
    (hd : ∀ u, HasDerivAt G (g u) u) (hg : Continuous g) (n : ℤ) :
    let f := fun u => cellB a u * cellEnvelope a 6 G g u
    (∫ u in refinedNode (1/2) n 2..refinedNode (1/2) (n+1) 2, f u) = 0 ∧
    (∫ u in refinedNode (1/2) n 3..refinedNode (1/2) (n+1) 3, f u) = 0 := by
  exact ⟨cell_integral a 6 G g (by norm_num) hd hg n (n+1) 2 3 (by norm_num) (by norm_num),
    cell_integral a 6 G g (by norm_num) hd hg n (n+1) 3 2 (by norm_num) (by norm_num)⟩

theorem cell_compatibility (p q r s : ℝ) (h : p+q = 0) (h' : r+s = 0) :
    p*s-q*r = 0 ∧ ∀ b : ℝ, p ≠ 0 → p+b*q = 0 → b = 1 := by
  constructor
  · linear_combination s*h - q*h'
  · intro b hp hb
    apply mul_right_cancel₀ hp
    linear_combination b*h - hb

theorem all_cell_obstruction (P : ℝ → ℝ) (hc : Continuous P)
    (hn : ∀ n : ℤ, ∀ m : ℕ, 0 < m → P (refinedNode (1/2) n m) = 0)
    (hd : HasDerivAt P 1 0) : False := by
  have h : P = fun _ => 0 := refinement_unique (a := 1/2) (by norm_num) hc continuous_const hn
  rw [h] at hd
  have he := hd.unique (hasDerivAt_const (0:ℝ) (0:ℝ))
  norm_num at he

#print axioms cell_midpoint
#print axioms cell_even
#print axioms cell_sign
#print axioms cell_derivative
#print axioms cell_phase
#print axioms cell_node
#print axioms cell_integral
#print axioms cell_two_three
#print axioms cell_compatibility
#print axioms all_cell_obstruction
/-- Each shifted Gaussian difference has one sign for positive heights. -/
def gaussShift (σ t d : ℝ) :=
  Real.exp (-(σ*(t-d))^2/2) - Real.exp (-(σ*(t+d))^2/2)

theorem gaussShift_pos {σ d : ℝ} (hσ : 0 < σ) (ht : 0 < t) (hd : 0 < d) :
    0 < gaussShift σ t d := by
  apply sub_pos.mpr
  apply Real.exp_lt_exp.mpr
  nlinarith [show 0 < σ^2*t*d by positivity]

def signedMass (a L σ t : ℝ) :=
  (Real.cos a ^ 2 + 1/2) * gaussShift σ t L +
  Real.cos a * (gaussShift σ t (L-1) + gaussShift σ t (L+1)) +
  (gaussShift σ t (L-2) + gaussShift σ t (L+2))/4

theorem signedMass_pos {L σ : ℝ} (ha : 0 ≤ Real.cos a) (hL : 2 < L)
    (hσ : 0 < σ) (ht : 0 < t) : 0 < signedMass a L σ t := by
  have h0 := gaussShift_pos hσ ht (show 0 < L by linarith)
  have h1 := gaussShift_pos hσ ht (show 0 < L-1 by linarith)
  have h2 := gaussShift_pos hσ ht (show 0 < L+1 by linarith)
  have h3 := gaussShift_pos hσ ht (show 0 < L-2 by linarith)
  have h4 := gaussShift_pos hσ ht (show 0 < L+2 by linarith)
  unfold signedMass
  positivity

#print axioms gaussShift_pos
#print axioms signedMass_pos
/-! Transfer from two spatial measurements to two spectral measurements. -/
def detPair (p q r s : ℝ) := p*s-q*r

theorem exact_row_transfer (p q r s α β γ δ : ℝ) :
    detPair (α*p+β*r) (α*q+β*s) (γ*p+δ*r) (γ*q+δ*s) =
    detPair α β γ δ * detPair p q r s := by
  unfold detPair
  ring

/-- Two spatial columns summing to zero. e,f record the spectral response
    of their sum, so that they measure failure to preserve that relation. -/
theorem cell_transfer_defect (p q r s α β γ δ e f : ℝ)
    (h : p+q = 0) (h' : r+s = 0) :
    detPair (α*p+β*r) (α*q+β*s+e) (γ*p+δ*r) (γ*q+δ*s+f) =
      (α*p+β*r)*f - (γ*p+δ*r)*e := by
  unfold detPair
  have hz := (cell_compatibility p q r s h h').1
  linear_combination (α*δ-β*γ)*hz

theorem spectral_defect_iff (P Q R S : ℝ) :
    detPair P Q R S = 0 ↔ P*(R+S) = R*(P+Q) := by
  unfold detPair
  constructor <;> intro h <;> linear_combination h

theorem spectral_mix_iff (P Q R S : ℝ) (hq : Q ≠ 0) :
    (∃ b : ℝ, P+b*Q = 0 ∧ R+b*S = 0) ↔ detPair P Q R S = 0 := by
  unfold detPair
  constructor
  · rintro ⟨b,h,k⟩
    linear_combination S*h - Q*k
  · intro h
    refine ⟨-P/Q, ?_, ?_⟩
    · rw [div_mul_cancel₀ _ hq, add_neg_cancel]
    · field_simp
      linear_combination -h

theorem spatial_kernel_transfer_iff (p q r s P Q R S : ℝ) (hp : p ≠ 0)
    (h : p+q = 0) (h' : r+s = 0) :
    (∃ α β γ δ : ℝ, P = α*p+β*r ∧ Q = α*q+β*s ∧
      R = γ*p+δ*r ∧ S = γ*q+δ*s) ↔ P+Q = 0 ∧ R+S = 0 := by
  constructor
  · rintro ⟨α,β,γ,δ,rfl,rfl,rfl,rfl⟩
    constructor
    · linear_combination α*h + β*h'
    · linear_combination γ*h + δ*h'
  · rintro ⟨h1,h2⟩
    refine ⟨P/p,0,R/p,0,?_⟩
    rw [show q = -p by linarith, mul_neg, mul_neg,
      div_mul_cancel₀ _ hp, div_mul_cancel₀ _ hp]
    simp only [zero_mul, add_zero]
    exact ⟨trivial, by linarith, trivial, by linarith⟩

def modeSum {ι : Type} (I : Finset ι) (A U : ι → ℝ) :=
  ∑ i ∈ I, A i * U i

def crossMode {ι : Type} (A B U V : ι → ℝ) (i j : ι) :=
  (A i * B j - A j * B i) * (U i * V j - U j * V i)

/-- Finite Cauchy–Binet formula. Indices include repetitions if required. -/
theorem spectral_minor_sum {ι : Type} (I : Finset ι) (A B U V : ι → ℝ) :
    2 * detPair (modeSum I A U) (modeSum I A V) (modeSum I B U) (modeSum I B V) =
      ∑ i ∈ I, ∑ j ∈ I, crossMode A B U V i j := by
  have h (i j : ι) : crossMode A B U V i j =
      A i * U i * (B j * V j) - A i * V i * (B j * U j) +
      B i * V i * (A j * U j) - B i * U i * (A j * V j) := by
    unfold crossMode
    ring
  simp only [h, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.sum_mul, modeSum, detPair]
  ring

theorem crossMode_negative {ι : Type} (A B U V : ι → ℝ) (i j : ι)
    (hbi : 0 < B i) (hbj : 0 < B j) (hui : 0 < U i) (huj : 0 < U j)
    (ha : A i / B i < A j / B j) (hv : V i / U i < V j / U j) :
    crossMode A B U V i j < 0 := by
  unfold crossMode
  apply mul_neg_of_neg_of_pos
  · exact sub_neg.mpr ((div_lt_div_iff₀ hbi hbj).mp ha)
  · have h := (div_lt_div_iff₀ hui huj).mp hv
    exact sub_pos.mpr (by linarith)

theorem spectral_det_negative {ι : Type} (I : Finset ι) (A B U V : ι → ℝ)
    (h : ∀ i ∈ I, ∀ j ∈ I, crossMode A B U V i j ≤ 0)
    (k l : ι) (hk : k ∈ I) (hl : l ∈ I) (hne : crossMode A B U V k l < 0) :
    detPair (modeSum I A U) (modeSum I A V) (modeSum I B U) (modeSum I B V) < 0 := by
  have hrow (i : ι) (hi : i ∈ I) : (∑ j ∈ I, crossMode A B U V i j) ≤ 0 :=
    Finset.sum_nonpos (h i hi)
  have hstrict : (∑ j ∈ I, crossMode A B U V k j) < 0 := by
    have hh := Finset.sum_lt_sum (s := I) (f := crossMode A B U V k)
      (g := fun _ => (0:ℝ)) (h k hk) ⟨l,hl,hne⟩
    simpa using hh
  have hh := Finset.sum_lt_sum (s := I) (f := fun i => ∑ j ∈ I, crossMode A B U V i j)
    (g := fun _ => (0:ℝ)) hrow ⟨k,hk,hstrict⟩
  rw [Finset.sum_const_zero, ← spectral_minor_sum] at hh
  linarith

#print axioms exact_row_transfer
#print axioms cell_transfer_defect
#print axioms spectral_defect_iff
#print axioms spectral_mix_iff
#print axioms spatial_kernel_transfer_iff
#print axioms spectral_minor_sum
#print axioms crossMode_negative
#print axioms spectral_det_negative
/-- Stability of a strictly negative determinant under entrywise tails. -/
theorem determinant_tail_bound {M ε : ℝ} (p q r s u v w z : ℝ)
    (hp : |p| ≤ M) (hq : |q| ≤ M) (hr : |r| ≤ M) (hs : |s| ≤ M)
    (hu : |u| ≤ ε) (hv : |v| ≤ ε) (hw : |w| ≤ ε) (hz : |z| ≤ ε) :
    |detPair (p+u) (q+v) (r+w) (s+z) - detPair p q r s| ≤ 4*M*ε+2*ε^2 := by


  have prod (x y A B : ℝ) (hx : |x| ≤ A) (hy : |y| ≤ B) : |x*y| ≤ A*B := by
    rw [abs_mul]
    exact mul_le_mul hx hy (abs_nonneg _) ((abs_nonneg x).trans hx)
  have aux (x y i j : ℝ) (hx : |x| ≤ M) (hy : |y| ≤ M) (hi : |i| ≤ ε) (hj : |j| ≤ ε) :
      |x*j + y*i + i*j| ≤ M*ε + M*ε + ε*ε := by
    exact (abs_add_le _ _).trans (add_le_add
      ((abs_add_le _ _).trans (add_le_add (prod _ _ _ _ hx hj) (prod _ _ _ _ hy hi)))
      (prod _ _ _ _ hi hj))
  rw [show detPair (p+u) (q+v) (r+w) (s+z) - detPair p q r s =
    (p*z+s*u+u*z) - (q*w+r*v+v*w) by unfold detPair; ring]
  have h := (abs_sub _ _).trans (add_le_add (aux p s u z hp hs hu hz) (aux q r v w hq hr hv hw))
  linarith

#print axioms determinant_tail_bound
/-! Interior weighted moments in the original finite phase window. -/
def interiorJ (L : ℝ) (W : ℝ → ℝ) (u : ℝ) := W u * (Real.sin (L*u) / L)

theorem finite_interior_parts (a : ℝ) (J : ℝ → ℝ)
    (hd : Differentiable ℝ J) (hd' : Differentiable ℝ (deriv J))
    (hc : Continuous (deriv (deriv J))) (s : ℂ) :
    phaseWeight a (deriv (deriv J)) s =
      ((deriv J a : ℝ) : ℂ)*phaseWave s a -
      ((deriv J (-a) : ℝ) : ℂ)*phaseWave s (-a) +
      (s-1/2)*((J a : ℂ)*phaseWave s a - (J (-a) : ℂ)*phaseWave s (-a)) +
      (s-1/2)^2 * phaseWeight a J s := by
  rw [phase_weight_parts a hd' hc, phase_weight_parts a hd hd'.continuous]
  ring

theorem finite_interior_zero_iff (a : ℝ) (J : ℝ → ℝ)
    (hd : Differentiable ℝ J) (hd' : Differentiable ℝ (deriv J))
    (hc : Continuous (deriv (deriv J)))
    (hp : J a = 0) (hn : J (-a) = 0)
    (hp' : deriv J a = 0) (hn' : deriv J (-a) = 0)
    (s : ℂ) (hs : s ≠ 1/2) :
    phaseWeight a (deriv (deriv J)) s = 0 ↔ phaseWeight a J s = 0 := by
  rw [finite_interior_parts a J hd hd' hc, hp, hn, hp', hn']
  simp only [Complex.ofReal_zero, zero_mul, sub_zero, mul_zero, zero_add, mul_eq_zero, or_iff_right (pow_ne_zero 2 (sub_ne_zero.mpr hs))]

theorem interior_line_im (a L : ℝ) (W : ℝ → ℝ) (hw : Continuous W) :
    (phaseWeight a (interiorJ L W) (line L)).im =
      -((∫ u in -a..a, W u * Real.sin (L*u)^2) / L) := by
  let f := fun u : ℝ => ((interiorJ L W u : ℝ) : ℂ) * phaseWave (line L) u
  have hf : Continuous f := by
    unfold f interiorJ phaseWave
    fun_prop
  have he (u : ℝ) : Complex.imCLM (f u) = -(W u * Real.sin (L*u)^2 / L) := by
    have hi : (phaseWave (line L) u).im = -Real.sin (L*u) := by
      rw [phaseWave, show (1/2-line L)*(u:ℂ) = ((↑(-(L*u)) : ℂ)*Complex.I) by
        unfold line
        push_cast
        ring, Complex.exp_ofReal_mul_I_im, Real.sin_neg]
    change (((interiorJ L W u : ℝ) : ℂ) * phaseWave (line L) u).im = _
    rw [Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, hi, interiorJ]
    ring
  change Complex.imCLM (∫ u in -a..a, f u) = _
  rw [← Complex.imCLM.intervalIntegral_comp_comm (hf.intervalIntegrable _ _)]
  simp_rw [he]
  rw [intervalIntegral.integral_neg, intervalIntegral.integral_div]

theorem interior_resonance (ha : 0 < a) {L : ℝ} (hL : 0 < L)
    (W : ℝ → ℝ) (hw : Continuous W) (hn : ∀ u, 0 ≤ W u)
    (hx : π/(2*L) ≤ a) (hp : 0 < W (π/(2*L))) :
    phaseWeight a (interiorJ L W) (line L) ≠ 0 := by
  have hg : Continuous (fun u : ℝ => W u * Real.sin (L*u)^2) := by fun_prop
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (f := fun _ : ℝ => (0:ℝ)) (g := fun u => W u * Real.sin (L*u)^2)
    (show -a < a by linarith) continuousOn_const hg.continuousOn
    (fun u _ => mul_nonneg (hn u) (sq_nonneg _))
    ⟨π/(2*L), ⟨by linarith [show 0 < π/(2*L) by positivity], hx⟩, by
      dsimp only
      rw [show L*(π/(2*L)) = π/2 by field_simp, Real.sin_pi_div_two, one_pow, mul_one]
      exact hp⟩
  simp only [intervalIntegral.integral_zero] at h
  intro hz
  have hi := interior_line_im a L W hw
  rw [hz, Complex.zero_im] at hi
  exact (neg_lt_zero.mpr (div_pos h hL)).ne hi.symm

/-- At two heights the determinant separates into the sampling and
    response determinants. V denotes the total interior response. -/
theorem interior_two_modes (A B C D U V X Y : ℝ) :
    (A*U+C*X)*(B*V+D*Y)-(B*U+D*X)*(A*V+C*Y) =
    (A*D-C*B)*(U*Y-X*V) := by ring

theorem universal_transfer_iff {ι : Type} (A B U V : ι → ℝ) (t : ι)
    (hu : U t ≠ 0) (ha : ∀ z, z ≠ t → A t * B z - A z * B t ≠ 0) :
    (∀ z, (A t*U t+A z*U z)*(B t*V t+B z*V z) =
      (B t*U t+B z*U z)*(A t*V t+A z*V z)) ↔
    ∀ z, V z = V t / U t * U z := by
  constructor
  · intro h z
    by_cases he : z = t
    · rw [he, div_mul_cancel₀ _ hu]
    have hh := sub_eq_zero.mpr (h z)
    rw [interior_two_modes] at hh
    have hk := (mul_eq_zero.mp hh).resolve_left (ha z he)
    field_simp
    linear_combination hk
  · intro h z
    apply sub_eq_zero.mp
    rw [interior_two_modes, h z, show U t * (V t / U t * U z) - U z * V t = 0 by
      field_simp
      ring, mul_zero]

#print axioms finite_interior_parts
#print axioms finite_interior_zero_iff
#print axioms interior_line_im
#print axioms interior_resonance
#print axioms interior_two_modes
#print axioms universal_transfer_iff
/-! A zero-independent determinant solution on the finite window.
    The two components are scaled by -1/2 from the start. -/
def lockP (L u : ℝ) := -(Real.cos (L*u)^2)/2
def lockQ (L u : ℝ) := Real.sin (L*u)^2/2
def lockN (a L x : ℝ) :=
  -(Real.cos (2*L*phase2 a x)/2) * Real.tan (a*x) * Real.tan (a*(1-x))

theorem lock_product (a L x : ℝ) (hx : Real.tan (a*x) ≠ 0)
    (hy : Real.tan (a*(1-x)) ≠ 0) :
    normalized2 a (lockN a L) x = -(Real.cos (2*L*phase2 a x)/2) := by
  unfold normalized2 lockN bareReal factor
  field_simp

theorem lock_components (L u : ℝ) :
    lockP L u + lockQ L u = -(Real.cos (2*L*u)/2) ∧
    lockP L u - lockQ L u = -1/2 := by
  unfold lockP lockQ
  rw [mul_assoc, Real.cos_two_mul]
  constructor <;> linarith [Real.sin_sq_add_cos_sq (L*u)]

theorem lock_cell_integral (L : ℝ) (hL : L ≠ 0) (n j : ℤ) (m k : ℕ)
    (hm : 0 < m) (hk : L = (k:ℝ)*m) :
    (∫ u in refinedNode (1/2) n m..refinedNode (1/2) j m,
      lockP L u + lockQ L u) = 0 := by
  let J := fun u : ℝ => -Real.sin (2*L*u)/(4*L)
  have hd (u : ℝ) : HasDerivAt J (lockP L u + lockQ L u) u := by
    rw [(lock_components L u).1]
    have h := ((((hasDerivAt_id' u).const_mul (2*L)).sin).neg).div_const (4*L)
    convert h using 1
    field_simp
    ring
  have hz (i : ℤ) : J (refinedNode (1/2) i m) = 0 := by
    have hp : 2*L*refinedNode (1/2) i m = ((2*k*i : ℤ):ℝ)*π := by
      unfold refinedNode
      rw [hk]
      push_cast
      field_simp

    unfold J
    rw [hp, Real.sin_int_mul_pi, neg_zero, zero_div]
  have hc : Continuous (fun u => lockP L u + lockQ L u) := by
    unfold lockP lockQ
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => hd u)
    (hc.intervalIntegrable _ _), hz, hz, sub_zero]

theorem lock_derivative (L : ℝ) : deriv (lockP L) = deriv (lockQ L) := by
  have h : lockP L = fun u => lockQ L u + (-1/2) := by
    funext u
    linarith [(lock_components L u).2]
  rw [h]
  funext u
  have hd : Differentiable ℝ (lockQ L) := by unfold lockQ; fun_prop
  exact ((hd u).hasDerivAt.add_const (-1/2)).deriv

theorem lock_spectral_weight (a L : ℝ) (s : ℂ) :
    phaseWeight a (deriv (lockP L)) s = phaseWeight a (deriv (lockQ L)) s := by
  rw [lock_derivative]

/-- Any two identical response rules for both columns give Pf = Re.
    The responses may include zero sums, projections, or finite cutoffs. -/
theorem lock_Pf_Re (a L : ℝ) (T₁ T₂ : (ℂ → ℂ) → ℝ) :
    let U := phaseWeight a (deriv (lockP L))
    let V := phaseWeight a (deriv (lockQ L))
    T₁ U * (T₂ U + T₂ V) = T₂ U * (T₁ U + T₁ V) := by
  dsimp only
  rw [lock_derivative]
  ring

theorem lock_mix_value {P b : ℝ} (hp : P ≠ 0) :
    P+b*P = 0 ↔ b = -1 := by
  constructor
  · intro h
    apply mul_right_cancel₀ hp
    linarith
  · intro h
    rw [h]
    ring

theorem lock_mix_silent (a L : ℝ) (s : ℂ) :
    phaseWeight a (deriv (fun u => lockP L u + (-1)*lockQ L u)) s = 0 := by
  have h : (fun u => lockP L u + (-1)*lockQ L u) = fun _ => (-1/2 : ℝ) := by
    funext u
    linarith [(lock_components L u).2]
  rw [h]
  simp [phaseWeight]

#print axioms lock_product
#print axioms lock_components
#print axioms lock_cell_integral
#print axioms lock_derivative
#print axioms lock_spectral_weight
#print axioms lock_Pf_Re
#print axioms lock_mix_value
#print axioms lock_mix_silent
/-! A relative quarter-turn in the L-phase, keeping the window fixed. -/
def lockTotal (L u : ℝ) := lockP L u + lockQ L u
def turnQ (L u : ℝ) := lockQ L (u + π/(2*L))
def rephasedLock (L u : ℝ) := lockP L u - turnQ L u + 1/2

theorem turn_lattice_step (ha : 0 < a) (L : ℕ) (hL : 0 < L) (x : ℝ) :
    phase2 a (x + refinedNode a 1 (2*L)) = phase2 a x + π/(2*(L:ℝ)) := by
  unfold phase2 refinedNode
  push_cast
  field_simp
  ring

theorem first_step_even_harmonic (k : ℕ) (u : ℝ) :
    lockQ (2*(k:ℝ)) (u+π/2) = lockQ (2*(k:ℝ)) u := by
  rw [lockQ, lockQ, show 2*(k:ℝ)*(u+π/2) = 2*(k:ℝ)*u + (k:ℝ)*π by ring,
    Real.sin_add_nat_mul_pi]
  rw [mul_pow, ← pow_mul, mul_comm k 2, pow_mul]
  norm_num

theorem turnQ_identity {L : ℝ} (hL : 0 < L) (u : ℝ) :
    turnQ L u = -lockP L u ∧ turnQ L u = 1/2-lockQ L u := by
  unfold turnQ lockQ lockP
  rw [show L*(u+π/(2*L)) = L*u+π/2 by field_simp, Real.sin_add_pi_div_two]
  constructor <;> linarith [Real.sin_sq_add_cos_sq (L*u)]

theorem turn_preserves_profile {L : ℝ} (hL : 0 < L) :
    rephasedLock L = lockTotal L := by
  funext u
  rw [rephasedLock, (turnQ_identity hL u).2, lockTotal]
  ring

theorem turn_plus_silent {L : ℝ} (hL : 0 < L) :
    (fun u => lockP L u + turnQ L u) = fun _ => 0 := by
  funext u
  rw [(turnQ_identity hL u).1, add_neg_cancel]

theorem turn_weight_neg (a : ℝ) {L : ℝ} (hL : 0 < L) (s : ℂ) :
    phaseWeight a (deriv (turnQ L)) s = -phaseWeight a (deriv (lockP L)) s := by
  have h : turnQ L = fun u => -lockP L u := funext fun u => (turnQ_identity hL u).1
  have hd : Differentiable ℝ (lockP L) := by unfold lockP; fun_prop
  have hh : deriv (turnQ L) = fun u => -deriv (lockP L) u := by
    rw [h]
    funext u
    exact (hd u).hasDerivAt.neg.deriv
  unfold phaseWeight
  rw [hh]
  simp only [Complex.ofReal_neg, neg_mul, intervalIntegral.integral_neg]

theorem lockTotal_deriv (L u : ℝ) :
    deriv (lockTotal L) u = L * Real.sin (2*L*u) := by
  have h : lockTotal L = fun v => -(Real.cos (2*L*v)/2) :=
    funext fun v => (lock_components L v).1
  have hd := ((((hasDerivAt_id' u).const_mul (2*L)).cos).div_const 2).neg
  change HasDerivAt (fun v : ℝ => -(Real.cos (2*L*v)/2)) _ u at hd
  rw [h, hd.deriv]
  ring

theorem rephased_nonzero (ha : 0 < a) {L : ℝ} (hL : 0 < L)
    (hx : π/(2*(2*L)) ≤ a) :
    phaseWeight a (deriv (rephasedLock L)) (line (2*L)) ≠ 0 := by
  have h : deriv (lockTotal L) = interiorJ (2*L) (fun _ => 2*L^2) := by
    funext u
    rw [lockTotal_deriv, interiorJ]
    field_simp

  rw [turn_preserves_profile hL, h]
  exact interior_resonance ha (by positivity) _ continuous_const
    (fun _ => by positivity) hx (by positivity)

/-- A common linear response cannot distinguish equal input derivatives. -/
theorem common_phase_iff (L : ℝ) (T : (ℝ → ℝ) → ℂ) :
    T (deriv (lockP L)) + T (deriv (lockQ L)) = 0 ↔ T (deriv (lockP L)) = 0 := by
  rw [lock_derivative, ← two_mul, mul_eq_zero, or_iff_right (by norm_num : (2:ℂ) ≠ 0)]

/-- The sum and difference together are an invertible change of coordinates. -/
theorem two_outputs (U V : ℂ) :
    ((U+V)+(U-V))/2 = U ∧ ((U+V)-(U-V))/2 = V := by
  constructor <;> ring

theorem matched_outputs (a L : ℝ) (s : ℂ) :
    let U := phaseWeight a (deriv (lockP L)) s
    let V := phaseWeight a (deriv (lockQ L)) s
    U-V = 0 ∧ U+V = 2*U := by
  dsimp only
  rw [lock_derivative, sub_self, two_mul]
  exact ⟨rfl,rfl⟩

#print axioms turn_lattice_step
#print axioms first_step_even_harmonic
#print axioms turnQ_identity
#print axioms turn_preserves_profile
#print axioms turn_plus_silent
#print axioms turn_weight_neg
#print axioms lockTotal_deriv
#print axioms rephased_nonzero
#print axioms common_phase_iff
#print axioms two_outputs
#print axioms matched_outputs
/-! Resonance is evaluated at frequency 2L. Its coefficient records La.
    The gamma height is evaluated at the recovered angle, not at 2L. -/
def resonanceWeight (a L : ℝ) :=
  phaseWeight a (deriv (rephasedLock L)) (line (2*L))

theorem resonance_real_zero (a : ℝ) {L : ℝ} (hL : 0 < L) :
    (resonanceWeight a L).re = 0 := by
  have he (u : ℝ) : lockTotal L (-u) = lockTotal L u := by
    simp [lockTotal, lockP, lockQ, mul_neg, Real.sin_neg, Real.cos_neg]
  have hd : Differentiable ℝ (lockTotal L) := by
    unfold lockTotal lockP lockQ
    fun_prop
  have h := odd_phase_weight a he hd (line (2*L))
  have hs : 1 - line (2*L) = conj (line (2*L)) := by
    apply Complex.ext <;> simp
    norm_num
  rw [hs, phaseWeight_conj] at h
  have hr := congrArg Complex.re h
  rw [Complex.conj_re, Complex.neg_re] at hr
  rw [resonanceWeight, turn_preserves_profile hL]
  linarith

theorem resonance_imag (a : ℝ) {L : ℝ} (hL : 0 < L) :
    (resonanceWeight a L).im = -L*a + Real.sin (4*L*a)/4 := by
  have h : deriv (lockTotal L) = interiorJ (2*L) (fun _ => 2*L^2) := by
    funext u
    rw [lockTotal_deriv, interiorJ]
    field_simp
  rw [resonanceWeight, turn_preserves_profile hL, h, interior_line_im _ _ _ continuous_const]
  let B := fun u : ℝ => L^2*u - L*Real.sin (4*L*u)/4
  have hd (u : ℝ) : HasDerivAt B (2*L^2 * Real.sin (2*L*u)^2) u := by
    have he := ((hasDerivAt_id' u).const_mul (L^2)).sub
      (((((hasDerivAt_id' u).const_mul (4*L)).sin).const_mul L).div_const 4)
    convert he using 1
    rw [show 4*L*u = 2*(2*L*u) by ring, Real.cos_two_mul]
    linear_combination 2*L^2 * (Real.sin_sq_add_cos_sq (2*L*u))
  have hc : Continuous (fun u : ℝ => 2*L^2 * Real.sin (2*L*u)^2) := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => hd u)
    (hc.intervalIntegrable _ _)]
  unfold B
  rw [mul_neg (4*L), Real.sin_neg]
  field_simp
  ring

theorem integer_pi_resonance {L : ℝ} (hL : 0 < L) (n : ℕ)
    (hn : L*a = (n:ℝ)*π) :
    resonanceWeight a L = -((n:ℂ)*π)*Complex.I := by
  have hsin : Real.sin (4*L*a) = 0 := by
    rw [mul_assoc, hn, show 4*((n:ℝ)*π) = ((↑(4*n : ℕ) : ℝ)*π) by push_cast; ring,
      Real.sin_nat_mul_pi]
  apply Complex.ext
  · rw [resonance_real_zero a hL]
    simp
  · rw [resonance_imag a hL, hsin, neg_mul, hn]
    simp

theorem third_cycle (m n : ℕ) (hm : 0 < m) (hn : m*(m+1) = 3*n) :
    resonanceWeight (π/3) ((m:ℝ)*(m+1)) = -((n:ℂ)*π)*Complex.I := by
  have he : (m:ℝ)*(m+1) = 3*(n:ℝ) := by exact_mod_cast hn
  apply integer_pi_resonance (by positivity)
  rw [he]
  ring

theorem ten_pi_resonance :
    resonanceWeight (π/3) 30 = -(10*π : ℂ)*Complex.I := by
  have h := third_cycle 5 10 (by norm_num) (by norm_num)
  norm_num at h ⊢
  exact h

theorem third_height : height (π/3) = 3 + √3 := by
  rw [height, c, show π/3/2 = π/6 by ring, Real.tan_pi_div_six, one_div, inv_inv]
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]

theorem third_height_ne_frequency (m : ℕ) :
    height (π/3) ≠ 2*((m:ℝ)*(m+1)) := by
  rw [third_height]
  have hr := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)
  have hn := Real.sqrt_nonneg (3:ℝ)
  rcases lt_or_ge m 2 with h | h
  · have hm : (m:ℝ) ≤ 1 := by exact_mod_cast (show m ≤ 1 by omega)
    have hp : 0 ≤ (m:ℝ) := by positivity
    nlinarith [show 1 < √3 by nlinarith]
  · have hm : (2:ℝ) ≤ m := by exact_mod_cast h
    nlinarith [show √3 < 2 by nlinarith]

def cycleAngle (L : ℝ) (n : ℕ) := (n:ℝ)*π/L

theorem cycle_angle_readout {L : ℝ} (hL : 0 < L) (n : ℕ) :
    -(resonanceWeight (cycleAngle L n) L).im / L = cycleAngle L n := by
  have h : L*cycleAngle L n = (n:ℝ)*π := by
    rw [cycleAngle, mul_div_cancel₀ _ hL.ne']
  rw [integer_pi_resonance hL n h]
  simp [cycleAngle]

theorem cycle_gamma_test {L : ℝ} (hL : 0 < L) (n : ℕ) (ht : 0 < t) :
    let x := -(resonanceWeight (cycleAngle L n) L).im / L
    x ∈ Ioo 0 π →
    ((height x = t ∧ riemannZeta (line t) = 0) ↔
      (L * principal t = (n:ℝ)*π ∧ C t = 0 ∧ D t = 0)) := by
  intro x hx
  rw [balance]
  have he : L*x = (n:ℝ)*π := by
    unfold x
    rw [cycle_angle_readout hL, cycleAngle, mul_div_cancel₀ _ hL.ne']
  constructor
  · rintro ⟨rfl, hz⟩
    exact ⟨by rw [inverse hx, he], hz⟩
  · rintro ⟨h,hz⟩
    have h' : principal t = x := mul_left_cancel₀ hL.ne' (h.trans he.symm)
    exact ⟨by rw [← h', roundtrip ht], hz⟩

#print axioms resonance_real_zero
#print axioms resonance_imag
#print axioms integer_pi_resonance
#print axioms third_cycle
#print axioms ten_pi_resonance
#print axioms third_height
#print axioms third_height_ne_frequency
#print axioms cycle_angle_readout
#print axioms cycle_gamma_test
/-- Positive consecutive products enumerate increasingly fine harmonic grids. -/
def cycleOrder (j : ℕ) : ℝ := ((j:ℝ)+1)*((j:ℝ)+2)
def cycleIndex (a : ℝ) (j : ℕ) := ⌊cycleOrder j*a/π⌋₊
def sampledAngle (a : ℝ) (j : ℕ) :=
  -(resonanceWeight (cycleAngle (cycleOrder j) (cycleIndex a j)) (cycleOrder j)).im /
    cycleOrder j

theorem order_pos (j : ℕ) : 0 < cycleOrder j := by unfold cycleOrder; positivity

theorem sampled_bounds (ha : 0 < a) (j : ℕ) :
    a - π / cycleOrder j ≤ sampledAngle a j ∧ sampledAngle a j ≤ a := by
  have hp := order_pos j
  have h₁ := Nat.floor_le (show 0 ≤ cycleOrder j*a/π by positivity)
  have h₂ := Nat.lt_floor_add_one (cycleOrder j*a/π)
  rw [sampledAngle, cycle_angle_readout hp, cycleAngle, cycleIndex]
  rw [le_div_iff₀ Real.pi_pos] at h₁
  rw [div_lt_iff₀ Real.pi_pos] at h₂
  constructor
  · rw [le_div_iff₀ hp, sub_mul, div_mul_cancel₀ _ hp.ne']
    linarith
  · rw [div_le_iff₀ hp]
    linarith

theorem sampled_angle_limit (ha : 0 < a) :
    Tendsto (sampledAngle a) atTop (𝓝 a) := by
  have hL : Tendsto cycleOrder atTop atTop := by
    refine tendsto_atTop_mono ?_ (show Tendsto (fun j : ℕ => (j:ℝ)) atTop atTop from tendsto_natCast_atTop_atTop)
    intro j
    unfold cycleOrder
    nlinarith [Nat.cast_nonneg (α := ℝ) j]
  have hl : Tendsto (fun j => a - π / cycleOrder j) atTop (𝓝 a) := by
    simpa using (tendsto_const_nhds (x := a)).sub
      ((tendsto_const_nhds (x := π)).div_atTop hL)
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le hl tendsto_const_nhds
    (fun j => (sampled_bounds ha j).1) (fun j => (sampled_bounds ha j).2)

theorem sampled_height_limit (ha : a ∈ Ioo 0 π) :
    Tendsto (fun j => height (sampledAngle a j)) atTop (𝓝 (height a)) := by
  have hs := (Real.sin_pos_of_pos_of_lt_pi (show 0 < a/2 by linarith [ha.1])
    (by linarith [ha.2, Real.pi_pos])).ne'
  have hc : ContinuousAt c a := by
    have he : c = fun x => Real.cos (x/2) / Real.sin (x/2) := by
      funext x
      rw [c, Real.tan_eq_sin_div_cos, inv_div]
    rw [he]
    exact (Real.continuous_cos.continuousAt.comp (continuousAt_id.div_const 2)).div
      (Real.continuous_sin.continuousAt.comp (continuousAt_id.div_const 2)) hs
  exact (hc.mul (hc.add continuousAt_const)).tendsto.comp (sampled_angle_limit ha.1)

theorem cycle_zero_limit_iff (ht : 0 < t) :
    Tendsto (fun j => riemannZeta (line (height (sampledAngle (principal t) j))))
      atTop (𝓝 0) ↔ riemannZeta (line t) = 0 := by
  have hh := sampled_height_limit (principal_mem ht)
  rw [roundtrip ht] at hh
  have hl : Continuous line := by unfold line; fun_prop
  have hn : line t ≠ 1 := by
    intro h
    have hr := congrArg Complex.re h
    rw [line_re, Complex.one_re] at hr
    norm_num at hr
  have hz : Tendsto (fun j => riemannZeta (line (height (sampledAngle (principal t) j))))
      atTop (𝓝 (riemannZeta (line t))) :=
    (differentiableAt_riemannZeta hn).continuousAt.tendsto.comp (hl.continuousAt.tendsto.comp hh)
  exact ⟨fun h => tendsto_nhds_unique hz h, fun h => by rwa [h] at hz⟩

#print axioms sampled_bounds
#print axioms sampled_angle_limit
#print axioms sampled_height_limit
#print axioms cycle_zero_limit_iff
theorem cycle_mid_angle (L : ℝ) (hL : 0 < L) (n : ℕ) :
    (cycleAngle L n + cycleAngle L (n+1))/2 = cycleAngle (2*L) (2*n+1) := by
  unfold cycleAngle
  push_cast
  field_simp
  ring

#print axioms cycle_mid_angle
/-! Successive cycle selection. The heat weights are additional structure.
The observable uses only integer modes, Mellin integration and the lattice height. -/
open HurwitzZeta

def cycleHeat (x : ℝ) : ℝ :=
  if 0 < x then ∑' k : ℤ, Real.exp (-π * (k : ℝ)^2 * x) else 0

theorem cycle_heat_eq (x : ℝ) : cycleHeat x = evenKernel 0 x := by
  by_cases hx : 0 < x
  · rw [cycleHeat, if_pos hx]
    simpa using (hasSum_int_evenKernel 0 hx).tsum_eq
  · rw [cycleHeat, if_neg hx, evenKernel_undef _ (le_of_not_gt hx)]

def heatWindow : ℝ → ℂ :=
  (Ioi 1).indicator (fun x => (cycleHeat x : ℂ) - 1) +
  (Ioo 0 1).indicator (fun x => (cycleHeat x : ℂ) - ↑(x ^ (-(1/2 : ℝ))))

theorem heat_window_eq : heatWindow = (hurwitzEvenFEPair 0).f_modif := by
  simp only [heatWindow, WeakFEPair.f_modif, hurwitzEvenFEPair, cycle_heat_eq,
    Function.comp_def, if_true, one_mul, smul_eq_mul, mul_one]

def heatScore (t : ℝ) : ℂ :=
  let s := line t
  s*(1-s)*(mellin heatWindow (s/2)/2)

theorem heat_score_identity (t : ℝ) :
    heatScore t = 1 - 2 * entireXi (line t) := by
  rw [heatScore, heat_window_eq, entireXi]
  change line t * (1-line t) * completedRiemannZeta₀ (line t) = _
  ring

theorem heat_score_one_iff (t : ℝ) :
    heatScore t = 1 ↔ riemannZeta (line t) = 0 := by
  have hp : 0 < (line t).re := by rw [line_re]; norm_num
  have h0 : line t ≠ 0 := by
    intro h
    rw [h, Complex.zero_re] at hp
    exact lt_irrefl _ hp
  have h1 : line t ≠ 1 := by
    intro h
    have he := congrArg Complex.re h
    rw [line_re, Complex.one_re] at he
    norm_num at he
  rw [heat_score_identity, entireXi_agrees h0 h1, riemannZeta_def_of_ne_zero h0]
  have hn := Complex.Gammaℝ_ne_zero_of_re_pos hp
  simp [sub_eq_self, mul_eq_zero, div_eq_zero_iff, h0, sub_ne_zero.mpr h1, hn]

def heatRefinement (a : ℝ) (j : ℕ) := heatScore (height (sampledAngle a j))

theorem heat_refinement_limit (ha : a ∈ Ioo 0 π) :
    Tendsto (heatRefinement a) atTop (𝓝 (heatScore (height a))) := by
  have hl : Continuous line := by unfold line; fun_prop
  have hc : Continuous heatScore := by
    rw [show heatScore = fun t => 1 - 2 * entireXi (line t) from funext heat_score_identity]
    exact continuous_const.sub (continuous_const.mul (entireXi_diff.continuous.comp hl))
  exact hc.continuousAt.tendsto.comp (sampled_height_limit ha)

theorem heat_successive_gap (ha : a ∈ Ioo 0 π) :
    Tendsto (fun j => heatRefinement a (j+1) - heatRefinement a j) atTop (𝓝 0) := by
  have h := heat_refinement_limit ha
  simpa [Function.comp_def] using (h.comp (tendsto_add_atTop_nat 1)).sub h

theorem heat_cycle_selection (ha : a ∈ Ioo 0 π) :
    Tendsto (heatRefinement a) atTop (𝓝 1) ↔ riemannZeta (line (height a)) = 0 := by
  rw [← heat_score_one_iff]
  have h := heat_refinement_limit ha
  exact ⟨fun h' => tendsto_nhds_unique h h', fun he => by rwa [he] at h⟩

#print axioms cycle_heat_eq
#print axioms heat_window_eq
#print axioms heat_score_identity
#print axioms heat_score_one_iff
#print axioms heat_refinement_limit
#print axioms heat_successive_gap
#print axioms heat_cycle_selection
/-! The extra local rule is a normalized second derivative on a cycle.
Take its refinement limit for each fixed mode before summing. -/
def cycleWave (k : ℤ) (u : ℝ) := Real.cos ((k:ℝ)*π*u)

theorem cycle_curvature (k : ℤ) (u : ℝ) :
    deriv (deriv (cycleWave k)) u = -((k:ℝ)*π)^2 * cycleWave k u := by
  have hd (v : ℝ) : HasDerivAt (fun y : ℝ => (k:ℝ)*π*y) ((k:ℝ)*π) v := by
    simpa using (hasDerivAt_id' v).const_mul ((k:ℝ)*π)
  have he : deriv (cycleWave k) =
      fun v => -Real.sin ((k:ℝ)*π*v) * ((k:ℝ)*π) := by
    funext v
    exact (hd v).cos.deriv
  rw [he, cycleWave]
  refine (((hd u).sin.neg).mul_const ((k:ℝ)*π)).deriv.trans ?_
  ring

def cycleSteps (k : ℤ) (x : ℝ) (N : ℕ) : ℝ :=
  (1 + (x * deriv (deriv (cycleWave k)) 0 / π) / N)^N

theorem cycle_steps_limit (k : ℤ) (x : ℝ) :
    Tendsto (cycleSteps k x) atTop (𝓝 (Real.exp (-π*(k:ℝ)^2*x))) := by
  have he : x * deriv (deriv (cycleWave k)) 0 / π = -π*(k:ℝ)^2*x := by
    rw [cycle_curvature, cycleWave, mul_zero, Real.cos_zero, mul_one]
    field_simp [Real.pi_ne_zero]
  unfold cycleSteps
  simp_rw [he]
  exact Real.tendsto_one_add_div_pow_exp _

theorem cycle_heat_reciprocal (x : ℝ) :
    cycleHeat x = 1 / x ^ (1/2 : ℝ) * cycleHeat (1/x) := by
  rw [cycle_heat_eq, cycle_heat_eq, evenKernel_functional_equation,
    evenKernel_eq_cosKernel_of_zero]

#print axioms cycle_curvature
#print axioms cycle_steps_limit
#print axioms cycle_heat_reciprocal

/-! Uniqueness under explicit extra hypotheses. -/
theorem cycle_heat_top : Tendsto cycleHeat atTop (𝓝 1) := by
  obtain ⟨p,hp,h⟩ := isBigO_atTop_evenKernel_sub 0
  have ht : Tendsto (fun x : ℝ => Real.exp (-p*x)) atTop (𝓝 0) := by
    simpa [Function.comp_def, neg_mul] using
      Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop hp)
  have hh := h.trans_tendsto ht
  rw [show cycleHeat = evenKernel 0 from funext cycle_heat_eq]
  simpa using hh.add (tendsto_const_nhds (x := (1:ℝ)))

def reciprocalHeat (H : ℝ → ℝ) : Prop :=
  ∀ x : ℝ, 0 < x → H x = 1 / √x * H (1/x)

theorem heat_dilate (b x : ℝ) (hb : 0 < b) (hx : 0 < x) :
    1 / √x * cycleHeat (b*(1/x)) = 1 / √b * cycleHeat (b⁻¹*x) := by
  rw [cycle_heat_reciprocal (b*(1/x)), ← Real.sqrt_eq_rpow,
    show b*(1/x) = b/x by ring, Real.sqrt_div hb.le,
    show 1/(b/x) = b⁻¹*x by field_simp]
  have hb' := (Real.sqrt_pos.2 hb).ne'
  have hx' := (Real.sqrt_pos.2 hx).ne'
  field_simp

theorem heat_scale_unique {b : ℝ} (hb : 0 < b)
    (hr : reciprocalHeat (fun x => cycleHeat (b*x))) : b = 1 := by
  have h := cycle_heat_top.comp (tendsto_id.const_mul_atTop hb)
  have h' := (cycle_heat_top.comp (tendsto_id.const_mul_atTop (inv_pos.mpr hb))).const_mul (1 / √b)
  have he : Tendsto (fun x => cycleHeat (b*x)) atTop (𝓝 ((1 / √b) * 1)) := by
    apply h'.congr'
    filter_upwards [eventually_gt_atTop (0:ℝ)] with x hx
    exact ((hr x hx).trans (heat_dilate b x hb hx)).symm
  have hs : 1 = (1 / √b) * 1 := tendsto_nhds_unique h he
  rw [mul_one, eq_div_iff (Real.sqrt_pos.2 hb).ne', one_mul] at hs
  nlinarith [Real.sq_sqrt hb.le]

def rateHeat (R : ℤ → ℝ) (x : ℝ) :=
  ∑' k : ℤ, Real.exp (-R k*x)

theorem rate_unique (R : ℤ → ℝ) (hp : 0 < R 1)
    (hscale : ∀ m k : ℤ, R (m*k) = (m:ℝ)^2 * R k)
    (hr : reciprocalHeat (rateHeat R)) (k : ℤ) :
    R k = π * (k:ℝ)^2 := by
  have he (m : ℤ) : R m = (m:ℝ)^2 * R 1 := by simpa using hscale m 1
  let b := R 1 / π
  have hb : 0 < b := div_pos hp Real.pi_pos
  have eq (x : ℝ) (hx : 0 < x) : rateHeat R x = cycleHeat (b*x) := by
    rw [cycleHeat, if_pos (mul_pos hb hx), rateHeat]
    apply tsum_congr
    intro m
    rw [he m]
    congr 1
    unfold b
    field_simp [Real.pi_ne_zero]
  have h : b = 1 := by
    apply heat_scale_unique hb
    intro x hx
    change cycleHeat (b*x) = 1 / √x * cycleHeat (b*(1/x))
    rw [← eq x hx, ← eq _ (by positivity)]
    exact hr x hx
  have ho : R 1 = π := (div_eq_one_iff_eq Real.pi_ne_zero).mp h
  rw [he k, ho, mul_comm]

theorem character_exp (W : ℂ → ℂ) (hw : W 0 = 1)
    (hm : ∀ s t, W (s+t) = W s * W t)
    {d : ℝ} (hd : HasDerivAt W (d:ℂ) 0) (s : ℂ) :
    W s = Complex.exp ((d:ℂ)*s) := by
  have h (z : ℂ) : HasDerivAt W (W z * (d:ℂ)) z := by
    have hz : HasDerivAt W (d:ℂ) (z-z) := by rwa [sub_self]
    have h1 := (hz.const_mul (W z)).comp (h := fun t : ℂ => t-z) z
      (show HasDerivAt (fun t : ℂ => t-z) 1 z from (hasDerivAt_id' z).sub_const z)
    simpa [Function.comp_def, ← hm, show ∀ t : ℂ, z + (t-z) = t by intro t; ring] using h1
  let F (z : ℂ) := W z * Complex.exp (-(d:ℂ)*z)
  have hf (z : ℂ) : HasDerivAt F 0 z := by
    have he := (h z).mul (((hasDerivAt_id' z).const_mul (-(d:ℂ))).cexp)
    convert he using 1
    ring
  have hz := is_const_of_deriv_eq_zero (fun z => (hf z).differentiableAt)
    (fun z => (hf z).deriv) s 0
  simpa [F, hw, neg_mul, Complex.exp_neg, ← div_eq_mul_inv,
    div_eq_one_iff_eq (Complex.exp_ne_zero _)] using hz

theorem mellin_weight_unique {x : ℝ} (hx : 0 < x) (W : ℂ → ℂ) (hw : W 0 = 1)
    (hm : ∀ s t, W (s+t) = W s * W t)
    (hd : ∃ d : ℝ, HasDerivAt W (d:ℂ) 0)
    (hr : ∀ s, W s * W (1-s) = (↑(√x) : ℂ)) (s : ℂ) :
    W s / (x:ℂ) = (x:ℂ) ^ (s/2-1) := by
  obtain ⟨d,hd⟩ := hd
  have he := hr 0
  rw [hw, one_mul, sub_zero, character_exp W hw hm hd, mul_one, ← Complex.ofReal_exp,
    Complex.ofReal_inj] at he
  have hlog : Real.log x = 2*d := by
    calc
      Real.log x = Real.log ((Real.exp d)^2) := by rw [he, Real.sq_sqrt hx.le]
      _ = 2*d := by rw [Real.log_pow, Real.log_exp]; norm_num
  have hn : (x:ℂ) ≠ 0 := by exact_mod_cast hx.ne'
  rw [character_exp W hw hm hd, Complex.cpow_sub _ _ hn, Complex.cpow_one,
    Complex.cpow_def_of_ne_zero hn, ← Complex.ofReal_log hx.le, hlog]
  push_cast
  ring_nf

/-- A normalized two-scale mixture retains the same reciprocal symmetry. -/
def mixedHeat (x : ℝ) := (2 * cycleHeat (4*x) + cycleHeat ((4:ℝ)⁻¹*x))/3

theorem mixed_heat_reciprocal : reciprocalHeat mixedHeat := by
  intro x hx
  have h := heat_dilate 4 x (by norm_num) hx
  have g := heat_dilate (4⁻¹) x (by norm_num) hx
  rw [Real.sqrt_inv, inv_inv] at g
  have hs : √(4:ℝ) = 2 := by nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 4 by norm_num), Real.sqrt_nonneg 4]
  rw [hs] at h g
  unfold mixedHeat
  linear_combination -(2/3)*h - (1/3)*g

theorem mixed_heat_top : Tendsto mixedHeat atTop (𝓝 1) := by
  have h := cycle_heat_top.comp (tendsto_id.const_mul_atTop (by norm_num : (0:ℝ)<4))
  have g := cycle_heat_top.comp (tendsto_id.const_mul_atTop (by norm_num : (0:ℝ)<4⁻¹))
  have e : (2*(1:ℝ)+1)/3 = 1 := by norm_num
  simpa only [mixedHeat, Function.comp_def, id_eq, e] using
    ((h.const_mul 2).add g).div_const 3

def bentExponent (s : ℂ) := s/2 + s*(1-s)*(2*s-1)

theorem bent_reflection (s : ℂ) :
    bentExponent s + bentExponent (1-s) = 1/2 := by unfold bentExponent; ring

theorem bent_not_additive :
    bentExponent 0 = 0 ∧ bentExponent 1 = 1/2 ∧
    bentExponent (1+1) ≠ bentExponent 1 + bentExponent 1 := by
  norm_num [bentExponent]

theorem bent_weight_reflection {x : ℝ} (hx : 0 < x) (s : ℂ) :
    (x:ℂ)^bentExponent s * (x:ℂ)^bentExponent (1-s) = (x:ℂ)^(1/2 : ℂ) := by
  have hn : (x:ℂ) ≠ 0 := by exact_mod_cast hx.ne'
  rw [← Complex.cpow_add _ _ hn, bent_reflection]

/-- The grid spacing in normalized coordinates is independent of a. -/
theorem phase_grid_shift (ha : 0 < a) (m : ℕ) (x : ℝ) :
    phase2 a (x + 1/(2*a*m)) = phase2 a x + 1/(m:ℝ) := by
  unfold phase2
  by_cases hm : (m:ℝ) = 0
  · simp [hm]
  field_simp
  ring

theorem symmetric_stencil {l c₀ r : ℝ} (hs : l = r) (hc : l+c₀+r = 0)
    (u v w : ℝ) : l*u+c₀*v+r*w = r*(u-2*v+w) := by
  rw [hs, show c₀ = -2*r by linarith]
  ring

theorem normalized_generator (R : ℤ → ℝ) (hp : 0 < R 1)
    (hs : ∀ m k : ℤ, Real.exp (-R (m*k)) = Real.exp (-R k * (m:ℝ)^2))
    (hr : reciprocalHeat (rateHeat R)) (k : ℤ) (u : ℝ) :
    -R k * cycleWave k u = deriv (deriv (cycleWave k)) u / π := by
  have hscale (m k : ℤ) : R (m*k) = (m:ℝ)^2 * R k := by
    have h := Real.exp_injective (hs m k)
    linarith
  rw [rate_unique R hp hscale hr, cycle_curvature]
  field_simp [Real.pi_ne_zero]


def mixedMode (k : ℤ) (x : ℝ) :=
  (2*Real.exp (-π * (k:ℝ)^2 * (4*x)) +
    Real.exp (-π * (k:ℝ)^2 * ((4:ℝ)⁻¹*x)))/3

theorem mixed_refines (m k : ℤ) (x : ℝ) :
    mixedMode (m*k) x = mixedMode k ((m:ℝ)^2*x) := by
  unfold mixedMode
  push_cast
  ring_nf

theorem mixed_not_semigroup :
    mixedMode 1 1 * mixedMode 1 1 < mixedMode 1 (1+1) := by
  let u := -π * (1:ℝ)^2 * (4*1)
  let v := -π * (1:ℝ)^2 * ((4:ℝ)⁻¹*1)
  have h : Real.exp u < Real.exp v := Real.exp_lt_exp.mpr (by
    unfold u v
    linarith [Real.pi_pos])
  unfold mixedMode
  push_cast
  rw [show -π * (1:ℝ)^2 * (4*(1+1)) = u+u by unfold u; ring,
      show -π * (1:ℝ)^2 * ((4:ℝ)⁻¹*(1+1)) = v+v by unfold v; ring,
      Real.exp_add, Real.exp_add]
  change ((2*Real.exp u + Real.exp v)/3)*((2*Real.exp u + Real.exp v)/3) < _
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h.ne)]

theorem bent_weight_differs :
    (2:ℂ)^bentExponent 2 ≠ (2:ℂ)^((2:ℂ)/2) := by
  rw [show bentExponent 2 = -(5:ℂ) by unfold bentExponent; norm_num,
    Complex.cpow_neg, Complex.cpow_ofNat, show (2:ℂ)/2 = 1 by norm_num, Complex.cpow_one]
  norm_num

theorem mixed_has_sum {x : ℝ} (hx : 0 < x) :
    HasSum (fun k : ℤ => mixedMode k x) (mixedHeat x) := by
  have h (y : ℝ) (hy : 0 < y) :
      HasSum (fun k : ℤ => Real.exp (-π*(k:ℝ)^2*y)) (cycleHeat y) := by
    rw [cycle_heat_eq]
    simpa using hasSum_int_evenKernel 0 hy
  exact (((h (4*x) (by positivity)).mul_left 2).add
    (h ((4:ℝ)⁻¹*x) (by positivity))).div_const 3

theorem heat_reciprocal_standard : reciprocalHeat cycleHeat := by
  intro x _
  rw [Real.sqrt_eq_rpow]
  exact cycle_heat_reciprocal x

/-- Only nonnegative times enter the semigroup law. -/
theorem mode_exponential (E : ℝ → ℝ) (hc : ContinuousOn E (Ici 0))
    (hp : ∀ x, 0 ≤ x → 0 < E x)
    (hm : ∀ x y, 0 ≤ x → 0 ≤ y → E (x+y) = E x * E y)
    (t : ℝ) (ht : 0 ≤ t) : E t = Real.exp (Real.log (E 1)*t) := by
  let g (x : ℝ) := Real.log (E x)
  have ha (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : g (x+y) = g x + g y := by
    unfold g
    rw [hm x y hx hy, Real.log_mul (hp x hx).ne' (hp y hy).ne']
  have h0 : g 0 = 0 := by linarith [show g 0 = g 0 + g 0 by simpa using ha 0 0 le_rfl le_rfl]
  let P (x : ℝ) := max x 0
  have hP (x : ℝ) : 0 ≤ P x := le_max_right _ _
  have hd (x : ℝ) : P x - P (-x) = x := by simp only [P, max_def]; split_ifs <;> linarith
  let A : ℝ →+ ℝ := {
    toFun := fun x => g (P x) - g (P (-x))
    map_zero' := by simp
    map_add' := by
      intro x y
      have e : P (x+y) + (P (-x)+P (-y)) = P (-(x+y)) + (P x + P y) := by
        linarith [hd x, hd y, hd (x+y)]
      have h := congrArg g e
      rw [ha _ _ (hP _) (add_nonneg (hP _) (hP _)), ha _ _ (hP _) (hP _),
        ha _ _ (hP _) (add_nonneg (hP _) (hP _)), ha _ _ (hP _) (hP _)] at h
      linarith }
  have hcg : Continuous (fun x => g (P x)) := by
    have he : Continuous (E ∘ P) := hc.comp_continuous (by unfold P; fun_prop) (fun x => hP x)
    exact he.log (fun x => (hp _ (hP x)).ne')
  have hca : Continuous A := hcg.sub (hcg.comp continuous_neg)
  have hv (x : ℝ) (hx : 0 ≤ x) : A x = g x := by
    change g (max x 0) - g (max (-x) 0) = g x
    rw [max_eq_left hx, max_eq_right (neg_nonpos.mpr hx), h0, sub_zero]
  have h := map_real_smul A hca t 1
  rw [smul_eq_mul, mul_one, smul_eq_mul, hv t ht, hv 1 zero_le_one, mul_comm] at h
  exact (Real.exp_log (hp t ht)).symm.trans (congrArg Real.exp h)


theorem cycle_damping_unique (E : ℤ → ℝ → ℝ)
    (hc : ∀ k, ContinuousOn (E k) (Ici 0))
    (hp : ∀ k x, 0 ≤ x → 0 < E k x)
    (hm : ∀ k x y, 0 ≤ x → 0 ≤ y → E k (x+y) = E k x * E k y)
    (hd : E 1 1 < 1)
    (hs : ∀ m k : ℤ, E (m*k) 1 = E k ((m:ℝ)^2))
    (hr : reciprocalHeat (fun x => ∑' k, E k x))
    (k : ℤ) (t : ℝ) (ht : 0 ≤ t) :
    E k t = Real.exp (-π * (k:ℝ)^2 * t) := by
  let R (n : ℤ) := -Real.log (E n 1)
  have hR : 0 < R 1 := neg_pos.mpr (Real.log_neg (hp 1 1 zero_le_one) hd)
  have he (n : ℤ) (x : ℝ) (hx : 0 ≤ x) : E n x = Real.exp (-R n*x) := by
    simpa only [R, neg_neg] using mode_exponential (E n) (hc n) (hp n) (hm n) x hx
  have hscale (m n : ℤ) : R (m*n) = (m:ℝ)^2 * R n := by
    have h := hs m n
    rw [he _ 1 zero_le_one, he _ _ (sq_nonneg _), Real.exp_eq_exp] at h
    linarith
  have hsum (x : ℝ) (hx : 0 < x) : rateHeat R x = ∑' n, E n x :=
    tsum_congr (fun n => (he n x hx.le).symm)
  have hr' : reciprocalHeat (rateHeat R) := by
    intro x hx
    rw [hsum x hx, hsum _ (by positivity)]
    exact hr x hx
  rw [he k t ht, rate_unique R hR hscale hr', neg_mul π]

#print axioms cycle_heat_top
#print axioms heat_dilate
#print axioms heat_scale_unique
#print axioms rate_unique
#print axioms character_exp
#print axioms mellin_weight_unique
#print axioms mixed_heat_reciprocal
#print axioms mixed_heat_top
#print axioms bent_reflection
#print axioms bent_not_additive
#print axioms bent_weight_reflection
#print axioms phase_grid_shift
#print axioms symmetric_stencil
#print axioms normalized_generator
#print axioms mixed_refines
#print axioms mixed_not_semigroup
#print axioms bent_weight_differs
#print axioms mixed_has_sum
#print axioms heat_reciprocal_standard
#print axioms mode_exponential
#print axioms cycle_damping_unique

/-! Integer subdivision, equal pieces and the extra clock calibration. -/
section EqualPieces
variable {K : Type*} [Field K]

def foldPieces (m : ℕ) (F : K → K) (x : K) := F (x / m) ^ m

theorem fold_mn (F : K → K) (m n : ℕ) :
    foldPieces m (foldPieces n F) = foldPieces (m*n) F := by
  funext x
  simp only [foldPieces, Nat.cast_mul, div_div, ← pow_mul]
  rw [Nat.mul_comm n m]

theorem adjacent_fixed (F : K → K) (x : K)
    (h : ∀ m : ℕ, 0 < m → foldPieces m F x = foldPieces (m+1) F x)
    (m : ℕ) (hm : 0 < m) : foldPieces m F x = F x := by
  induction m, hm using Nat.le_induction with
  | base => simp [foldPieces]
  | succ n hn ih => exact (h n hn).symm.trans ih

theorem integer_blocks [CharZero K] (F : K → K) (x : K) (m : ℕ) (hm : 0 < m)
    (h : foldPieces m F ((m:K)*x) = F ((m:K)*x)) :
    F ((m:K)*x) = F x ^ m := by
  have hn : (m:K) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  simpa only [foldPieces, mul_div_cancel_left₀ _ hn] using h.symm
end EqualPieces

def timeAdjacent (E : ℝ → ℝ) : Prop :=
  ∀ x, 0 ≤ x → ∀ m : ℕ, 0 < m → foldPieces m E x = foldPieces (m+1) E x

theorem time_from_adjacent (E : ℝ → ℝ) (hc : ContinuousOn E (Ici 0))
    (h0 : E 0 = 1) (ha : timeAdjacent E) (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    E (x+y) = E x * E y := by
  have h (m : ℕ) (u : ℝ) (hu : 0 ≤ u) : E (m*u) = E u ^ m := by
    by_cases hm : 0 < m
    · exact integer_blocks E u m hm (adjacent_fixed E _ (ha _ (by positivity)) m hm)
    · simp [show m = 0 by omega, h0]
  let q (z : ℝ) (n : ℕ) := (⌊z*n⌋₊:ℝ)/n
  have hq (z : ℝ) (hz : 0 ≤ z) : Tendsto (q z) atTop (𝓝 z) :=
    (tendsto_nat_floor_mul_div_atTop hz).comp tendsto_natCast_atTop_atTop
  have ht {z : ℝ} (hz : 0 ≤ z) {f : ℕ → ℝ} (hf : Tendsto f atTop (𝓝 z))
      (hp : ∀ n, 0 ≤ f n) : Tendsto (fun n => E (f n)) atTop (𝓝 (E z)) :=
    (hc z hz).tendsto.comp (tendsto_nhdsWithin_iff.mpr ⟨hf, Eventually.of_forall hp⟩)
  have hp (z : ℝ) (n : ℕ) : 0 ≤ q z n := by unfold q; positivity
  have hl := ht (add_nonneg hx hy) ((hq x hx).add (hq y hy))
    (fun n => add_nonneg (hp x n) (hp y n))
  have hr := (ht hx (hq x hx) (hp x)).mul (ht hy (hq y hy) (hp y))
  apply tendsto_nhds_unique hl
  apply hr.congr
  intro n
  have e (m l : ℕ) : E (m*(1/(n:ℝ))) * E (l*(1/(n:ℝ))) =
      E (m*(1/(n:ℝ)) + l*(1/(n:ℝ))) := by
    rw [← add_mul, ← Nat.cast_add, h _ _ (by positivity), h _ _ (by positivity),
      h _ _ (by positivity), pow_add]
  simpa [q, mul_one_div] using e ⌊x*n⌋₊ ⌊y*n⌋₊

def spectralAdjacent (W : ℂ → ℂ) : Prop :=
  ∀ z, ∀ m : ℕ, 0 < m → foldPieces m W z = foldPieces (m+1) W z

theorem spectral_from_adjacent (W : ℂ → ℂ) (h0 : W 0 = 1)
    (ha : spectralAdjacent W) {d : ℂ} (hd : HasDerivAt W d 0) (s t : ℂ) :
    W (s+t) = W s * W t := by
  have he (z : ℂ) : W z = Complex.exp (z*d) := by
    by_cases hz : z = 0
    · simp [hz,h0]
    have hv : Tendsto (fun n : ℕ => z / n) atTop (𝓝[≠] (0:ℂ)) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
      · simpa [Function.comp_def, div_eq_mul_inv] using
          ((Complex.continuous_ofReal.tendsto 0).comp tendsto_one_div_atTop_nhds_zero_nat).const_mul z
      · filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
        exact div_ne_zero hz (Nat.cast_ne_zero.mpr hn.ne')
    have hg : Tendsto (fun n : ℕ => (n:ℂ)*(W (z/n)-1)) atTop (𝓝 (z*d)) := by
      apply ((hd.tendsto_slope_zero.comp hv).const_mul z).congr'
      filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
      simp only [Function.comp_apply, zero_add, h0, smul_eq_mul]
      field_simp
    have hl := Complex.tendsto_one_add_pow_exp_of_tendsto (g := fun n => W (z/n)-1) hg
    refine tendsto_nhds_unique (show Tendsto (fun _ : ℕ => W z) atTop (𝓝 (W z)) from tendsto_const_nhds) ?_
    apply hl.congr'
    filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
    simpa [foldPieces, add_comm] using adjacent_fixed W z (ha z) n hn
  rw [he, he s, he t, add_mul, Complex.exp_add]


/-- One centered second difference applied to a squared phase displacement. -/
def squareResponse (u h : ℝ) := (u-h)^2 - 2*u^2 + (u+h)^2

theorem square_response (u h : ℝ) : squareResponse u h = 2*h^2 := by
  unfold squareResponse
  ring

theorem clock_from_cells {m h c : ℝ} (hm : m ≠ 0) (hh : h ≠ 0) (u : ℝ) :
    c * squareResponse u (h/m) = squareResponse u h ↔ c = m^2 := by
  rw [square_response, square_response]
  field_simp


theorem clock_mn (m n : ℝ) : (m*n)^2 = m^2*n^2 := mul_pow m n 2

theorem linear_clock_also_composes :
    (∀ m n : ℕ, ((m*n:ℕ):ℝ) = (m:ℝ)*n) ∧ (2:ℝ) ≠ 2^2 := by
  exact ⟨fun m n => Nat.cast_mul m n, by norm_num⟩

theorem fold_path_insufficient :
    (∀ m n : ℕ, foldPieces m (foldPieces n (fun x : ℝ => 1/(1+x^2))) =
      foldPieces (m*n) (fun x : ℝ => 1/(1+x^2))) ∧
    1/(1+(1+1:ℝ)^2) ≠ (1/(1+(1:ℝ)^2))*(1/(1+1^2)) := by
  exact ⟨fun m n => fold_mn _ m n, by norm_num⟩

/-- Nested subdivisions of the actual angular lattice. -/
theorem nested_nodes (a : ℝ) (i : ℤ) (m n : ℕ) :
    refinedNode a i m / (n:ℝ) = refinedNode a i (m*n) := by
  simp only [refinedNode, div_div, Nat.cast_mul, mul_assoc]

theorem embedded_node (a : ℝ) (i : ℤ) (m n : ℕ) (hn : 0 < n) :
    refinedNode a (i*n) (m*n) = refinedNode a i m := by
  rw [← nested_nodes]
  unfold refinedNode
  push_cast
  have he : (n:ℝ) ≠ 0 := by positivity
  rw [mul_right_comm (i:ℝ) (n:ℝ), mul_div_right_comm, mul_div_cancel_right₀ _ he]

/-- Start at level two. Squares and cubes together avoid choosing a complex root. -/
theorem first_from_two {K : Type*} [Field K] [CharZero K] (F : K → K) (x : K)
    (ha : ∀ y ∈ ({(2:K)*x, (3:K)*x} : Set K),
      ∀ m : ℕ, 2 ≤ m → foldPieces m F y = foldPieces (m+1) F y) :
    foldPieces 1 F x = foldPieces 2 F x := by
  have h (r : ℕ) (hr : r = 2 ∨ r = 3) :
      F x ^ r = (foldPieces 2 F x)^r := by
    have hy : (r:K)*x ∈ ({(2:K)*x, (3:K)*x} : Set K) := by
      rcases hr with rfl | rfl <;> simp
    have hstep := ha _ hy
    have he : foldPieces r F ((r:K)*x) = foldPieces (r*2) F ((r:K)*x) := by
      rcases hr with rfl | rfl
      · exact (hstep 2 le_rfl).trans (hstep 3 (by decide))
      · exact (hstep 3 (by decide)).trans ((hstep 4 (by decide)).trans (hstep 5 (by decide)))
    have hn : (r:K) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
    rw [← fold_mn] at he
    simpa only [foldPieces, mul_div_cancel_left₀ _ hn] using he
  have h2 := h 2 (Or.inl rfl)
  have h3 := h 3 (Or.inr rfl)
  rw [show foldPieces 1 F x = F x by simp [foldPieces]]
  by_cases hx : F x = 0
  · rw [hx] at h2 ⊢
    exact (sq_eq_zero_iff.mp (by simpa using h2.symm)).symm
  · apply mul_left_cancel₀ (pow_ne_zero 2 hx)
    rw [← pow_succ, h2, ← pow_succ, h3]

theorem time_from_two (E : ℝ → ℝ)
    (h : ∀ x, 0 ≤ x → ∀ m : ℕ, 2 ≤ m →
      foldPieces m E x = foldPieces (m+1) E x) : timeAdjacent E := by
  intro x hx m hm
  by_cases he : m = 1
  · subst m
    apply first_from_two
    intro y hy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hy
    rcases hy with rfl | rfl <;> exact h _ (by positivity)
  · exact h x hx m (by omega)

theorem spectral_from_two (W : ℂ → ℂ)
    (h : ∀ z, ∀ m : ℕ, 2 ≤ m → foldPieces m W z = foldPieces (m+1) W z) :
    spectralAdjacent W := by
  intro z m hm
  by_cases he : m = 1
  · subst m
    exact first_from_two W z (fun y _ => h y)
  · exact h z m (by omega)

/-- Exact transfer of a nonzero signed spatial row to two fold totals.
The weighted cancellation is an independent hypothesis. -/
def rowTransfer {K : Type*} [Field K] (F : K → K) (x : K) : Prop :=
  ∀ m : ℕ, 2 ≤ m → ∃ p q : K, p ≠ 0 ∧ p+q = 0 ∧
    p*foldPieces m F x + q*foldPieces (m+1) F x = 0

theorem row_transfer_iff {K : Type*} [Field K] (F : K → K) (x : K) :
    rowTransfer F x ↔ ∀ m : ℕ, 2 ≤ m → foldPieces m F x = foldPieces (m+1) F x := by
  constructor
  · intro h m hm
    obtain ⟨p,q,hp,he,hb⟩ := h m hm
    apply mul_left_cancel₀ hp
    linear_combination hb - foldPieces (m+1) F x * he
  · intro h m hm
    exact ⟨1,-1,one_ne_zero,by ring,by rw [h m hm]; ring⟩

theorem spatial_without_transfer :
    (1:ℝ)+(-1)=0 ∧ ¬ rowTransfer (fun x : ℝ => 1/(1+x^2)) 2 := by
  refine ⟨by norm_num, fun h => ?_⟩
  have he := (row_transfer_iff _ _).mp h 2 (by norm_num)
  norm_num [foldPieces] at he

theorem lattice_clock (ha : 0 < a) (m : ℕ) (hm : 0 < m) (x c : ℝ) :
    c * squareResponse (phase2 a x)
        (phase2 a (x+1/(2*a*m)) - phase2 a x) =
      squareResponse (phase2 a x) 1 ↔ c = (m:ℝ)^2 := by
  rw [phase_grid_shift ha, add_sub_cancel_left]
  exact clock_from_cells (by positivity) one_ne_zero _

theorem mellin_from_rows {x : ℝ} (hx : 0 < x) (W : ℂ → ℂ) (hw : W 0 = 1)
    (ha : ∀ z, rowTransfer W z) (hd : ∃ d : ℝ, HasDerivAt W (d:ℂ) 0)
    (hr : ∀ s, W s * W (1-s) = (↑(√x) : ℂ)) (s : ℂ) :
    W s / (x:ℂ) = (x:ℂ) ^ (s/2-1) := by
  apply mellin_weight_unique hx W hw _ hd hr s
  obtain ⟨d,h⟩ := hd
  exact spectral_from_adjacent W hw (spectral_from_two W (fun z => (row_transfer_iff W z).mp (ha z))) h

theorem damping_from_rows (E : ℤ → ℝ → ℝ)
    (hc : ∀ k, ContinuousOn (E k) (Ici 0))
    (hp : ∀ k x, 0 ≤ x → 0 < E k x)
    (hz : ∀ k, E k 0 = 1) (ha : ∀ k x, 0 ≤ x → rowTransfer (E k) x)
    (hd : E 1 1 < 1) (hzero : E 0 1 = 1)
    (clock : ℤ → ℝ)
    (hcal : ∀ m : ℤ, m ≠ 0 →
      clock m * squareResponse 0 (1/(m:ℝ)) = squareResponse 0 1)
    (hmode : ∀ m k : ℤ, m ≠ 0 → E (m*k) 1 = E k (clock m))
    (hr : reciprocalHeat (fun x => ∑' k, E k x))
    (k : ℤ) (t : ℝ) (ht : 0 ≤ t) :
    E k t = Real.exp (-π * (k:ℝ)^2 * t) := by
  refine cycle_damping_unique E hc hp ?_ hd ?_ hr k t ht
  · intro i
    exact time_from_adjacent _ (hc i) (hz i)
      (time_from_two _ (fun x hx => (row_transfer_iff _ _).mp (ha i x hx)))
  · intro m i
    by_cases hm : m = 0
    · simp [hm, hzero, hz]
    have he : clock m = (m:ℝ)^2 :=
      (clock_from_cells (by exact_mod_cast hm) one_ne_zero 0).mp (hcal m hm)
    rw [hmode m i hm, he]

#print axioms fold_mn
#print axioms adjacent_fixed
#print axioms integer_blocks
#print axioms time_from_adjacent
#print axioms spectral_from_adjacent
#print axioms square_response
#print axioms clock_from_cells
#print axioms clock_mn
#print axioms linear_clock_also_composes
#print axioms fold_path_insufficient
#print axioms nested_nodes
#print axioms embedded_node
#print axioms first_from_two
#print axioms time_from_two
#print axioms spectral_from_two
#print axioms row_transfer_iff
#print axioms spatial_without_transfer
#print axioms lattice_clock
#print axioms mellin_from_rows
#print axioms damping_from_rows

/-! Level 6 with half-angle π/4 and constant taper. -/
def sixJ := cellPrimitive (π/2) 6 (fun _ => 1)
def sixK (u : ℝ) := -deriv sixJ u / 2
def sixP (u : ℝ) := -(Real.cos u ^ 2 * Real.cos (6*u))/2
def sixQ (u : ℝ) := sixK u - sixP u

theorem six_half : c (π/2) = 1 ∧ height (π/2) = 2 := by
  have h : c (π/2) = 1 := by
    rw [c, show π/2/2 = π/4 by ring, Real.tan_pi_div_four, inv_one]
  rw [height,h]
  norm_num

theorem six_primitive (u : ℝ) :
    sixJ u = Real.sin (4*u)/24 + Real.sin (6*u)/12 + Real.sin (8*u)/24 := by
  have e : Real.sin (4*u) + Real.sin (8*u) = 2*Real.sin (6*u)*Real.cos (2*u) := by
    rw [Real.sin_add_sin, show (4*u+8*u)/2 = 6*u by ring,
      show (4*u-8*u)/2 = -(2*u) by ring, Real.cos_neg]
  rw [Real.cos_two_mul] at e
  unfold sixJ cellPrimitive cellB
  rw [Real.cos_pi_div_two]
  ring_nf at e ⊢
  linarith

theorem six_profile (u : ℝ) :
    sixK u = -(Real.cos (4*u)/12 + Real.cos (6*u)/4 + Real.cos (8*u)/6) := by
  have h := (((((hasDerivAt_id' u).const_mul 4).sin.div_const 24).add
    (((hasDerivAt_id' u).const_mul 6).sin.div_const 12)).add
    (((hasDerivAt_id' u).const_mul 8).sin.div_const 24))
  rw [sixK, funext six_primitive]
  erw [h.deriv]
  ring

theorem six_derivative (u : ℝ) :
    deriv sixK u = (1/3)*Real.sin (4*u) + (3/2)*Real.sin (6*u) +
      (4/3)*Real.sin (8*u) := by
  have h := (((((hasDerivAt_id' u).const_mul 4).cos.div_const 12).add
    (((hasDerivAt_id' u).const_mul 6).cos.div_const 4)).add
    (((hasDerivAt_id' u).const_mul 8).cos.div_const 6)).neg
  rw [funext six_profile]
  exact h.deriv.trans (by ring)

theorem six_spatial (m k : ℕ) (hm : 0 < m) (hk : 6 = (k:ℝ)*m) (i j : ℤ) :
    (∫ u in refinedNode (1/2) i m..refinedNode (1/2) j m, sixP u + sixQ u) = 0 := by
  have hd (u : ℝ) : HasDerivAt (fun _ : ℝ => (1:ℝ)) 0 u := hasDerivAt_const u _
  have he (u : ℝ) : sixP u + sixQ u =
      -(cellB (π/2) u * cellEnvelope (π/2) 6 (fun _ => 1) (fun _ => 0) u)/2 := by
    rw [sixQ, sixK, sixJ, (cell_derivative (π/2) 6 _ (fun _ => 0) (by norm_num) hd u).deriv]
    ring
  simp_rw [he]
  rw [intervalIntegral.integral_div, intervalIntegral.integral_neg,
    cell_integral _ _ _ _ (by norm_num) hd continuous_const i j m k hm hk]
  norm_num

def sixMass (b : ℝ) := ∫ u in (0:ℝ)..b, sixP u

theorem six_mass (b : ℝ) : sixMass b =
    -(Real.sin (4*b)/32 + Real.sin (6*b)/24 + Real.sin (8*b)/64) := by
  let A := fun u : ℝ => Real.sin (4*u)/32 + Real.sin (6*u)/24 + Real.sin (8*u)/64
  have hd (u : ℝ) : HasDerivAt A (-sixP u) u := by
    have h := (((((hasDerivAt_id' u).const_mul 4).sin.div_const 32).add
      (((hasDerivAt_id' u).const_mul 6).sin.div_const 24)).add
      (((hasDerivAt_id' u).const_mul 8).sin.div_const 64))
    have e : Real.cos (4*u) + Real.cos (8*u) = 2*Real.cos (6*u)*Real.cos (2*u) := by
      rw [Real.cos_add_cos, show (4*u+8*u)/2 = 6*u by ring,
        show (4*u-8*u)/2 = -(2*u) by ring, Real.cos_neg]
    rw [Real.cos_two_mul] at e
    convert h using 1
    unfold sixP
    linarith
  have hc : Continuous (fun u => -sixP u) := by unfold sixP; fun_prop
  have e := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun u _ => hd u) (hc.intervalIntegrable 0 b)
  rw [intervalIntegral.integral_neg] at e
  simp [A] at e
  unfold sixMass
  linarith

theorem six_mass_values :
    sixMass (π/2) = 0 ∧ sixMass (π/3) = √3/128 ∧ sixMass (π/6) = -√3/128 := by
  have h (n : ℕ) : Real.sin (n*π) = 0 := Real.sin_nat_mul_pi _
  have e : Real.sin (2*(π/3)) = √3/2 := by
    rw [show 2*(π/3) = π-π/3 by ring, Real.sin_pi_sub, Real.sin_pi_div_three]
  simp only [six_mass]
  rw [show 4*(π/2) = 2*π by ring, show 6*(π/2) = 3*π by ring,
    show 8*(π/2) = 4*π by ring, show 6*(π/3) = 2*π by ring,
    show 4*(π/3) = π/3+π by ring, show 8*(π/3) = 2*(π/3)+2*π by ring,
    show 4*(π/6) = 2*(π/3) by ring, show 6*(π/6) = π by ring,
    show 8*(π/6) = π/3+π by ring, Real.sin_add_two_pi, Real.sin_add_pi,
    Real.sin_pi_div_three, e, Real.sin_pi]
  have h2 := h 2
  have h3 := h 3
  have h4 := h 4
  push_cast at h2 h3 h4
  rw [h2,h3,h4]
  constructor
  · ring
  constructor <;> ring

def sixCosInt (r : ℝ) := ∫ u in -(π/2)..π/2, Real.cos (r*u)
def sixPair (r t : ℝ) := ∫ u in -(π/2)..π/2, Real.sin (r*u)*Real.sin (t*u)

theorem six_cos_int (n : ℤ) : sixCosInt (2*n) = if n = 0 then π else 0 := by
  by_cases h : n = 0
  · simp [h, sixCosInt]
  rw [if_neg h, sixCosInt]
  have hn : (n:ℝ) ≠ 0 := by exact_mod_cast h
  have hd (u : ℝ) : HasDerivAt (fun x : ℝ => Real.sin (2*n*x)/(2*n))
      (Real.cos (2*n*u)) u := by
    convert (((hasDerivAt_id' u).const_mul (2*(n:ℝ))).sin.div_const (2*n)) using 1
    field_simp
  have hc : Continuous (fun u : ℝ => Real.cos (2*n*u)) := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => hd u)
    (hc.intervalIntegrable _ _), mul_neg, Real.sin_neg,
    show 2*(n:ℝ)*(π/2) = n*π by ring, Real.sin_int_mul_pi]
  simp

theorem six_pair (k n : ℤ) :
    sixPair (2*k) (2*n) =
      ((if k-n = 0 then π else 0) - (if k+n = 0 then π else 0))/2 := by
  have h (u : ℝ) : Real.sin (2*k*u) * Real.sin (2*n*u) =
      (Real.cos (2*((↑(k-n : ℤ)):ℝ)*u) - Real.cos (2*((↑(k+n : ℤ)):ℝ)*u))/2 := by
    push_cast
    rw [show 2*((k:ℝ)-n)*u = 2*k*u-2*n*u by ring,
      show 2*((k:ℝ)+n)*u = 2*k*u+2*n*u by ring, Real.cos_sub, Real.cos_add]
    ring
  have hc (j : ℤ) : Continuous (fun u : ℝ => Real.cos (2*j*u)) := by fun_prop
  unfold sixPair
  simp_rw [h]
  rw [intervalIntegral.integral_div, intervalIntegral.integral_sub
    ((hc (k-n)).intervalIntegrable _ _) ((hc (k+n)).intervalIntegrable _ _),
    ← six_cos_int, ← six_cos_int]
  rfl

def sixSignal (t : ℝ) := -(phaseWeight (π/2) (deriv sixK) (line t)).im

theorem six_signal (t : ℝ) : sixSignal t =
    (1/3)*sixPair 4 t + (3/2)*sixPair 6 t + (4/3)*sixPair 8 t := by
  let f := fun u : ℝ => ((deriv sixK u : ℝ) : ℂ) * phaseWave (line t) u
  have hf : Continuous f := by
    unfold f phaseWave
    simp_rw [six_derivative]
    fun_prop
  have he (u : ℝ) : Complex.imCLM (f u) = -(
      ((1/3)*(Real.sin (4*u)*Real.sin (t*u)) + (3/2)*(Real.sin (6*u)*Real.sin (t*u))) +
      (4/3)*(Real.sin (8*u)*Real.sin (t*u))) := by
    have hi : (phaseWave (line t) u).im = -Real.sin (t*u) := by
      rw [phaseWave, show (1/2-line t)*(u:ℂ) = ((↑(-(t*u)) : ℂ)*Complex.I) by
        unfold line
        push_cast
        ring, Complex.exp_ofReal_mul_I_im, Real.sin_neg]
    change (((deriv sixK u : ℝ) : ℂ) * phaseWave (line t) u).im = _
    rw [Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, hi, six_derivative]
    ring
  change -Complex.imCLM (∫ u in -(π/2)..π/2, f u) = _
  rw [← Complex.imCLM.intervalIntegral_comp_comm (hf.intervalIntegrable _ _)]
  simp_rw [he]
  rw [intervalIntegral.integral_neg, neg_neg, intervalIntegral.integral_add,
    intervalIntegral.integral_add, intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  · rfl
  all_goals apply Continuous.intervalIntegrable; fun_prop

theorem six_signal_even (n : ℤ) : sixSignal (2*n) =
    (1/3)*sixPair (2*(2:ℤ)) (2*n) + (3/2)*sixPair (2*(3:ℤ)) (2*n) +
      (4/3)*sixPair (2*(4:ℤ)) (2*n) := by
  rw [six_signal]
  norm_num

theorem six_signal_values :
    sixSignal 2 = 0 ∧ sixSignal 4 = π/6 ∧ sixSignal 6 = 3*π/4 ∧
    sixSignal 8 = 2*π/3 ∧ sixSignal 12 = 0 := by
  have h (n : ℤ) := six_signal_even n
  simp_rw [six_pair] at h
  have a := h 1
  have b := h 2
  have c₁ := h 3
  have d₁ := h 4
  have e := h 6
  norm_num at a b c₁ d₁ e
  exact ⟨a, b.trans (by ring), c₁.trans (by ring), d₁.trans (by ring), e⟩

def sixRatio (t : ℝ) := sixSignal t / sixSignal 6

theorem six_ratios :
    sixRatio 2 = 0 ∧ sixRatio 4 = 2/9 ∧ sixRatio 6 = 1 ∧
    sixRatio 8 = 8/9 ∧ sixRatio 12 = 0 := by
  obtain ⟨a,b,c₁,d₁,e⟩ := six_signal_values
  unfold sixRatio
  rw [a,b,c₁,d₁,e]
  have hp := Real.pi_pos
  constructor
  · simp
  constructor
  · field_simp
    norm_num
  constructor
  · exact div_self (by positivity)
  constructor
  · field_simp
    norm_num
  · simp

theorem six_folds :
    foldPieces 2 sixRatio 24 = 0 ∧ foldPieces 3 sixRatio 24 = (8/9)^3 ∧
    foldPieces 4 sixRatio 24 = 1 ∧ foldPieces 6 sixRatio 24 = (2/9)^6 := by
  obtain ⟨_,b,c₁,d₁,e⟩ := six_ratios
  norm_num [foldPieces,b,c₁,d₁,e]

theorem six_weighted_failure :
    sixMass (π/3)*foldPieces 3 sixRatio 24 +
      (-sixMass (π/3))*foldPieces 4 sixRatio 24 ≠ 0 ∧ ¬rowTransfer sixRatio 24 := by
  obtain ⟨_,h3,h4,_⟩ := six_folds
  constructor
  · rw [six_mass_values.2.1,h3,h4]
    have hp : 0 < √3 := by positivity
    linarith
  · intro h
    have e := (row_transfer_iff _ _).mp h 3 (by decide)
    rw [h3,show (3:ℕ)+1 = 4 by rfl,h4] at e
    norm_num at e

/-- Normalize at resonance and measure frequency offset, so the value at zero is one. -/
def sixOffset (t : ℝ) := sixRatio (6+t)

theorem six_offset_failure :
    sixOffset 0 = 1 ∧ foldPieces 3 sixOffset 12 = 0 ∧
    foldPieces 6 sixOffset 12 = (8/9)^6 ∧ ¬rowTransfer sixOffset 12 := by
  obtain ⟨_,_,c₁,d₁,_⟩ := six_ratios
  have he := six_signal_even 5
  simp_rw [six_pair] at he
  norm_num at he
  have e : sixRatio 10 = 0 := by simp [sixRatio,he]
  have h3 : foldPieces 3 sixOffset 12 = 0 := by norm_num [foldPieces,sixOffset,e]
  have h6 : foldPieces 6 sixOffset 12 = (8/9)^6 := by norm_num [foldPieces,sixOffset,d₁]
  refine ⟨by simpa [sixOffset] using c₁, h3,h6,?_⟩
  intro h
  have ha := (row_transfer_iff _ _).mp h
  have hb := (ha 3 (by decide)).trans ((ha 4 (by decide)).trans (ha 5 (by decide)))
  rw [h3,show (5:ℕ)+1 = 6 by rfl,h6] at hb
  norm_num at hb

theorem six_mode_failure :
    sixRatio (2*2*1) ≠ sixRatio (2*2^2) ∧
    sixOffset (2*1*1) ≠ sixOffset (1*2^2) := by
  obtain ⟨_,b,_,d₁,_⟩ := six_ratios
  have he := six_signal_even 5
  simp_rw [six_pair] at he
  norm_num at he
  have e : sixRatio 10 = 0 := by simp [sixRatio,he]
  norm_num [sixOffset,b,d₁,e]

theorem six_phase_fixed (m : ℕ) (hm : 0 < m) (u t : ℝ) :
    (phaseWave (line (t/m)) u)^m = phaseWave (line t) u := by
  unfold phaseWave line
  rw [← Complex.exp_nat_mul]
  push_cast
  congr 1
  have hn : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  field_simp
  ring

theorem six_cont : Continuous sixK := by
  rw [funext six_profile]
  fun_prop

theorem six_row (m k : ℕ) (hm : 0 < m) (hk : 6 = (k:ℝ)*m) :
    (∫ u in (0:ℝ)..π/m, sixQ u) = -sixMass (π/m) := by
  have hp : Continuous sixP := by unfold sixP; fun_prop
  have hq : Continuous sixQ := six_cont.sub hp
  have h := six_spatial m k hm hk 0 1
  have e : refinedNode (1/2) 1 m = π/m := by
    unfold refinedNode
    push_cast
    ring
  rw [show refinedNode (1/2) 0 m = 0 by simp [refinedNode], e,
    intervalIntegral.integral_add (hp.intervalIntegrable _ _) (hq.intervalIntegrable _ _)] at h
  unfold sixMass
  linarith

theorem six_actual_row :
    sixMass (π/3)*foldPieces 3 sixRatio 24 +
    (∫ u in (0:ℝ)..π/3, sixQ u)*foldPieces 4 sixRatio 24 ≠ 0 := by
  have h := six_row 3 2 (by decide) (by norm_num)
  push_cast at h
  rw [h]
  exact six_weighted_failure.1

/-- The cosine projection has a fixed sign on every first cell covering π/12.
This statement also works for a nonnegative tapered window. -/
theorem six_weighted_cell {b : ℝ} (hb : π/12 ≤ b)
    (W J K : ℝ → ℝ) (hw : Continuous W) (hk : Continuous K)
    (hn : ∀ u, 0 ≤ W u) (hp : 0 < W (π/12))
    (hj : ∀ u, J u = W u * (Real.sin (6*u)/6))
    (hd : ∀ u, HasDerivAt J (-2*K u) u) (hz : J b = 0) :
    (∫ u in (0:ℝ)..b, K u * Real.cos (6*u)) < 0 := by
  let A := fun u => K u * Real.cos (6*u)
  let B := fun u => W u * Real.sin (6*u)^2 / 2
  have ha : Continuous A := by unfold A; fun_prop
  have hc : Continuous B := by unfold B; fun_prop
  have he (u : ℝ) : HasDerivAt (fun v => -(J v * Real.cos (6*v))/2) (A u+B u) u := by
    have h := (((hd u).mul ((hasDerivAt_id' u).const_mul 6).cos).neg).div_const 2
    convert h using 1
    unfold A B
    rw [hj u]
    ring
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => he u)
    ((ha.add hc).intervalIntegrable 0 b)
  have h0 : J 0 = 0 := by simp [hj]
  simp only [hz, h0, zero_mul, neg_zero, zero_div, sub_zero] at h
  rw [intervalIntegral.integral_add (ha.intervalIntegrable _ _) (hc.intervalIntegrable _ _)] at h
  have hg := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (f := fun _ : ℝ => (0:ℝ)) (g := B)
    (show 0 < b by linarith [Real.pi_pos]) continuousOn_const hc.continuousOn
    (fun u _ => div_nonneg (mul_nonneg (hn u) (sq_nonneg _)) (by norm_num))
    ⟨π/12, ⟨by positivity, hb⟩, by
      unfold B
      rw [show 6*(π/12) = π/2 by ring, Real.sin_pi_div_two, one_pow, mul_one]
      exact half_pos hp⟩
  rw [intervalIntegral.integral_zero] at hg
  change (∫ u in (0:ℝ)..b, A u) < 0
  linarith

theorem six_first_cell (m k : ℕ) (hm : 0 < m) (hk : 6 = (k:ℝ)*m)
    (hb : π/12 ≤ π/m) :
    (∫ u in (0:ℝ)..π/m, sixK u * Real.cos (6*u)) < 0 := by
  have hd (u : ℝ) : HasDerivAt sixJ (-2*sixK u) u := by
    have h : DifferentiableAt ℝ sixJ u := by
      rw [funext six_primitive]
      fun_prop
    rw [sixK, show -2 * (-deriv sixJ u / 2) = deriv sixJ u by ring]
    exact h.hasDerivAt
  apply six_weighted_cell hb (fun u => Real.cos u ^ 2) sixJ sixK (by fun_prop)
    six_cont (fun u => sq_nonneg _) _ _ hd
  · have e : refinedNode (1/2) 1 m = π/m := by unfold refinedNode; push_cast; ring
    rw [← e]
    exact cell_node (π/2) 6 _ 1 m k hm hk
  · exact pow_pos (Real.cos_pos_of_mem_Ioo
      ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩) _
  · intro u
    simp [sixJ,cellPrimitive,cellB,Real.cos_pi_div_two]
theorem six_normalized {x : ℝ} (hx : x ∈ Ioo (0:ℝ) 1) :
    normalized2 (π/2) (signedN (π/2) 6 (fun _ => 1) (fun _ => 0)) x =
    sixK (phase2 (π/2) x) := by
  have hp : Real.sin (π/2*x) ≠ 0 :=
    (Real.sin_pos_of_pos_of_lt_pi (mul_pos (by positivity) hx.1)
      (by nlinarith [hx.2, Real.pi_pos])).ne'
  have hn : Real.sin (π/2*(1-x)) ≠ 0 :=
    (Real.sin_pos_of_pos_of_lt_pi (mul_pos (by positivity) (sub_pos.mpr hx.2))
      (by nlinarith [hx.1, Real.pi_pos])).ne'
  have hd (u : ℝ) : HasDerivAt (fun _ : ℝ => (1:ℝ)) 0 u := hasDerivAt_const u _
  rw [signedN, smoothN_product _ _ _ hp hn (by rw [Real.cos_pi_div_two]; norm_num),
    sixK, sixJ, (cell_derivative (π/2) 6 _ (fun _ => 0) (by norm_num) hd _).deriv,
    cellB, Real.cos_pi_div_two]
  ring

theorem six_weighted_236 :
    (∫ u in (0:ℝ)..π/2, sixK u * Real.cos (6*u)) < 0 ∧
    (∫ u in (0:ℝ)..π/3, sixK u * Real.cos (6*u)) < 0 ∧
    (∫ u in (0:ℝ)..π/6, sixK u * Real.cos (6*u)) < 0 := by
  have h2 := six_first_cell 2 3 (by decide) (by norm_num) (by push_cast; linarith [Real.pi_pos])
  have h3 := six_first_cell 3 2 (by decide) (by norm_num) (by push_cast; linarith [Real.pi_pos])
  have h6 := six_first_cell 6 1 (by decide) (by norm_num) (by push_cast; linarith [Real.pi_pos])
  push_cast at h2 h3 h6
  exact ⟨h2,h3,h6⟩

#print axioms six_half
#print axioms six_primitive
#print axioms six_profile
#print axioms six_derivative
#print axioms six_spatial
#print axioms six_mass
#print axioms six_mass_values
#print axioms six_cos_int
#print axioms six_pair
#print axioms six_signal
#print axioms six_signal_even
#print axioms six_signal_values
#print axioms six_ratios
#print axioms six_folds
#print axioms six_weighted_failure
#print axioms six_offset_failure
#print axioms six_mode_failure
#print axioms six_phase_fixed
#print axioms six_cont
#print axioms six_row
#print axioms six_actual_row
#print axioms six_weighted_cell
#print axioms six_first_cell
#print axioms six_normalized
#print axioms six_weighted_236

/-! Compose the centered phase at one spatial point, weighting the profile once. -/
def insidePhase (m : ℕ) (s : ℂ) (u : ℝ) :=
  phaseWave (1/2 + (s-1/2)/m) u ^ m

theorem inside_phase_eq (m : ℕ) (hm : 0 < m) (s : ℂ) :
    insidePhase m s = phaseWave s := by
  funext u
  unfold insidePhase phaseWave
  rw [← Complex.exp_nat_mul]
  have hn : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  congr 1
  field_simp
  ring

theorem inside_nested (m n : ℕ) (hm : 0 < m) (hn : 0 < n) (s : ℂ) (u : ℝ) :
    insidePhase n (1/2 + (s-1/2)/m) u ^ m = insidePhase (m*n) s u := by
  rw [inside_phase_eq n hn, inside_phase_eq _ (Nat.mul_pos hm hn)]
  exact congrFun (inside_phase_eq m hm s) u

def insideWeight (m : ℕ) (a : ℝ) (G : ℝ → ℝ) (s : ℂ) :=
  ∫ u in -a..a, (G u : ℂ) * insidePhase m s u

theorem inside_weight_eq (m : ℕ) (hm : 0 < m) (a : ℝ) (G : ℝ → ℝ) (s : ℂ) :
    insideWeight m a G s = phaseWeight a G s := by
  rw [insideWeight, inside_phase_eq m hm]
  rfl

theorem inside_shared_row (m n : ℕ) (hm : 0 < m) (hn : 0 < n)
    (a : ℝ) (G : ℝ → ℝ) (s p q : ℂ) (h : p+q = 0) :
    p*insideWeight m a G s + q*insideWeight n a G s = 0 := by
  rw [inside_weight_eq m hm, inside_weight_eq n hn, ← add_mul, h, zero_mul]

def insideSignal (m : ℕ) (t : ℝ) :=
  -(insideWeight m (π/2) (deriv sixK) (line t)).im

theorem inside_signal_eq (m : ℕ) (hm : 0 < m) : insideSignal m = sixSignal := by
  funext t
  rw [insideSignal, inside_weight_eq m hm, sixSignal]

theorem inside_harmonics (m : ℕ) (hm : 0 < m) :
    insideSignal m 4 = π/6 ∧ insideSignal m 6 = 3*π/4 ∧ insideSignal m 8 = 2*π/3 := by
  rw [inside_signal_eq m hm]
  exact ⟨six_signal_values.2.1, six_signal_values.2.2.1, six_signal_values.2.2.2.1⟩

theorem inside_three_row (t : ℝ) :
    sixMass (π/3)*insideSignal 3 t +
    (∫ u in (0:ℝ)..π/3, sixQ u)*insideSignal 4 t = 0 := by
  have h := six_row 3 2 (by decide) (by norm_num)
  push_cast at h
  rw [h, inside_signal_eq 3 (by decide), inside_signal_eq 4 (by decide)]
  ring

theorem inside_nontrivial :
    sixMass (π/3)*insideSignal 3 6 = 3*π*√3/512 ∧
    0 < sixMass (π/3)*insideSignal 3 6 := by
  rw [six_mass_values.2.1, (inside_harmonics 3 (by decide)).2.1]
  exact ⟨by ring, by positivity⟩

def insideCell (m : ℕ) (b : ℝ) :=
  ∫ u in (0:ℝ)..b, sixK u * (insidePhase m (line 6) u).re

theorem inside_cell_eq (m : ℕ) (hm : 0 < m) (b : ℝ) :
    insideCell m b = ∫ u in (0:ℝ)..b, sixK u * Real.cos (6*u) := by
  have he (u : ℝ) : (phaseWave (line 6) u).re = Real.cos (6*u) := by
    rw [phaseWave, show (1/2-line 6)*(u:ℂ) = ((↑(-(6*u)) : ℂ)*Complex.I) by
      unfold line
      push_cast
      ring, Complex.exp_ofReal_mul_I_re, Real.cos_neg]
  rw [insideCell, inside_phase_eq m hm]
  simp_rw [he]

theorem inside_cell_negative (m : ℕ) (hm : 0 < m) :
    insideCell m (π/2) < 0 ∧ insideCell m (π/3) < 0 ∧ insideCell m (π/6) < 0 := by
  simp_rw [inside_cell_eq m hm]
  exact six_weighted_236

theorem inside_scaling_failure (m : ℕ) (hm : 0 < m) :
    insideSignal m (2*2*1) ≠ insideSignal m (2*2^2) := by
  rw [inside_signal_eq m hm]
  norm_num
  rw [six_signal_values.2.1, six_signal_values.2.2.2.1]
  linarith [Real.pi_pos]

theorem inside_not_multiplicative (m : ℕ) (hm : 0 < m) :
    insideSignal m (2+2) ≠ insideSignal m 2 * insideSignal m 2 := by
  rw [inside_signal_eq m hm, six_signal_values.1, show (2:ℝ)+2 = 4 by norm_num,
    six_signal_values.2.1, zero_mul]
  exact (by positivity : 0 < π/6).ne'

/-- Differentiating the product requires the derivative of the phase too. -/
theorem phased_primitive_cell (m : ℕ) (hm : 0 < m) (s : ℂ) (b : ℝ)
    (hb : sixJ b = 0) :
    (∫ u in (0:ℝ)..b,
      ((sixK u : ℂ) + (s-1/2)/2 * (sixJ u : ℂ)) * insidePhase m s u) = 0 := by
  rw [inside_phase_eq m hm]
  have hj : Differentiable ℝ sixJ := by rw [funext six_primitive]; fun_prop
  have hd (u : ℝ) : HasDerivAt (fun v => -((sixJ v : ℂ)*phaseWave s v)/2)
      (((sixK u : ℂ) + (s-1/2)/2 * (sixJ u : ℂ)) * phaseWave s u) u := by
    have hw : HasDerivAt (phaseWave s) (phaseWave s u * (1/2-s)) u := by
      have h := (((hasDerivAt_id' u).ofReal_comp).const_mul (1/2-s)).cexp
      simpa only [Complex.ofReal_one, mul_one, phaseWave] using h
    have h := ((((hj u).hasDerivAt.ofReal_comp).mul hw).neg).div_const 2
    convert h using 1
    rw [sixK]
    push_cast
    ring
  have hc : Continuous (fun u => ((sixK u : ℂ) + (s-1/2)/2 * (sixJ u : ℂ)) * phaseWave s u) := by
    have hK := six_cont
    have hJ := hj.continuous
    unfold phaseWave
    fun_prop
  have h0 : sixJ 0 = 0 := by simp [six_primitive]
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => hd u)
    (hc.intervalIntegrable _ _), hb, h0]
  simp

theorem phased_primitive_grid (m r k : ℕ) (hm : 0 < m) (hr : 0 < r)
    (hk : 6 = (k:ℝ)*r) (s : ℂ) (j : ℤ) :
    (∫ u in (0:ℝ)..refinedNode (1/2) j r,
      ((sixK u : ℂ) + (s-1/2)/2 * (sixJ u : ℂ)) * insidePhase m s u) = 0 :=
  phased_primitive_cell m hm s _ (cell_node (π/2) 6 _ j r k hr hk)

/-- Curvature of the recombined phase at the spatial origin. -/
def insideCurvature (m : ℕ) (t : ℝ) :=
  -(deriv (deriv (insidePhase m (line t))) 0).re

theorem inside_curvature (m : ℕ) (hm : 0 < m) (t : ℝ) :
    insideCurvature m t = t^2 := by
  let s := line t
  have hd (u : ℝ) : HasDerivAt (phaseWave s) (phaseWave s u * (1/2-s)) u := by
    have h := (((hasDerivAt_id' u).ofReal_comp).const_mul (1/2-s)).cexp
    simpa only [Complex.ofReal_one, mul_one, phaseWave] using h
  have h : deriv (phaseWave s) = fun u => phaseWave s u * (1/2-s) :=
    funext (fun u => (hd u).deriv)
  rw [insideCurvature, inside_phase_eq m hm]
  change -(deriv (deriv (phaseWave s)) 0).re = _
  rw [h, ((hd 0).mul_const (1/2-s)).deriv]
  simp [phaseWave, s, line, Complex.mul_re, Complex.mul_im]
  ring

theorem inside_curvature_scale (m n : ℕ) (hm : 0 < m) (hn : 0 < n) (r t : ℝ) :
    insideCurvature (m*n) (r*t) = r^2 * insideCurvature m t := by
  rw [inside_curvature _ (Nat.mul_pos hm hn), inside_curvature m hm, mul_pow]

/-- Applying the previously calibrated heat rule is a separate operation. -/
def phaseDamping (m : ℕ) (k : ℤ) (x : ℝ) :=
  Real.exp (-(insideCurvature m (k*π)/π)*x)

theorem phase_damping_eq (m : ℕ) (hm : 0 < m) (k : ℤ) (x : ℝ) :
    phaseDamping m k x = Real.exp (-π*(k:ℝ)^2*x) := by
  rw [phaseDamping, inside_curvature m hm]
  congr 1
  field_simp [Real.pi_ne_zero]

theorem phase_damping_scale (m n : ℕ) (hm : 0 < m) (hn : 0 < n) (r k : ℤ) (x : ℝ) :
    phaseDamping m (r*k) x = phaseDamping n k ((r:ℝ)^2*x) := by
  rw [phase_damping_eq m hm, phase_damping_eq n hn]
  push_cast
  congr 1
  ring

theorem phase_damping_limit (m : ℕ) (hm : 0 < m) (k : ℤ) (x : ℝ) :
    Tendsto (cycleSteps k x) atTop (𝓝 (phaseDamping m k x)) := by
  rw [phase_damping_eq m hm]
  exact cycle_steps_limit k x

theorem phase_damping_sum (m : ℕ) (hm : 0 < m) {x : ℝ} (hx : 0 < x) :
    HasSum (fun k : ℤ => phaseDamping m k x) (cycleHeat x) := by
  simp_rw [phase_damping_eq m hm, cycle_heat_eq]
  simpa using hasSum_int_evenKernel 0 hx

#print axioms inside_phase_eq
#print axioms inside_nested
#print axioms inside_weight_eq
#print axioms inside_shared_row
#print axioms inside_signal_eq
#print axioms inside_harmonics
#print axioms inside_three_row
#print axioms inside_nontrivial
#print axioms inside_cell_eq
#print axioms inside_cell_negative
#print axioms inside_scaling_failure
#print axioms inside_not_multiplicative
#print axioms phased_primitive_cell
#print axioms phased_primitive_grid
#print axioms inside_curvature
#print axioms inside_curvature_scale
#print axioms phase_damping_eq
#print axioms phase_damping_scale
#print axioms phase_damping_limit
#print axioms phase_damping_sum

/-! The polynomial completion factor accounts for the centered correction.
The pole-bearing completion Λ and entire ξ have different logarithmic derivatives. -/
def poleFactor (s : ℂ) := s*(s-1)/2
def lambdaSlope (s : ℂ) := deriv completedRiemannZeta s / completedRiemannZeta s
def completionCorrection (s : ℂ) := poleFactor s / 2 * (xiSlope s - lambdaSlope s)

theorem pole_factor_deriv (s : ℂ) : HasDerivAt poleFactor (s-1/2) s := by
  convert (((hasDerivAt_id' s).mul ((hasDerivAt_id' s).sub_const 1)).div_const 2) using 1
  ring

theorem xi_product_deriv {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) :
    deriv entireXi s = (s-1/2)*completedRiemannZeta s +
      poleFactor s * deriv completedRiemannZeta s := by
  have he : entireXi =ᶠ[𝓝 s] (fun z => poleFactor z * completedRiemannZeta z) := by
    filter_upwards [eventually_ne_nhds h0, eventually_ne_nhds h1] with z hz hz'
    exact entireXi_agrees hz hz'
  rw [he.deriv_eq]
  exact ((pole_factor_deriv s).mul (differentiableAt_completedZeta h0 h1).hasDerivAt).deriv

theorem completion_correction_eq {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0) :
    completionCorrection s = (s-1/2)/2 := by
  have he : entireXi s = poleFactor s * completedRiemannZeta s := entireXi_agrees h0 h1
  rw [he] at hx
  have hp := left_ne_zero_of_mul hx
  have hl := right_ne_zero_of_mul hx
  rw [completionCorrection, xiSlope, lambdaSlope, xi_product_deriv h0 h1, he]
  field_simp
  ring

theorem completion_correction_line (t : ℝ) (hx : entireXi (line t) ≠ 0) :
    completionCorrection (line t) = Complex.I * (t:ℂ)/2 := by
  have hn (z : ℂ) (hz : z.re ≠ 1/2) : line t ≠ z := by
    intro h
    exact hz (h ▸ line_re t)
  rw [completion_correction_eq (hn 0 (by norm_num)) (hn 1 (by norm_num)) hx, line]
  ring

theorem xi_punctured_nonzero (w : ℂ) : ∀ᶠ z in 𝓝[≠] w, entireXi z ≠ 0 := by
  rcases (entireXi_diff.analyticAt w).eventually_eq_zero_or_eventually_ne_zero with h | h
  · have he : entireXi = (fun _ => (0:ℂ)) :=
      AnalyticOnNhd.eq_of_eventuallyEq (fun z _ => entireXi_diff.analyticAt z)
        (fun _ _ => analyticAt_const) h
    have hz := (xi_endpoint_regular (s := 0) (.inl rfl)).1
    rw [he] at hz
    norm_num at hz
  · exact h

theorem completion_correction_limit (w : ℂ) :
    Tendsto completionCorrection (𝓝[≠] w) (𝓝 ((w-1/2)/2)) := by
  have hn (c : ℂ) : ∀ᶠ z in 𝓝[≠] w, z ≠ c := by
    by_cases h : w = c
    · subst c
      exact self_mem_nhdsWithin
    · exact eventually_ne_nhdsWithin h
  have hc : Continuous (fun z : ℂ => (z-1/2)/2) := by fun_prop
  apply (hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto.congr'
  filter_upwards [hn 0, hn 1, xi_punctured_nonzero w] with z h0 h1 hx
  exact (completion_correction_eq h0 h1 hx).symm

theorem correction_no_residue (w : ℂ) : ResidueLimit completionCorrection w 0 := by
  have hc : Continuous (fun z : ℂ => z-w) := by fun_prop
  have h := (hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto.mul
    (completion_correction_limit w)
  simpa [ResidueLimit] using h

theorem xi_simple_pole_limit {w : ℂ} (hw : entireXi w = 0) (hd : deriv entireXi w ≠ 0) :
    ResidueLimit xiSlope w 1 := by
  have h := quotient_limit (entireXi_diff.analyticAt w).deriv.continuousAt
    (entireXi_diff w).hasDerivAt hw hd
  rwa [div_self hd] at h

theorem xi_only_endpoint : poleFactor 0 / 2 * xiSlope 0 ≠ ((0:ℂ)-1/2)/2 := by
  norm_num [poleFactor]

theorem completion_pole_pair {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0) :
    xiSlope s - lambdaSlope s = 1/s + 1/(s-1) := by
  have h := completion_correction_eq h0 h1 hx
  rw [completionCorrection, poleFactor] at h
  have hn := sub_ne_zero.mpr h1
  field_simp
  linear_combination 4*h

theorem completion_split {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0)
    (v : ℂ) :
    poleFactor s / 2 * xiSlope s * v =
    (s-1/2)/2 * v + poleFactor s / 2 * lambdaSlope s * v := by
  rw [← completion_correction_eq h0 h1 hx, completionCorrection]
  ring

theorem scaled_xi_residue {w : ℂ} (hw : entireXi w = 0) (hd : deriv entireXi w ≠ 0) :
    ResidueLimit (fun z => poleFactor z / 2 * xiSlope z) w (poleFactor w / 2) ∧
      poleFactor w / 2 ≠ 0 := by
  have hc : Continuous (fun z => poleFactor z / 2) := by unfold poleFactor; fun_prop
  constructor
  · have h := (xi_simple_pole_limit hw hd).times (hc.continuousAt (x := w))
    simpa only [one_mul, mul_comm (xiSlope _)] using h
  · have hn : ¬(w = 0 ∨ w = 1) := by
      intro he
      rw [(xi_endpoint_regular he).1] at hw
      norm_num at hw
    obtain ⟨h0,h1⟩ := not_or.mp hn
    unfold poleFactor
    exact div_ne_zero (div_ne_zero (mul_ne_zero h0 (sub_ne_zero.mpr h1))
      (by norm_num)) (by norm_num)

theorem correction_grid_from_slopes (m r k : ℕ) (hm : 0 < m) (hr : 0 < r)
    (hk : 6 = (k:ℝ)*r) {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0)
    (j : ℤ) :
    (∫ u in (0:ℝ)..refinedNode (1/2) j r,
      ((sixK u : ℂ) + completionCorrection s * (sixJ u : ℂ)) * insidePhase m s u) = 0 := by
  rw [completion_correction_eq h0 h1 hx]
  exact phased_primitive_grid m r k hm hr hk s j

theorem six_primitive_transform (s : ℂ) :
    phaseWeight (π/2) sixK s = -((s-1/2)/2 * phaseWeight (π/2) sixJ s) := by
  have hj : Differentiable ℝ sixJ := by rw [funext six_primitive]; fun_prop
  have he : deriv sixJ = fun u => -2*sixK u := by funext u; rw [sixK]; ring
  have hc : Continuous (deriv sixJ) := by rw [he]; exact continuous_const.mul six_cont
  have hz (u : ℝ) (h : Real.cos u = 0) : sixJ u = 0 := by
    simp [sixJ, cellPrimitive, cellB, h, Real.cos_pi_div_two]
  have h := phase_weight_parts (π/2) hj hc s
  rw [hz _ Real.cos_pi_div_two, hz _ (by rw [Real.cos_neg,Real.cos_pi_div_two]),
    Complex.ofReal_zero, zero_mul, zero_mul, sub_zero, zero_add, he] at h
  have hf : phaseWeight (π/2) (fun u => -2*sixK u) s =
      -2*phaseWeight (π/2) sixK s := by
    unfold phaseWeight
    rw [← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_congr
    intro u _
    push_cast
    ring
  rw [hf] at h
  linear_combination (-1/2)*h

theorem xi_only_transform_remainder {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0) :
    phaseWeight (π/2) sixK s + poleFactor s / 2 * xiSlope s * phaseWeight (π/2) sixJ s =
    poleFactor s / 2 * lambdaSlope s * phaseWeight (π/2) sixJ s := by
  rw [completion_split h0 h1 hx, six_primitive_transform]
  ring

theorem six_derivative_transform (s : ℂ) :
    phaseWeight (π/2) (deriv sixK) s =
      -(s-1/2)^2/2 * phaseWeight (π/2) sixJ s := by
  have hd : Differentiable ℝ sixK := by rw [funext six_profile]; fun_prop
  have hc : Continuous (deriv sixK) := by rw [funext six_derivative]; fun_prop
  have hz (u : ℝ) (h : Real.cos u = 0) : sixK u = 0 := by
    rw [sixK, sixJ]
    have e : cellB (π/2) u = 0 := by simp [cellB,h,Real.cos_pi_div_two]
    have hd' (v : ℝ) : HasDerivAt (fun _ : ℝ => (1:ℝ)) 0 v := hasDerivAt_const v _
    rw [(cell_derivative (π/2) 6 _ (fun _ => 0) (by norm_num) hd' u).deriv, e]
    ring
  rw [phase_weight_parts (π/2) hd hc, hz _ Real.cos_pi_div_two,
    hz _ (by rw [Real.cos_neg,Real.cos_pi_div_two]), six_primitive_transform]
  push_cast
  ring

theorem six_explicit_integrand {s : ℂ} (h0 : s ≠ 0) (h1 : s ≠ 1) (hx : entireXi s ≠ 0)
    (x : ℂ) :
    xiPhaseWave (π/2) sixK s x =
    -xiSlope s * (s-1/2) * completionCorrection s *
      phaseWeight (π/2) sixJ s * Complex.exp (Complex.I*s*x) := by
  rw [xiPhaseWave, six_derivative_transform, completion_correction_eq h0 h1 hx]
  ring

/-- The paper's synthesis factor is retained. The derivative acts on x, not on s. -/
theorem corrected_synthesis_mode (s x v : ℂ) :
    let A := fun y : ℂ => xiSlope s * v * Complex.exp (Complex.I*s*y)
    (-Complex.I/2) * deriv A x - A x/4 =
      xiSlope s * ((s-1/2)/2 * v) * Complex.exp (Complex.I*s*x) := by
  intro A
  have hd : deriv A x = xiSlope s * v * (Complex.exp (Complex.I*s*x) * (Complex.I*s)) := by
    simpa only [A, mul_one] using
      ((((hasDerivAt_id' x).const_mul (Complex.I*s)).cexp).const_mul (xiSlope s * v)).deriv
  rw [hd]
  unfold A
  linear_combination -(xiSlope s * v * Complex.exp (Complex.I*s*x) * s/2) * Complex.I_sq

theorem centered_fourier_analysis {a : ℝ} (ha : 0 < a) (t u : ℝ) :
    Complex.exp (-Complex.I*(2*a*t)*(1/2+(u:ℂ)/(2*a))) =
    Complex.exp (-Complex.I*(a:ℂ)*t) * phaseWave (line t) u := by
  rw [phaseWave, line, ← Complex.exp_add]
  congr 1
  have hn : (a:ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  field_simp
  ring

theorem analysis_frequency_iff {a : ℝ} (ha : 0 < a) (ν t : ℝ) :
    Complex.I*(ν:ℂ)/(4*a) = Complex.I*(t:ℂ)/2 ↔ ν = 2*a*t := by
  have hn : (a:ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  constructor
  · intro h
    apply Complex.ofReal_injective
    push_cast
    field_simp at h
    linear_combination h/2
  · intro h
    rw [h]
    push_cast
    field_simp
    ring

theorem same_variable_obstruction {a : ℝ} (ha : 0 < a) (t : ℝ) :
    Complex.I*line t/(4*a) ≠ Complex.I*(t:ℂ)/2 := by
  have hn : (a:ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  intro h
  have he : line t = 2*(a:ℂ)*t := by
    field_simp at h
    linear_combination h/2
  have hr := congrArg Complex.re he
  have hi := congrArg Complex.im he
  simp at hi
  simp [hi] at hr


theorem six_formula_ratio_iff (s Ahat : ℂ) (hs : xiSlope s ≠ 0) :
    phaseWeight (π/2) (deriv sixK) s = Ahat / xiSlope s ↔
      Ahat = -xiSlope s * (s-1/2)^2/2 * phaseWeight (π/2) sixJ s := by
  rw [six_derivative_transform, eq_div_iff hs, eq_comm]
  rw [show -(s-1/2)^2/2 * phaseWeight (π/2) sixJ s * xiSlope s =
      -xiSlope s * (s-1/2)^2/2 * phaseWeight (π/2) sixJ s by ring]

#print axioms pole_factor_deriv
#print axioms xi_product_deriv
#print axioms completion_correction_eq
#print axioms completion_correction_line
#print axioms xi_punctured_nonzero
#print axioms completion_correction_limit
#print axioms correction_no_residue
#print axioms xi_simple_pole_limit
#print axioms xi_only_endpoint
#print axioms completion_pole_pair
#print axioms completion_split
#print axioms scaled_xi_residue
#print axioms correction_grid_from_slopes
#print axioms six_primitive_transform
#print axioms xi_only_transform_remainder
#print axioms six_derivative_transform
#print axioms six_explicit_integrand
#print axioms corrected_synthesis_mode
#print axioms centered_fourier_analysis
#print axioms analysis_frequency_iff
#print axioms same_variable_obstruction
#print axioms six_formula_ratio_iff

/-! Residue test for the remaining Λ term. At a zero use the removable value. -/
def extendedCorrection (s : ℂ) := (s-1/2)/2

theorem correction_lock_iff (w : ℂ) :
    (extendedCorrection w).re = 0 ↔ w.re = 1/2 := by
  simp [extendedCorrection, Complex.div_ofNat_re]
  constructor <;> intro h <;> linarith

theorem correction_pair (w : ℂ) :
    extendedCorrection w + extendedCorrection (1-w) = 0 := by
  unfold extendedCorrection
  ring

theorem xi_order_residue {w : ℂ} (hw : entireXi w = 0) :
    ∃ m : ℕ, 0 < m ∧ ResidueLimit xiSlope w m := by
  have hn : ¬∀ᶠ z in 𝓝 w, entireXi z = 0 := by
    intro h
    obtain ⟨z,hz,he⟩ := ((xi_punctured_nonzero w).and (h.filter_mono nhdsWithin_le_nhds)).exists
    exact hz he
  obtain ⟨m,g,hg,hne,hf⟩ :=
    (entireXi_diff.analyticAt w).exists_eventuallyEq_pow_smul_nonzero_iff.mpr hn
  have he : entireXi =ᶠ[𝓝 w] fun z => (z-w)^m * g z := hf
  have hm : 0 < m := by
    by_contra! h
    have e := he.eq_of_nhds
    rw [hw, show m = 0 by omega, pow_zero, one_mul] at e
    exact hne e.symm
  refine ⟨m, hm, ?_⟩
  let f := fun z : ℂ => (m:ℂ) + (z-w)*(deriv g z / g z)
  have hc : ContinuousAt f w := continuousAt_const.add
    ((continuousAt_id.sub continuousAt_const).mul (hg.deriv.continuousAt.div hg.continuousAt hne))
  have ht : Tendsto f (𝓝[≠] w) (𝓝 (m:ℂ)) := by
    simpa [f] using (hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto
  apply ht.congr'
  have hu : ∀ᶠ z in 𝓝 w, g z ≠ 0 := hg.continuousAt.eventually_ne hne
  filter_upwards [he.filter_mono nhdsWithin_le_nhds, he.deriv.filter_mono nhdsWithin_le_nhds,
    hg.eventually_analyticAt.filter_mono nhdsWithin_le_nhds,
    hu.filter_mono nhdsWithin_le_nhds, self_mem_nhdsWithin] with z hz hd ha hu' hz'
  have hzw : z-w ≠ 0 := sub_ne_zero.mpr hz'
  have hD := ((((hasDerivAt_id' z).sub_const w).pow m).mul ha.differentiableAt.hasDerivAt).deriv
  change deriv entireXi z = deriv (fun y => (y-w)^m * g y) z at hd
  rw [xiSlope, hz, hd]
  erw [hD]
  simp only [Pi.pow_apply]
  unfold f
  have e : (z-w)^m = (z-w)^(m-1)*(z-w) := by rw [← pow_succ, Nat.sub_add_cancel hm]
  rw [e]
  field_simp


theorem lambda_same_residue {w r : ℂ} (h0 : w ≠ 0) (h1 : w ≠ 1)
    (h : ResidueLimit xiSlope w r) : ResidueLimit lambdaSlope w r := by
  let f := fun z : ℂ => (z-w)*(1/z+1/(z-1))
  have hc : ContinuousAt f w := (continuousAt_id.sub continuousAt_const).mul
    ((continuousAt_const.div continuousAt_id h0).add
      (continuousAt_const.div (continuousAt_id.sub continuousAt_const) (sub_ne_zero.mpr h1)))
  have ht : Tendsto f (𝓝[≠] w) (𝓝 0) := by
    simpa [f] using (hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto
  unfold ResidueLimit at *
  have he := h.sub ht
  rw [sub_zero] at he
  apply he.congr'
  filter_upwards [eventually_ne_nhdsWithin h0, eventually_ne_nhdsWithin h1,
    xi_punctured_nonzero w] with z hz hz' hx
  unfold f
  rw [← completion_pole_pair hz hz' hx]
  ring

def sixMoment (s : ℂ) := phaseWeight (π/2) sixJ s
def lambdaRemainder (s : ℂ) := poleFactor s / 2 * lambdaSlope s * sixMoment s

theorem six_moment_cont : Continuous sixMoment := by
  have hc : Continuous sixJ := by rw [funext six_primitive]; fun_prop
  exact intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (f := fun s u => (sixJ u : ℂ)*phaseWave s u)
    (by unfold Function.uncurry phaseWave; fun_prop) _ _

def ratio56Near (A : ℂ → ℂ) (w : ℂ) : Prop :=
  ∀ᶠ z in 𝓝[≠] w, xiSlope z ≠ 0 ∧
    phaseWeight (π/2) (deriv sixK) z = A z / xiSlope z

theorem pair_residues {w : ℂ} (hw : entireXi w = 0)
    {A : ℂ → ℂ} (ha : ratio56Near A w) :
    ∃ m : ℕ, 0 < m ∧
      ResidueLimit A w (-(w-1/2)^2/2 * (m*sixMoment w)) ∧
      ResidueLimit lambdaRemainder w (poleFactor w/2 * (m*sixMoment w)) := by
  obtain ⟨m,hm,hx⟩ := xi_order_residue hw
  have hn : ¬(w = 0 ∨ w = 1) := by
    intro he
    rw [(xi_endpoint_regular he).1] at hw
    norm_num at hw
  obtain ⟨h0,h1⟩ := not_or.mp hn
  have hl := lambda_same_residue h0 h1 hx
  have hc := six_moment_cont
  refine ⟨m,hm,?_,?_⟩
  · have hu : Continuous (fun z : ℂ => -(z-1/2)^2/2*sixMoment z) := by fun_prop
    have h := hx.times (hu.continuousAt (x := w))
    unfold ResidueLimit at *
    rw [show -(w-1/2)^2/2*((m:ℂ)*sixMoment w) = m*(-(w-1/2)^2/2*sixMoment w) by ring]
    apply h.congr'
    filter_upwards [ha] with z hz
    rw [(six_formula_ratio_iff z (A z) hz.1).mp hz.2, sixMoment]
    ring
  · have hu : Continuous (fun z : ℂ => poleFactor z/2*sixMoment z) := by
      unfold poleFactor
      fun_prop
    have h := hl.times (hu.continuousAt (x := w))
    unfold ResidueLimit at *
    rw [show poleFactor w/2*((m:ℂ)*sixMoment w) = m*(poleFactor w/2*sixMoment w) by ring]
    apply h.congr
    intro z
    unfold lambdaRemainder
    ring

def boundaryJump (s : ℂ) := phaseWave s (π/2) - phaseWave s (-(π/2))
def sinMoment (r : ℝ) (s : ℂ) := phaseWeight (π/2) (fun u => Real.sin (r*u)) s

theorem sin_moment_relation (r : ℝ) (s : ℂ) (hr : Real.sin (r*(π/2)) = 0) :
    ((s-1/2)^2+(r:ℂ)^2)*sinMoment r s =
    -(r:ℂ)*Real.cos (r*(π/2))*boundaryJump s := by
  let f := fun u : ℝ => Real.sin (r*u)
  let g := fun u : ℝ => Real.cos (r*u)
  have df : deriv f = fun u => g u*r := by
    funext u
    simpa [f,g] using ((hasDerivAt_id' u).const_mul r).sin.deriv
  have dg : deriv g = fun u => -f u*r := by
    funext u
    simpa [f,g] using ((hasDerivAt_id' u).const_mul r).cos.deriv
  have hf := phase_weight_parts (F := f) (π/2) (by unfold f; fun_prop)
    (by rw [df]; unfold g; fun_prop) s
  have hg := phase_weight_parts (F := g) (π/2) (by unfold g; fun_prop)
    (by rw [dg]; unfold f; fun_prop) s
  have hmul (h : ℝ → ℝ) (d : ℝ) : phaseWeight (π/2) (fun u => h u*d) s =
      (d:ℂ)*phaseWeight (π/2) h s := by
    unfold phaseWeight
    rw [← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_congr
    intro u _
    push_cast
    ring
  rw [df, hmul, show f (π/2) = 0 from hr,
    show f (-(π/2)) = 0 by simp [f,mul_neg,hr]] at hf
  rw [dg, show (fun u => -f u*r) = fun u => f u*(-r) by funext u;ring, hmul,
    show g (-(π/2)) = g (π/2) by simp [g,mul_neg]] at hg
  push_cast at hf hg
  change ((s-1/2)^2+(r:ℂ)^2)*phaseWeight (π/2) f s =
    -(r:ℂ)*g (π/2)*boundaryJump s
  unfold boundaryJump
  linear_combination -(s-1/2)*hf - (r:ℂ)*hg

theorem moment_expansion (s : ℂ) :
    sixMoment s = sinMoment 4 s / 24 + sinMoment 6 s / 12 + sinMoment 8 s / 24 := by
  let f := fun (r u : ℝ) => (Real.sin (r*u) : ℂ)*phaseWave s u
  have he (u : ℝ) : (sixJ u : ℂ)*phaseWave s u =
      f 4 u/24 + f 6 u/12 + f 8 u/24 := by
    rw [six_primitive]
    unfold f
    push_cast
    ring
  unfold sixMoment phaseWeight
  simp_rw [he]
  rw [intervalIntegral.integral_add, intervalIntegral.integral_add,
      intervalIntegral.integral_div, intervalIntegral.integral_div, intervalIntegral.integral_div]
  · rfl
  all_goals apply Continuous.intervalIntegrable; unfold f phaseWave; fun_prop

theorem moment_polynomial (s : ℂ) :
    let y := (s-1/2)^2
    (y+16)*(y+36)*(y+64)*sixMoment s = 2*(3*y-32)*boundaryJump s := by
  dsimp only
  have h4 := sin_moment_relation 4 s (by rw [show 4*(π/2) = 2*π by ring, Real.sin_two_pi])
  have h6 := sin_moment_relation 6 s (by rw [show 6*(π/2) = π+2*π by ring,
    Real.sin_add_two_pi, Real.sin_pi])
  have h8 := sin_moment_relation 8 s (by rw [show 8*(π/2) = 2*π+2*π by ring,
    Real.sin_add_two_pi, Real.sin_two_pi])
  rw [show 4*(π/2) = 2*π by ring, Real.cos_two_pi] at h4
  rw [show 6*(π/2) = π+2*π by ring, Real.cos_add_two_pi, Real.cos_pi] at h6
  rw [show 8*(π/2) = 2*π+2*π by ring, Real.cos_add_two_pi, Real.cos_two_pi] at h8
  push_cast at h4 h6 h8
  rw [moment_expansion]
  generalize (s-1/2)^2 = y at *
  linear_combination (y+36)*(y+64)/24*h4 + (y+16)*(y+64)/12*h6 + (y+16)*(y+36)/24*h8


theorem center_sq_im (w : ℂ) :
    ((w-1/2)^2).im = 2*(w.re-1/2)*w.im := by
  simp [pow_two, Complex.mul_im]
  ring

theorem jump_ne_offline {w : ℂ} (hw : w.re ≠ 1/2) : boundaryJump w ≠ 0 := by
  intro h
  have he := congrArg (fun z : ℂ => ‖z‖) (sub_eq_zero.mp h)
  simp only [phaseWave, Complex.norm_exp, Real.exp_eq_exp, Complex.mul_re,
    Complex.ofReal_re, Complex.ofReal_im, Complex.sub_re, Complex.div_ofNat_re,
    Complex.one_re] at he
  apply hw
  apply mul_right_cancel₀ Real.pi_ne_zero
  linarith

theorem moment_ne_offline {w : ℂ} (hi : w.im ≠ 0) (hw : w.re ≠ 1/2) :
    sixMoment w ≠ 0 := by
  intro h
  have he := moment_polynomial w
  dsimp only at he
  rw [h, mul_zero] at he
  have hz := (mul_eq_zero.mp he.symm).resolve_right (jump_ne_offline hw)
  have hu := (mul_eq_zero.mp hz).resolve_left (by norm_num)
  have hv := congrArg Complex.im hu
  simp only [Complex.sub_im, Complex.mul_im, center_sq_im] at hv
  norm_num at hv
  exact (sub_ne_zero.mpr hw) (hv.resolve_right hi)

open scoped ComplexConjugate

def residueSkew (A R : ℂ) := (A * conj R).im

theorem residue_skew_identity (w U : ℂ) :
    residueSkew (-(w-1/2)^2/2 * U) (poleFactor w/2 * U) =
      (extendedCorrection w).re * w.im * Complex.normSq U / 8 := by
  let y := (w-1/2)^2
  have hp : poleFactor w / 2 = (y-1/4)/4 := by unfold poleFactor y; ring
  have he : (-y/2*U) * conj ((y-1/4)/4*U) =
      (y/32 - y*conj y/8) * (U*conj U) := by
    simp only [map_mul, map_div₀, map_sub, map_one, map_ofNat]
    ring
  rw [residueSkew, hp, he, Complex.mul_conj, Complex.mul_conj]
  simp only [Complex.mul_im, Complex.ofReal_im, Complex.ofReal_re, Complex.sub_im,
    Complex.div_ofNat_im, y, center_sq_im, extendedCorrection, Complex.div_ofNat_re,
    Complex.sub_re, Complex.one_re]
  ring

theorem residue_skew_lock {w : ℂ} (hi : w.im ≠ 0) (m : ℕ) (hm : 0 < m) :
    residueSkew (-(w-1/2)^2/2*(m*sixMoment w))
      (poleFactor w/2*(m*sixMoment w)) = 0 ↔ (extendedCorrection w).re = 0 := by
  rw [residue_skew_identity]
  constructor
  · intro h
    by_contra hn
    have ho := mt (correction_lock_iff w).mpr hn
    have hu : (m:ℂ)*sixMoment w ≠ 0 := mul_ne_zero
      (Nat.cast_ne_zero.mpr hm.ne') (moment_ne_offline hi ho)
    exact (div_ne_zero (mul_ne_zero (mul_ne_zero hn hi)
      (Complex.normSq_pos.mpr hu).ne') (by norm_num : (8:ℝ) ≠ 0)) h
  · intro h
    rw [h]
    ring

theorem residue_formula56_iff {w : ℂ} (hw : entireXi w = 0) (hi : w.im ≠ 0)
    {A : ℂ → ℂ} (ha : ratio56Near A w) {α β : ℂ}
    (hA : ResidueLimit A w α) (hR : ResidueLimit lambdaRemainder w β) :
    residueSkew α β = 0 ↔ w.re = 1/2 := by
  obtain ⟨m,hm,h₁,h₂⟩ := pair_residues hw ha
  rw [tendsto_nhds_unique hA h₁, tendsto_nhds_unique hR h₂, residue_skew_lock hi m hm,
      correction_lock_iff]

theorem moment_reflection (s : ℂ) : sixMoment (1-s) = -sixMoment s := by
  have h := intervalIntegral.integral_comp_neg (a := -(π/2)) (b := π/2)
    (fun u : ℝ => (sixJ u : ℂ) * phaseWave s u)
  rw [neg_neg] at h
  unfold sixMoment phaseWeight
  rw [← h, ← intervalIntegral.integral_neg]
  apply intervalIntegral.integral_congr
  intro u _
  have ho : sixJ (-u) = -sixJ u := by
    simp [sixJ, cellPrimitive, cellB, mul_neg, Real.sin_neg]
    ring
  dsimp only
  rw [ho, Complex.ofReal_neg, neg_mul, neg_neg]
  unfold phaseWave
  rw [Complex.ofReal_neg, show (1/2-(1-s))*(u:ℂ) = (1/2-s)* -(u:ℂ) by ring]

theorem reflected_skew (w U : ℂ) :
    residueSkew (-(1-w-1/2)^2/2*(-U)) (poleFactor (1-w)/2*(-U)) =
    residueSkew (-(w-1/2)^2/2*U) (poleFactor w/2*U) := by
  rw [show -(1-w-1/2)^2/2*(-U) = -(-(w-1/2)^2/2*U) by ring,
    show poleFactor (1-w)/2*(-U) = -(poleFactor w/2*U) by unfold poleFactor;ring]
  simp [residueSkew]

theorem conjugate_skew (α β : ℂ) :
    residueSkew (conj α) (conj β) = -residueSkew α β := by
  simp [residueSkew, Complex.mul_im]
  ring

def candidate56 (s : ℂ) := xiSlope s * phaseWeight (π/2) (deriv sixK) s

theorem candidate56_reflection (s : ℂ) : candidate56 (1-s) = candidate56 s := by
  rw [candidate56, candidate56, xiSlope_reflect, six_derivative_transform,
    six_derivative_transform, ← show sixMoment (1-s) = phaseWeight (π/2) sixJ (1-s) from rfl,
    moment_reflection, sixMoment]
  ring

theorem remainder_reflection (s : ℂ) (h0 : s ≠ 0) (h1 : s ≠ 1) :
    lambdaRemainder (1-s) = lambdaRemainder s := by
  have he : lambdaSlope (1-s) = -lambdaSlope s := by
    have hu : (fun z : ℂ => completedRiemannZeta (1-z)) = completedRiemannZeta :=
      funext completedRiemannZeta_one_sub
    have hd := (differentiableAt_completedZeta (s := 1-s) (sub_ne_zero.mpr h1.symm)
      (by simpa using h0)).hasDerivAt.comp s ((hasDerivAt_id' s).const_sub 1)
    change HasDerivAt (fun z => completedRiemannZeta (1-z)) _ s at hd
    rw [hu] at hd
    have e := hd.deriv
    rw [lambdaSlope, lambdaSlope, completedRiemannZeta_one_sub, e]
    ring
  rw [lambdaRemainder, lambdaRemainder, he, moment_reflection,
    show poleFactor (1-s) = poleFactor s by unfold poleFactor; ring]
  ring

theorem candidate56_ratio {w : ℂ} (hw : entireXi w = 0) : ratio56Near candidate56 w := by
  obtain ⟨m,hm,h⟩ := xi_order_residue hw
  have hn : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  unfold ResidueLimit at h
  filter_upwards [h.eventually (eventually_ne_nhds hn)] with z hz
  have he : xiSlope z ≠ 0 := right_ne_zero_of_mul hz
  exact ⟨he, by rw [candidate56, mul_div_cancel_left₀ _ he]⟩

theorem strip_zero_xi {w : ℂ} (hp : 0 < w.re) (hz : riemannZeta w = 0) (h1 : w ≠ 1) :
    entireXi w = 0 := by
  have h0 : w ≠ 0 := by intro h; simp [h] at hp
  rw [riemannZeta_def_of_ne_zero h0, div_eq_zero_iff] at hz
  rw [entireXi_agrees h0 h1, hz.resolve_right (Complex.Gammaℝ_ne_zero_of_re_pos hp), mul_zero]

theorem nonreal_zero_test {w : ℂ} (hp : 0 < w.re) (hi : w.im ≠ 0)
    (hz : riemannZeta w = 0) :
    ∃ α β : ℂ, ResidueLimit candidate56 w α ∧ ResidueLimit lambdaRemainder w β ∧
      (residueSkew α β = 0 ↔ (extendedCorrection w).re = 0) := by
  have hw := strip_zero_xi hp hz (by intro h; simp [h] at hi)
  have ha := candidate56_ratio hw
  obtain ⟨m,hm,hA,hR⟩ := pair_residues hw ha
  exact ⟨_,_,hA,hR,residue_skew_lock hi m hm⟩

theorem continuous_numerator_lock {w : ℂ} (hw : entireXi w = 0) (hi : w.im ≠ 0)
    {A : ℂ → ℂ} (ha : ratio56Near A w) (hc : ContinuousAt A w) : w.re = 1/2 := by
  obtain ⟨_,_,_,hR⟩ := pair_residues hw ha
  have hA : ResidueLimit A w 0 := by
    have h : ContinuousAt (fun z => (z-w)*A z) w :=
      (continuousAt_id.sub continuousAt_const).mul hc
    simpa [ResidueLimit] using (h.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto
  exact (residue_formula56_iff hw hi ha hA hR).mp (by simp [residueSkew])

theorem continuous_numerator_silent {w : ℂ} (hw : entireXi w = 0)
    {A : ℂ → ℂ} (ha : ratio56Near A w) (hc : ContinuousAt A w) :
    phaseWeight (π/2) (deriv sixK) w = 0 := by
  obtain ⟨m,hm,hA,_⟩ := pair_residues hw ha
  have hZ : ResidueLimit A w 0 := by
    have h : ContinuousAt (fun z => (z-w)*A z) w :=
      (continuousAt_id.sub continuousAt_const).mul hc
    simpa [ResidueLimit] using (h.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto
  have he := tendsto_nhds_unique hA hZ
  rw [six_derivative_transform]
  apply mul_left_cancel₀ (Nat.cast_ne_zero.mpr hm.ne' : (m:ℂ) ≠ 0)
  unfold sixMoment at he
  linear_combination he

theorem lambda_residue_lock {w : ℂ} (hw : entireXi w = 0) (hi : w.im ≠ 0)
    (hR : ResidueLimit lambdaRemainder w 0) : (extendedCorrection w).re = 0 := by
  obtain ⟨_,_,hA,_⟩ := pair_residues hw (candidate56_ratio hw)
  rw [correction_lock_iff]
  exact (residue_formula56_iff hw hi (candidate56_ratio hw) hA hR).mp (by simp [residueSkew])

theorem correction_pair_refinement (m : ℕ) (hm : 0 < m) (w : ℂ) (u : ℝ) :
    insidePhase m w u * insidePhase m (1-w) u = 1 := by
  rw [inside_phase_eq m hm, inside_phase_eq m hm, phaseWave, phaseWave, ← Complex.exp_add,
      show (1/2-w)*(u:ℂ)+(1/2-(1-w))*u = 0 by ring, Complex.exp_zero]

theorem reflected_pair_not_lock :
    ∃ w : ℂ, 0 < w.re ∧ w.re < 1 ∧ w.im ≠ 0 ∧
      extendedCorrection w + extendedCorrection (1-w) = 0 ∧
      (∀ m : ℕ, 0 < m → ∀ u : ℝ, insidePhase m w u * insidePhase m (1-w) u = 1) ∧
      (extendedCorrection w).re ≠ 0 := by
  refine ⟨1/4+Complex.I, by norm_num, by norm_num, by norm_num, correction_pair _,
    fun m hm u => correction_pair_refinement m hm _ u, ?_⟩
  rw [ne_eq, correction_lock_iff]
  norm_num

#print axioms correction_lock_iff
#print axioms correction_pair
#print axioms xi_order_residue
#print axioms lambda_same_residue
#print axioms six_moment_cont
#print axioms pair_residues
#print axioms sin_moment_relation
#print axioms moment_expansion
#print axioms moment_polynomial
#print axioms center_sq_im
#print axioms jump_ne_offline
#print axioms moment_ne_offline
#print axioms residue_skew_identity
#print axioms residue_skew_lock
#print axioms residue_formula56_iff
#print axioms moment_reflection
#print axioms reflected_skew
#print axioms conjugate_skew
#print axioms candidate56_reflection
#print axioms remainder_reflection
#print axioms candidate56_ratio
#print axioms strip_zero_xi
#print axioms nonreal_zero_test
#print axioms continuous_numerator_lock
#print axioms continuous_numerator_silent
#print axioms lambda_residue_lock
#print axioms correction_pair_refinement
#print axioms reflected_pair_not_lock

/-! Independent transform on the paper's compact window, versus the meromorphic
numerator. Equation (5.6) is interpreted on a punctured neighborhood. -/
def windowFourier (A : ℝ → ℂ) (s : ℂ) :=
  ∫ x in (0:ℝ)..1, A x * Complex.exp (-Complex.I*s*x)

theorem window_fourier_cont {A : ℝ → ℂ} (hA : Continuous A) :
    Continuous (windowFourier A) := by
  exact intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (f := fun s x => A x * Complex.exp (-Complex.I*s*x))
    (by unfold Function.uncurry; fun_prop) _ _

theorem regular_residue_zero {B : ℂ → ℂ} {w : ℂ} (hc : ContinuousAt B w) :
    ResidueLimit B w 0 := by
  have h : ContinuousAt (fun z => (z-w)*B z) w :=
    (continuousAt_id.sub continuousAt_const).mul hc
  simpa [ResidueLimit] using (h.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto

theorem ratio56_local_limit {B : ℂ → ℂ} {w α m : ℂ}
    (hb : ResidueLimit B w α) (hl : ResidueLimit xiSlope w m) (hm : m ≠ 0) :
    Tendsto (fun s => B s / xiSlope s) (𝓝[≠] w) (𝓝 (α/m)) := by
  unfold ResidueLimit at *
  apply (hb.div hl hm).congr'
  filter_upwards [self_mem_nhdsWithin] with s hs
  exact mul_div_mul_left _ _ (sub_ne_zero.mpr (show s ≠ w from hs))

theorem regular_ratio_derivative {B K : ℂ → ℂ} {w m : ℂ}
    (hc : ContinuousAt B w) (hl : ResidueLimit xiSlope w m) (hm : m ≠ 0)
    (hk : ∀ᶠ z in 𝓝[≠] w, K z = B z / xiSlope z) (h0 : K w = 0) :
    HasDerivAt K (B w / m) w := by
  rw [hasDerivAt_iff_tendsto_slope, slope_fun_def_field, h0]
  unfold ResidueLimit at hl
  apply ((hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto.div hl hm).congr'
  filter_upwards [hk] with z hz
  simp only [Pi.div_apply, hz, sub_zero, div_div, mul_comm (z-w)]

theorem window_ratio_at_zero {A : ℝ → ℂ} (hA : Continuous A)
    {K : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0)
    (hk : ∀ᶠ z in 𝓝[≠] w, K z = windowFourier A z / xiSlope z)
    (hc : ContinuousAt K w) :
    ∃ m : ℕ, 0 < m ∧ K w = 0 ∧ HasDerivAt K (windowFourier A w / m) w := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  have hn : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  have ht : ContinuousAt (windowFourier A) w := (window_fourier_cont hA).continuousAt
  have h := ratio56_local_limit (regular_residue_zero ht) hl hn
  rw [zero_div] at h
  have h0 : K w = 0 := tendsto_nhds_unique hc.continuousWithinAt.tendsto (h.congr' (hk.mono fun _ hz => hz.symm))
  exact ⟨m,hm,h0,regular_ratio_derivative ht hl hn hk h0⟩

theorem window_mode_residue {A : ℝ → ℂ} (hA : Continuous A)
    {K : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0)
    (hk : ∀ᶠ z in 𝓝[≠] w, K z = windowFourier A z / xiSlope z)
    (hc : ContinuousAt K w) (x : ℂ) :
    ResidueLimit (fun z => xiSlope z * K z * Complex.exp (Complex.I*z*x)) w 0 := by
  obtain ⟨_,_,h0,_⟩ := window_ratio_at_zero hA hw hk hc
  obtain ⟨m,_,hl⟩ := xi_order_residue hw
  have he : ContinuousAt (fun z => Complex.exp (Complex.I*z*x)) w := by fun_prop
  simpa only [h0, mul_zero, zero_mul] using (hl.times hc).times he

theorem window_both_silent {A : ℝ → ℂ} (hA : Continuous A)
    {w : ℂ} (hw : entireXi w = 0) (hi : w.im ≠ 0)
    (ha : ratio56Near (windowFourier A) w) :
    ResidueLimit (windowFourier A) w 0 ∧ ResidueLimit lambdaRemainder w 0 := by
  have hc : ContinuousAt (windowFourier A) w := (window_fourier_cont hA).continuousAt
  obtain ⟨m,_,hα,hβ⟩ := pair_residues hw ha
  have hz := regular_residue_zero hc
  have he := tendsto_nhds_unique hα hz
  have hn : w - 1/2 ≠ 0 := by
    intro h
    rw [sub_eq_zero.mp h] at hi
    simp at hi
  have hu := (mul_eq_zero.mp he).resolve_left
    (div_ne_zero (neg_ne_zero.mpr (pow_ne_zero 2 hn)) (by norm_num))
  rw [hu, mul_zero] at hβ
  exact ⟨hz, hβ⟩

theorem meromorphic_restore {B K : ℂ → ℂ} {w α m : ℂ}
    (hb : ResidueLimit B w α) (hl : ResidueLimit xiSlope w m) (hm : m ≠ 0)
    (hk : ∀ᶠ z in 𝓝[≠] w, K z = B z / xiSlope z) (hc : ContinuousAt K w) :
    α = m*K w := by
  have he : K w = α/m := tendsto_nhds_unique hc.continuousWithinAt.tendsto
    ((ratio56_local_limit hb hl hm).congr' (hk.mono fun _ hz => hz.symm))
  rw [he, mul_div_cancel₀ _ hm]

/-- Remove a common oscillating amplitude without choosing a phase for either mode. -/
def normalizedResidue (α β : ℂ) := α / (α + 2*β)

theorem residue_weighted_sum (w U : ℂ) :
    -(w-1/2)^2/2*U + 2*(poleFactor w/2*U) = -U/8 := by
  unfold poleFactor
  ring

theorem normalized_residue_pair (w U : ℂ) (hu : U ≠ 0) :
    normalizedResidue (-(w-1/2)^2/2*U) (poleFactor w/2*U) = 4*(w-1/2)^2 := by
  rw [normalizedResidue, residue_weighted_sum]
  field_simp
  ring

theorem normalized_residue_56 {w : ℂ} (hw : entireXi w = 0)
    {A : ℂ → ℂ} (ha : ratio56Near A w) {α β : ℂ}
    (hα : ResidueLimit A w α) (hβ : ResidueLimit lambdaRemainder w β) (hn : α ≠ 0) :
    α + 2*β ≠ 0 ∧ (normalizedResidue α β).im = 8*(w.re-1/2)*w.im := by
  obtain ⟨m,_,h₁,h₂⟩ := pair_residues hw ha
  rw [tendsto_nhds_unique hα h₁] at hn ⊢
  rw [tendsto_nhds_unique hβ h₂]
  have hu := right_ne_zero_of_mul hn
  constructor
  · rw [residue_weighted_sum]
    exact div_ne_zero (neg_ne_zero.mpr hu) (by norm_num)
  · rw [normalized_residue_pair _ _ hu]
    rw [Complex.mul_im, center_sq_im]
    norm_num
    ring

theorem normalized_residue_common (α β c : ℂ) (hc : c ≠ 0) :
    normalizedResidue (c*α) (c*β) = normalizedResidue α β := by
  unfold normalizedResidue
  rw [show c*α + 2*(c*β) = c*(α+2*β) by ring, mul_div_mul_left _ _ hc]

theorem residue_skew_common (α β c : ℂ) :
    residueSkew (c*α) (c*β) = Complex.normSq c * residueSkew α β := by
  unfold residueSkew
  rw [map_mul, show c*α*(conj c*conj β) = (c*conj c)*(α*conj β) by ring,
    Complex.mul_conj]
  simp [Complex.mul_im]

theorem skew_decay_suppresses_both {α β : ℂ} (hn : residueSkew α β ≠ 0)
    (c : ℕ → ℂ)
    (hd : Tendsto (fun j => residueSkew (c j*α) (c j*β)) atTop (𝓝 0)) :
    Tendsto (fun j => Complex.normSq (c j*α)) atTop (𝓝 0) ∧
    Tendsto (fun j => Complex.normSq (c j*β)) atTop (𝓝 0) := by
  simp only [residue_skew_common] at hd
  have h : Tendsto (fun j => Complex.normSq (c j)) atTop (𝓝 0) := by
    simpa [hn] using hd.div_const (residueSkew α β)
  constructor
  · simpa [map_mul] using h.mul_const (Complex.normSq α)
  · simpa [map_mul] using h.mul_const (Complex.normSq β)

#print axioms window_fourier_cont
#print axioms regular_residue_zero
#print axioms ratio56_local_limit
#print axioms regular_ratio_derivative
#print axioms window_ratio_at_zero
#print axioms window_mode_residue
#print axioms window_both_silent
#print axioms meromorphic_restore
#print axioms residue_weighted_sum
#print axioms normalized_residue_pair
#print axioms normalized_residue_56
#print axioms normalized_residue_common
#print axioms residue_skew_common
#print axioms skew_decay_suppresses_both

/-- First-order observation on a punctured neighborhood. No choice of Q w is needed. -/
theorem pole_observation {B Q : ℂ → ℂ} {w m : ℂ}
    (hc : ContinuousAt B w) (hl : ResidueLimit xiSlope w m) (hm : m ≠ 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = B s / xiSlope s) (x : ℝ) :
    Tendsto (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x))
      (𝓝[≠] w) (𝓝 (B w / m * Complex.exp (Complex.I*w*x))) := by
  have he : ContinuousAt (fun s : ℂ => Complex.exp (Complex.I*s*x)) w := by fun_prop
  apply Tendsto.mul _ he.continuousWithinAt.tendsto
  unfold ResidueLimit at hl
  apply ((hc.continuousWithinAt (s := ({w}ᶜ : Set ℂ))).tendsto.div hl hm).congr'
  filter_upwards [hq] with s hs
  simp only [Pi.div_apply, hs, div_div, mul_comm (s-w)]

theorem mode_height (w b : ℂ) (hb : b ≠ 0) :
    Real.log (‖b * Complex.exp (Complex.I*w*(0:ℝ))‖ /
      ‖b * Complex.exp (Complex.I*w*(1:ℝ))‖) = w.im := by
  simp only [Complex.ofReal_zero, Complex.ofReal_one, mul_zero, mul_one, Complex.exp_zero,
    norm_mul, Complex.norm_exp, Complex.mul_re, Complex.I_re, Complex.I_im, zero_mul,
    one_mul, zero_sub, Real.exp_neg]
  rw [div_mul_eq_div_div, div_self (norm_ne_zero_iff.mpr hb), div_inv_eq_mul, one_mul,
    Real.log_exp]

/-- For a single isolated mode, the two limiting magnitudes determine the height. -/
theorem window_height_from_limits {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0) (hn : windowFourier A w ≠ 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s) :
    ∃ M : ℝ → ℂ, (∀ x : ℝ, Tendsto
      (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) ∧
      (∀ x, M x ≠ 0) ∧ Real.log (‖M 0‖ / ‖M 1‖) = w.im := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  have h : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  exact ⟨fun x => windowFourier A w / m * Complex.exp (Complex.I*w*x),
    pole_observation (window_fourier_cont hA).continuousAt hl h hq,
    fun _ => mul_ne_zero (div_ne_zero hn h) (Complex.exp_ne_zero _),
    mode_height w _ (div_ne_zero hn h)⟩

#print axioms pole_observation
#print axioms mode_height
#print axioms window_height_from_limits

/-! Centered phase of one recovered mode. The Fourier variable x is real. -/
def modeTransfer (w : ℂ) (x : ℝ) := Complex.exp (Complex.I*(w-1/2)*x)

def phaseTest (M : ℝ → ℂ) (x : ℝ) :=
  (Complex.exp (-Complex.I*x/2) * M x * conj (M 0)).im

theorem phase_test_formula (w b : ℂ) (x : ℝ) :
    phaseTest (fun t : ℝ => b * Complex.exp (Complex.I*w*t)) x =
      Complex.normSq b * (Real.exp (-w.im*x) * Real.sin ((w.re-1/2)*x)) := by
  unfold phaseTest
  simp only [Complex.ofReal_zero, mul_zero, Complex.exp_zero, mul_one]
  rw [show Complex.exp (-Complex.I*x/2) * (b * Complex.exp (Complex.I*w*x)) * conj b =
      (b * conj b) * modeTransfer w x by
        unfold modeTransfer
        rw [show Complex.I*(w-1/2)*x = -Complex.I*x/2 + Complex.I*w*x by ring,
          Complex.exp_add]
        ring, Complex.mul_conj, Complex.mul_im, Complex.ofReal_im, zero_mul, add_zero,
      Complex.ofReal_re, modeTransfer, Complex.exp_im]
  norm_num [Complex.mul_re, Complex.mul_im]

theorem phase_test_lock {w b : ℂ} (hl : 0 < w.re) (hr : w.re < 1) (hb : b ≠ 0)
    {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) :
    phaseTest (fun t : ℝ => b * Complex.exp (Complex.I*w*t)) x = 0 ↔ w.re = 1/2 := by
  rw [phase_test_formula, mul_eq_zero, or_iff_right (Complex.normSq_pos.mpr hb).ne',
      mul_eq_zero, or_iff_right (Real.exp_pos _).ne']
  constructor
  · intro hs
    rcases lt_trichotomy w.re (1/2) with h|h|h
    · have hp := Real.sin_pos_of_pos_of_lt_pi
        (neg_pos.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr h) hx))
        (by nlinarith [Real.two_le_pi, mul_pos hl hx])
      rw [Real.sin_neg, hs] at hp
      linarith
    · exact h
    · exact False.elim ((Real.sin_pos_of_pos_of_lt_pi (mul_pos (sub_pos.mpr h) hx)
        (by nlinarith [Real.two_le_pi, mul_lt_mul_of_pos_right hr hx])).ne' hs)
  · intro h
    simp [h]

theorem phase_refine (w : ℂ) (x : ℝ) (m : ℕ) (hm : 0 < m) :
    modeTransfer w (x/m) ^ m = modeTransfer w x := by
  have h : (m : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  unfold modeTransfer
  rw [← Complex.exp_nat_mul, Complex.ofReal_div, Complex.ofReal_natCast]
  congr 1
  field_simp

theorem phase_refine_twice (w : ℂ) (x : ℝ) (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    (modeTransfer w (x/(m*n : ℕ)) ^ n) ^ m = modeTransfer w x := by
  rw [← pow_mul, Nat.mul_comm n m, phase_refine _ _ _ (Nat.mul_pos hm hn)]

theorem phase_reciprocal (w : ℂ) (x : ℝ) :
    modeTransfer w x * modeTransfer (1-w) x = 1 := by
  unfold modeTransfer
  rw [← Complex.exp_add, show Complex.I*(w-1/2)*x + Complex.I*(1-w-1/2)*x = 0 by ring,
    Complex.exp_zero]

theorem phase_refinement_counterexample :
    ∃ w : ℂ, 0 < w.re ∧ w.re < 1 ∧ w.im ≠ 0 ∧
      (∀ m : ℕ, 0 < m → ∀ u : ℝ, insidePhase m w u * insidePhase m (1-w) u = 1) ∧
      (∀ x : ℝ, modeTransfer w x * modeTransfer (1-w) x = 1) ∧
      ∀ m : ℕ, 0 < m → ∀ b : ℂ, b ≠ 0 →
        phaseTest (fun t : ℝ => b * Complex.exp (Complex.I*w*t)) (1/m) ≠ 0 := by
  obtain ⟨w,hl,hr,hi,_,hp,hne⟩ := reflected_pair_not_lock
  refine ⟨w,hl,hr,hi,hp,phase_reciprocal w,?_⟩
  intro m hm b hb
  have h : (1:ℝ) ≤ m := by exact_mod_cast hm
  rw [ne_eq, phase_test_lock hl hr hb (by positivity) (one_div_le_one_div_of_le
    (by norm_num : (0:ℝ) < 1) h |>.trans (by norm_num))]
  exact mt (correction_lock_iff w).mpr hne

theorem window_phase_from_limits {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0) (hn : windowFourier A w ≠ 0)
    (hl : 0 < w.re) (hr : w.re < 1)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s) :
    ∃ M : ℝ → ℂ, (∀ x : ℝ, Tendsto
      (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) ∧
      (∀ x, M x ≠ 0) ∧ Real.log (‖M 0‖ / ‖M 1‖) = w.im ∧
      ∀ x : ℝ, 0 < x → x ≤ 1 → (phaseTest M x = 0 ↔ w.re = 1/2) := by
  obtain ⟨m,hm,hres⟩ := xi_order_residue hw
  have h : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  have hb := div_ne_zero hn h
  exact ⟨fun x => windowFourier A w / m * Complex.exp (Complex.I*w*x),
    pole_observation (window_fourier_cont hA).continuousAt hres h hq,
    fun _ => mul_ne_zero hb (Complex.exp_ne_zero _),
    mode_height w _ hb, fun _ hx hx1 => phase_test_lock hl hr hb hx hx1⟩

/-- A shrinking step makes the raw test vanish even off the line.
    Its derivative retains the displacement. -/
theorem phase_test_slope (w b : ℂ) :
    HasDerivAt (phaseTest (fun t : ℝ => b * Complex.exp (Complex.I*w*t)))
      (Complex.normSq b * (w.re-1/2)) 0 := by
  have h := (((hasDerivAt_id' (0:ℝ)).const_mul (-w.im)).exp.mul
    ((hasDerivAt_id' (0:ℝ)).const_mul (w.re-1/2)).sin).const_mul (Complex.normSq b)
  simp only [funext (phase_test_formula w b)]
  simpa using h

#print axioms phase_test_formula
#print axioms phase_test_lock
#print axioms phase_refine
#print axioms phase_refine_twice
#print axioms phase_reciprocal
#print axioms phase_refinement_counterexample
#print axioms window_phase_from_limits
#print axioms phase_test_slope

/-- Refinement index n is independent of the multiplicity of a pole. -/
def scaledPhase (a : ℝ) (M : ℝ → ℂ) (n : ℕ) :=
  (n:ℝ) * phaseTest M (1/(2*a*n))

def isolatedMode (w b : ℂ) (x : ℝ) := b * Complex.exp (Complex.I*w*x)

theorem scaled_phase_limit {a : ℝ} (ha : 0 < a) (w b : ℂ) :
    Tendsto (scaledPhase a (isolatedMode w b)) atTop
      (𝓝 (Complex.normSq b * (w.re-1/2) / (2*a))) := by
  have hv : Tendsto (fun n : ℕ => 1/(2*a*n)) atTop (𝓝[≠] (0:ℝ)) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · simpa [div_eq_mul_inv, mul_comm] using
        tendsto_one_div_atTop_nhds_zero_nat.const_mul (1/(2*a))
    · filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
      exact (show 0 < 1/(2*a*n) by positivity).ne'
  have h := hasDerivAt_iff_tendsto_slope.mp (phase_test_slope w b)
  have hz : phaseTest (isolatedMode w b) 0 = 0 := by
    unfold isolatedMode
    rw [phase_test_formula]
    simp
  rw [slope_fun_def_field] at h
  apply ((h.comp hv).div_const (2*a)).congr'
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  unfold isolatedMode at hz ⊢
  simp only [Function.comp_apply, hz, sub_zero, scaledPhase]
  field_simp

theorem scaled_phase_lock {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0) :
    Tendsto (scaledPhase a (isolatedMode w b)) atTop (𝓝 0) ↔ w.re = 1/2 := by
  have h := scaled_phase_limit ha w b
  constructor
  · intro hz
    have he := tendsto_nhds_unique h hz
    have hn : 2*a ≠ 0 := by positivity
    simpa [div_eq_zero_iff, hn, (Complex.normSq_pos.mpr hb).ne', sub_eq_zero] using he
  · intro hw
    simpa [hw] using h

theorem scaled_phase_factor (a : ℝ) (w b : ℂ) (n : ℕ) :
    scaledPhase a (isolatedMode w b) n =
      Complex.normSq b * scaledPhase a (isolatedMode w 1) n := by
  unfold scaledPhase isolatedMode
  rw [phase_test_formula, phase_test_formula, map_one, one_mul]
  ring

/-- Even if the normalization changes with n, off-line cancellation requires
    loss of the squared amplitude. -/
theorem varying_phase_lock {a : ℝ} (ha : 0 < a) (w : ℂ) (b : ℕ → ℂ) :
    Tendsto (fun n => scaledPhase a (isolatedMode w (b n)) n) atTop (𝓝 0) ↔
      w.re = 1/2 ∨ Tendsto (fun n => Complex.normSq (b n)) atTop (𝓝 0) := by
  have hu := scaled_phase_limit ha w 1
  simp only [map_one, one_mul] at hu
  constructor
  · intro h
    by_cases hw : w.re = 1/2
    · exact Or.inl hw
    right
    have hn := div_ne_zero (sub_ne_zero.mpr hw) (show 2*a ≠ 0 by positivity)
    have hd := h.div hu hn
    rw [zero_div] at hd
    apply hd.congr'
    filter_upwards [hu.eventually (isOpen_ne.mem_nhds hn)] with n hne
    exact (congrArg (fun z => z / scaledPhase a (isolatedMode w 1) n)
      (scaled_phase_factor a w (b n) n)).trans (mul_div_cancel_right₀ _ hne)
  · rintro (hw|hb)
    · unfold isolatedMode
      simp [scaledPhase, phase_test_formula, hw]
    · have h := hb.mul hu
      rw [zero_mul] at h
      exact h.congr' (Eventually.of_forall fun n => (scaled_phase_factor a w (b n) n).symm)

theorem six_scaled_phase_lock {w : ℂ} (hi : w.im ≠ 0) :
    Tendsto (scaledPhase (π/2) (isolatedMode w (phaseWeight (π/2) (deriv sixK) w)))
      atTop (𝓝 0) ↔ w.re = 1/2 := by
  by_cases hw : w.re = 1/2
  · simpa [hw] using scaled_phase_limit (show 0 < π/2 by positivity) w
      (phaseWeight (π/2) (deriv sixK) w)
  apply scaled_phase_lock (by positivity)
  rw [six_derivative_transform]
  have hn : w - 1/2 ≠ 0 := by
    intro h
    rw [sub_eq_zero.mp h] at hi
    simp at hi
  exact mul_ne_zero (div_ne_zero (neg_ne_zero.mpr (pow_ne_zero 2 hn)) (by norm_num))
    (moment_ne_offline hi hw)

theorem window_scaled_phase {a : ℝ} (ha : 0 < a) {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0) (hn : windowFourier A w ≠ 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s) :
    ∃ M : ℝ → ℂ, (∀ x : ℝ, Tendsto
      (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) ∧
      (∀ x, M x ≠ 0) ∧ (Tendsto (scaledPhase a M) atTop (𝓝 0) ↔ w.re = 1/2) := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  have h : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hm.ne'
  exact ⟨isolatedMode w (windowFourier A w / m),
    pole_observation (window_fourier_cont hA).continuousAt hl h hq,
    fun _ => mul_ne_zero (div_ne_zero hn h) (Complex.exp_ne_zero _),
    scaled_phase_lock ha w (div_ne_zero hn h)⟩


/-- Optional second spatial weighting of an already isolated mode. This changes the observation. -/
def taperedMode (N : ℝ → ℝ) (w b : ℂ) (x : ℝ) :=
  (N (1/2+x) : ℂ) * isolatedMode w b x

theorem tapered_phase_limit {a : ℝ} (ha : 0 < a) (w b : ℂ) {N : ℝ → ℝ}
    (hc : ContinuousAt N (1/2)) :
    Tendsto (scaledPhase a (taperedMode N w b)) atTop
      (𝓝 ((N (1/2))^2 * (Complex.normSq b * (w.re-1/2) / (2*a)))) := by
  have hv : Tendsto (fun n : ℕ => 1/(2*a*n)) atTop (𝓝 (0:ℝ)) := by
    simpa [div_eq_mul_inv, mul_comm] using
      tendsto_one_div_atTop_nhds_zero_nat.const_mul (1/(2*a))
  have ht := hv.const_add (1/2)
  rw [add_zero] at ht
  rw [pow_two]
  apply (((hc.tendsto.comp ht).mul_const (N (1/2))).mul (scaled_phase_limit ha w b)).congr
  intro n
  simp only [Function.comp_apply, scaledPhase, phaseTest, taperedMode, add_zero, map_mul,
    Complex.conj_ofReal, Complex.mul_im, Complex.mul_re, Complex.ofReal_im, Complex.ofReal_re]
  ring

theorem tapered_phase_lock {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    {N : ℝ → ℝ} (hc : ContinuousAt N (1/2)) (hn : N (1/2) ≠ 0) :
    Tendsto (scaledPhase a (taperedMode N w b)) atTop (𝓝 0) ↔ w.re = 1/2 := by
  have h := tapered_phase_limit ha w b hc
  constructor
  · intro hz
    have he := tendsto_nhds_unique h hz
    have hd : 2*a ≠ 0 := by positivity
    replace he := (mul_eq_zero.mp he).resolve_left (pow_ne_zero 2 hn)
    simpa [div_eq_zero_iff, hd, (Complex.normSq_pos.mpr hb).ne', sub_eq_zero] using he
  · intro hw
    simpa [hw] using h


/-- The continued level-six spatial product, centered at x = 1/2. -/
def sixSpatial (x : ℝ) := sixK (π*x-π/2)

/-- Comparison only. The extra taper is absent from the first-order mode of (5.6). -/
theorem six_spatial_limit (w b : ℂ) :
    Tendsto (scaledPhase (π/2) (taperedMode sixSpatial w b)) atTop
      (𝓝 (Complex.normSq b * (w.re-1/2) / (4*π))) := by
  have hc : Continuous sixSpatial := by
    unfold sixSpatial
    simp only [six_profile]
    fun_prop
  have hm : sixSpatial (1/2) = -1/2 := by
    rw [sixSpatial, show π*(1/2)-π/2 = 0 by ring, six_profile]
    norm_num
  have h := tapered_phase_limit (show 0 < π/2 by positivity) w b hc.continuousAt
  rw [hm] at h
  convert h using 2
  ring

theorem six_spatial_probe :
    (∀ m : ℕ, 0 < m → ∀ u : ℝ,
      insidePhase m (1/4+Complex.I) u * insidePhase m (1-(1/4+Complex.I)) u = 1) ∧
    Tendsto (scaledPhase (π/2) (taperedMode sixSpatial (1/4+Complex.I) 1)) atTop
      (𝓝 (-1/(16*π))) ∧
    ¬ Tendsto (scaledPhase (π/2) (taperedMode sixSpatial (1/4+Complex.I) 1)) atTop (𝓝 0) := by
  have h := six_spatial_limit (1/4+Complex.I) 1
  have he : Complex.normSq 1 * ((1/4+Complex.I).re-1/2) / (4*π) = -1/(16*π) := by
    norm_num
    ring
  rw [he] at h
  exact ⟨fun m hm u => correction_pair_refinement m hm _ u, h, fun hz =>
    (div_ne_zero (by norm_num) (by positivity)) (tendsto_nhds_unique h hz)⟩

#print axioms scaled_phase_limit
#print axioms scaled_phase_lock
#print axioms scaled_phase_factor
#print axioms varying_phase_lock
#print axioms six_scaled_phase_lock
#print axioms window_scaled_phase
#print axioms tapered_phase_limit
#print axioms tapered_phase_lock
#print axioms six_spatial_limit
#print axioms six_spatial_probe

/-! Equation (5.6) with the spatial calibration inside the transform.
    The coefficient is first-order. It is not the value of the quotient at a zero. -/
def firstOrderAmplitude (A : ℝ → ℂ) (w : ℂ) (m : ℕ) := windowFourier A w / m

theorem amplitude_calibrated {A : ℝ → ℂ} {N D : ℝ → ℝ}
    (hcal : ∀ x ∈ Ioo (0:ℝ) 1, A x = ↑(N x * D x)) (w : ℂ) (m : ℕ) :
    firstOrderAmplitude A w m =
      (∫ x in (0:ℝ)..1, (↑(N x * D x) : ℂ) * Complex.exp (-Complex.I*w*x)) / m := by
  unfold firstOrderAmplitude windowFourier
  congr 1
  rw [intervalIntegral.integral_of_le zero_le_one, intervalIntegral.integral_of_le zero_le_one,
    MeasureTheory.integral_Ioc_eq_integral_Ioo, MeasureTheory.integral_Ioc_eq_integral_Ioo]
  refine MeasureTheory.setIntegral_congr_fun measurableSet_Ioo fun x hx => ?_
  rw [hcal x hx]

theorem observed_mode_unique {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} {m : ℕ} (hm : 0 < m) (hl : ResidueLimit xiSlope w m)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s)
    {M : ℝ → ℂ} (hM : ∀ x : ℝ, Tendsto
      (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) :
    M = isolatedMode w (firstOrderAmplitude A w m) := by
  funext x
  exact tendsto_nhds_unique (hM x) (pole_observation (window_fourier_cont hA).continuousAt
    hl (Nat.cast_ne_zero.mpr hm.ne') hq x)

theorem observed_phase_limit {a : ℝ} (ha : 0 < a) {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s) :
    ∃ m : ℕ, 0 < m ∧ ResidueLimit xiSlope w m ∧
      ∀ M : ℝ → ℂ, (∀ x : ℝ, Tendsto
        (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) →
      Tendsto (scaledPhase a M) atTop
        (𝓝 (Complex.normSq (firstOrderAmplitude A w m) * (w.re-1/2) / (2*a))) := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  refine ⟨m,hm,hl,?_⟩
  intro M hM
  rw [observed_mode_unique hA hm hl hq hM]
  exact scaled_phase_limit ha _ _

def sixInput (x : ℝ) : ℂ := sixSpatial x

theorem six_input_continuous : Continuous sixInput := by
  unfold sixInput sixSpatial
  simp only [six_profile]
  fun_prop

theorem six_input_phase_limit (w : ℂ) (m : ℕ) :
    Tendsto (scaledPhase (π/2) (isolatedMode w (firstOrderAmplitude sixInput w m))) atTop
      (𝓝 (Complex.normSq (firstOrderAmplitude sixInput w m) * (w.re-1/2) / π)) := by
  simpa only [show 2*(π/2) = π by ring] using
    scaled_phase_limit (show 0 < π/2 by positivity) w (firstOrderAmplitude sixInput w m)

theorem second_taper_changes_mode (w : ℂ) {b : ℂ} (hb : b ≠ 0) :
    taperedMode sixSpatial w b ≠ isolatedMode w b := by
  intro he
  have hm : sixSpatial (1/2) = -1/2 := by
    rw [sixSpatial, show π*(1/2)-π/2 = 0 by ring, six_profile]
    norm_num
  have h := congrFun he 0
  simp only [taperedMode, isolatedMode, add_zero, hm, Complex.ofReal_zero, mul_zero,
    Complex.exp_zero, mul_one] at h
  have hc := mul_right_cancel₀ hb (h.trans (one_mul b).symm)
  norm_num at hc

theorem six_amplitude_normalized_once (w : ℂ) (m : ℕ) :
    firstOrderAmplitude sixInput w m =
      (∫ x in (0:ℝ)..1,
        (↑(signedN (π/2) 6 (fun _ => 1) (fun _ => 0) x * bareReal (π/2) x) : ℂ) *
          Complex.exp (-Complex.I*w*x)) / m := by
  apply amplitude_calibrated (N := signedN (π/2) 6 (fun _ => 1) (fun _ => 0))
    (D := bareReal (π/2))
  intro x hx
  have h := six_normalized hx
  unfold normalized2 phase2 at h
  rw [show 2*(π/2) = π by ring] at h
  unfold sixInput sixSpatial
  rw [h]

theorem six_first_order_observation {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier sixInput s / xiSlope s) :
    ∃ m : ℕ, 0 < m ∧ ResidueLimit xiSlope w m ∧
      (∀ x : ℝ, Tendsto (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x))
        (𝓝[≠] w) (𝓝 (isolatedMode w (firstOrderAmplitude sixInput w m) x))) ∧
      Tendsto (scaledPhase (π/2) (isolatedMode w (firstOrderAmplitude sixInput w m)))
        atTop (𝓝 (Complex.normSq (firstOrderAmplitude sixInput w m) * (w.re-1/2) / π)) := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  exact ⟨m,hm,hl,pole_observation (window_fourier_cont six_input_continuous).continuousAt hl
    (Nat.cast_ne_zero.mpr hm.ne') hq, six_input_phase_limit w m⟩

#print axioms amplitude_calibrated
#print axioms observed_mode_unique
#print axioms observed_phase_limit
#print axioms six_input_continuous
#print axioms six_input_phase_limit
#print axioms second_taper_changes_mode
#print axioms six_amplitude_normalized_once
#print axioms six_first_order_observation

/-! Translated 2a-lattice. The integer cell and real shift are independent of
    the positive subdivision index. The recovered mode is normalized only locally. -/
def latticeBase (a : ℝ) (n : ℤ) (r : ℝ) := ((n:ℝ)+r)/(2*a)

def translatedPhase (a : ℝ) (M : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :=
  scaledPhase a (fun h => M (latticeBase a n r + h)) m

def localPhase (a : ℝ) (M : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :=
  translatedPhase a M n r m / Complex.normSq (M (latticeBase a n r))

theorem lattice_substep {a : ℝ} (ha : 0 < a) (n : ℤ) (r : ℝ) {m : ℕ} (hm : 0 < m) :
    latticeBase a n (r+1/m) = latticeBase a n r + 1/(2*a*m) := by
  unfold latticeBase
  field_simp
  ring

theorem isolated_mode_translate (w b : ℂ) (x : ℝ) :
    (fun h : ℝ => isolatedMode w b (x+h)) = isolatedMode w (isolatedMode w b x) := by
  funext h
  simp only [isolatedMode, Complex.ofReal_add, mul_add, Complex.exp_add, mul_assoc]

theorem mode_local_power (w b : ℂ) (x : ℝ) :
    Complex.normSq (isolatedMode w b x) = Complex.normSq b * Real.exp (-2*w.im*x) := by
  rw [isolatedMode, map_mul, Complex.normSq_eq_norm_sq (Complex.exp _), Complex.norm_exp, sq,
    ← Real.exp_add]
  norm_num [Complex.mul_re, Complex.mul_im]
  left
  ring

theorem translated_phase_limit {a : ℝ} (ha : 0 < a) (w b : ℂ) (n : ℤ) (r : ℝ) :
    Tendsto (translatedPhase a (isolatedMode w b) n r) atTop
      (𝓝 (Complex.normSq b * Real.exp (-2*w.im*latticeBase a n r) *
        (w.re-1/2) / (2*a))) := by
  unfold translatedPhase
  rw [isolated_mode_translate, ← mode_local_power]
  exact scaled_phase_limit ha w _

/-- Offset independence holds before taking any limit. -/
theorem local_phase_exact (a : ℝ) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    (n : ℤ) (r : ℝ) (m : ℕ) :
    localPhase a (isolatedMode w b) n r m = scaledPhase a (isolatedMode w 1) m := by
  have hn : isolatedMode w b (latticeBase a n r) ≠ 0 := mul_ne_zero hb (Complex.exp_ne_zero _)
  rw [localPhase, translatedPhase, isolated_mode_translate, scaled_phase_factor,
    mul_div_cancel_left₀ _ (Complex.normSq_pos.mpr hn).ne']

theorem local_phase_moving_limit {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    (n : ℕ → ℤ) (r : ℕ → ℝ) :
    Tendsto (fun m => localPhase a (isolatedMode w b) (n m) (r m) m) atTop
      (𝓝 ((w.re-1/2)/(2*a))) := by
  simp only [local_phase_exact a w hb]
  simpa only [map_one, one_mul] using scaled_phase_limit ha w 1

theorem local_phase_limit {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    (n : ℤ) (r : ℝ) :
    Tendsto (localPhase a (isolatedMode w b) n r) atTop (𝓝 ((w.re-1/2)/(2*a))) :=
  local_phase_moving_limit ha w hb (fun _ => n) (fun _ => r)

theorem local_phase_lock {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    (n : ℤ) (r : ℝ) :
    Tendsto (localPhase a (isolatedMode w b) n r) atTop (𝓝 0) ↔ w.re = 1/2 := by
  rw [show localPhase a (isolatedMode w b) n r = scaledPhase a (isolatedMode w 1)
    from funext (local_phase_exact a w hb n r)]
  exact scaled_phase_lock ha w one_ne_zero

theorem local_phase_average (a : ℝ) (w : ℂ) {b : ℂ} (hb : b ≠ 0) (n : ℤ) (m : ℕ) :
    (∫ r in (0:ℝ)..1, localPhase a (isolatedMode w b) n r m) =
      scaledPhase a (isolatedMode w 1) m := by
  simp only [local_phase_exact a w hb, intervalIntegral.integral_const, sub_zero, one_smul]

theorem offset_average_lock {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0) (n : ℤ) :
    Tendsto (fun m => ∫ r in (0:ℝ)..1, localPhase a (isolatedMode w b) n r m)
      atTop (𝓝 0) ↔ w.re = 1/2 := by
  simp only [local_phase_average a w hb]
  exact scaled_phase_lock ha w one_ne_zero

/-- Every admissible offset agrees at every positive refinement. -/
def offsetsAgree (a : ℝ) (M : ℝ → ℂ) : Prop :=
  ∀ n k : ℤ, ∀ r s : ℝ, r ∈ Ico (0:ℝ) 1 → s ∈ Ico (0:ℝ) 1 →
    ∀ m : ℕ, 0 < m → localPhase a M n r m = localPhase a M k s m

theorem isolated_offsets_agree (a : ℝ) (w : ℂ) {b : ℂ} (hb : b ≠ 0) :
    offsetsAgree a (isolatedMode w b) := by
  intro n k r s _ _ m _
  rw [local_phase_exact a w hb, local_phase_exact a w hb]

theorem all_offsets_probe {a : ℝ} (ha : 0 < a) {b : ℂ} (hb : b ≠ 0) :
    let w : ℂ := 1/4 + Complex.I
    offsetsAgree a (isolatedMode w b) ∧
    (∀ m : ℕ, 0 < m → ∀ u : ℝ, insidePhase m w u * insidePhase m (1-w) u = 1) ∧
    (∀ x : ℝ, modeTransfer w x * modeTransfer (1-w) x = 1) ∧
    (∀ x : ℝ, ∀ p q : ℕ, 0 < p → 0 < q →
      (modeTransfer w (x/(p*q : ℕ)) ^ q) ^ p = modeTransfer w x) ∧
    ∀ n : ℤ, ∀ r : ℝ,
      Tendsto (localPhase a (isolatedMode w b) n r) atTop (𝓝 (-1/(8*a))) ∧
      ¬ Tendsto (localPhase a (isolatedMode w b) n r) atTop (𝓝 0) := by
  dsimp only
  refine ⟨isolated_offsets_agree a _ hb, fun m hm u => correction_pair_refinement m hm _ u,
    phase_reciprocal _, phase_refine_twice _, ?_⟩
  intro n r
  have h := local_phase_limit ha (1/4+Complex.I) hb n r
  have he : ((1/4+Complex.I).re-1/2)/(2*a) = -1/(8*a) := by
    norm_num
    ring
  rw [he] at h
  exact ⟨h, fun hz => (div_ne_zero (by norm_num) (by positivity)) (tendsto_nhds_unique h hz)⟩

theorem observed_offset_limit {a : ℝ} (ha : 0 < a) {A : ℝ → ℂ} (hA : Continuous A)
    {Q : ℂ → ℂ} {w : ℂ} (hw : entireXi w = 0) (hn : windowFourier A w ≠ 0)
    (hq : ∀ᶠ s in 𝓝[≠] w, Q s = windowFourier A s / xiSlope s)
    {M : ℝ → ℂ} (hM : ∀ x : ℝ, Tendsto
      (fun s => Q s / (s-w) * Complex.exp (Complex.I*s*x)) (𝓝[≠] w) (𝓝 (M x))) :
    offsetsAgree a M ∧ ∀ n : ℤ, ∀ r : ℝ,
      Tendsto (localPhase a M n r) atTop (𝓝 ((w.re-1/2)/(2*a))) := by
  obtain ⟨m,hm,hl⟩ := xi_order_residue hw
  rw [observed_mode_unique hA hm hl hq hM]
  have hb := div_ne_zero hn (Nat.cast_ne_zero.mpr hm.ne' : (m:ℂ) ≠ 0)
  exact ⟨isolated_offsets_agree a w hb, local_phase_limit ha w hb⟩


/-- The whole centered complex transfer agrees, including its magnitude. -/
theorem translated_transfer (w : ℂ) {b : ℂ} (hb : b ≠ 0) (x h : ℝ) :
    Complex.exp (-Complex.I*h/2) * isolatedMode w b (x+h) / isolatedMode w b x =
      modeTransfer w h := by
  have hn : isolatedMode w b x ≠ 0 := mul_ne_zero hb (Complex.exp_ne_zero _)
  rw [div_eq_iff hn, congrFun (isolated_mode_translate w b x) h]
  change Complex.exp (-Complex.I*h/2) *
    (isolatedMode w b x * Complex.exp (Complex.I*w*h)) = _
  rw [modeTransfer, show Complex.I*(w-1/2)*h = -Complex.I*h/2 + Complex.I*w*h by ring,
    Complex.exp_add]
  ring

/-- A mirrored pair with the same positive step adds rather than cancels. -/
theorem mirrored_phase_limit {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0)
    (n : ℤ) (r : ℝ) :
    Tendsto (fun m => localPhase a (isolatedMode w b) n r m +
      localPhase a (isolatedMode w b) (-n) (2*a-r) m) atTop (𝓝 ((w.re-1/2)/a)) := by
  have h := (local_phase_limit ha w hb n r).add (local_phase_limit ha w hb (-n) (2*a-r))
  rw [show (w.re-1/2)/(2*a) + (w.re-1/2)/(2*a) = (w.re-1/2)/a by ring] at h
  exact h

theorem lattice_mirror {a : ℝ} (ha : 0 < a) (n : ℤ) (r : ℝ) :
    latticeBase a (-n) (2*a-r) = 1 - latticeBase a n r := by
  unfold latticeBase
  rw [Int.cast_neg]
  field_simp
  ring


theorem every_offset_lock {a : ℝ} (ha : 0 < a) (w : ℂ) {b : ℂ} (hb : b ≠ 0) :
    (∀ n : ℤ, ∀ r ∈ Ico (0:ℝ) 1, Tendsto (localPhase a (isolatedMode w b) n r)
      atTop (𝓝 0)) ↔ w.re = 1/2 := by
  constructor
  · intro h
    exact (local_phase_lock ha w hb 0 0).mp (h 0 0 ⟨le_rfl, zero_lt_one⟩)
  · exact fun hw n r _ => (local_phase_lock ha w hb n r).mpr hw

#print axioms lattice_substep
#print axioms isolated_mode_translate
#print axioms mode_local_power
#print axioms translated_phase_limit
#print axioms local_phase_exact
#print axioms local_phase_moving_limit
#print axioms local_phase_limit
#print axioms local_phase_lock
#print axioms local_phase_average
#print axioms offset_average_lock
#print axioms isolated_offsets_agree
#print axioms all_offsets_probe
#print axioms observed_offset_limit
#print axioms translated_transfer
#print axioms mirrored_phase_limit
#print axioms lattice_mirror
#print axioms every_offset_lock

/-! The offset average for a complete signal A = Z + E. Here E represents
    the remainder in (5.4), unrelated to Dirichlet eta. -/
def offsetMean (a : ℝ) (F : ℝ → ℂ) (n : ℤ) (m : ℕ) :=
  ∫ r in (0:ℝ)..1, localPhase a F n r m

def remainderChange (a : ℝ) (A Z E : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :=
  let x := latticeBase a n r
  let h := 1/(2*a*m)
  (m:ℝ) * (Complex.exp (-Complex.I*h/2) *
    (E (x+h)*Z x - Z (x+h)*E x) / (A x * Z x)).im

theorem local_phase_ratio (a : ℝ) (F : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :
    localPhase a F n r m =
      let x := latticeBase a n r
      let h := 1/(2*a*m)
      (m:ℝ) * (Complex.exp (-Complex.I*h/2) * F (x+h) / F x).im := by
  simp only [localPhase, translatedPhase, scaledPhase, phaseTest, add_zero,
    Complex.div_im, Complex.mul_im, Complex.mul_re, Complex.conj_im, Complex.conj_re]
  ring

theorem remainder_phase_change (a : ℝ) {A Z E : ℝ → ℂ} (he : ∀ x, A x = Z x + E x)
    (n : ℤ) (r : ℝ) (m : ℕ) (ha : A (latticeBase a n r) ≠ 0)
    (hz : Z (latticeBase a n r) ≠ 0) :
    localPhase a A n r m - localPhase a Z n r m = remainderChange a A Z E n r m := by
  rw [local_phase_ratio, local_phase_ratio, remainderChange]
  dsimp only
  rw [← mul_sub, ← Complex.sub_im]
  congr 2
  field_simp
  simp only [he]
  ring

theorem remainder_change_add (a : ℝ) (A Z E G : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :
    remainderChange a A Z (E+G) n r m =
      remainderChange a A Z E n r m + remainderChange a A Z G n r m := by
  simp only [remainderChange, Pi.add_apply]
  rw [← mul_add, ← Complex.add_im, ← add_div]
  congr 3
  ring

open MeasureTheory in
theorem remainder_offset_identity (a : ℝ) {A Z E : ℝ → ℂ} (he : ∀ x, A x = Z x + E x)
    (n : ℤ) (m : ℕ)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a n r) ≠ 0 ∧ Z (latticeBase a n r) ≠ 0)
    (ia : IntervalIntegrable (fun r => localPhase a A n r m) volume 0 1)
    (iz : IntervalIntegrable (fun r => localPhase a Z n r m) volume 0 1) :
    offsetMean a A n m - offsetMean a Z n m =
      ∫ r in (0:ℝ)..1, remainderChange a A Z E n r m := by
  rw [offsetMean, offsetMean, ← intervalIntegral.integral_sub ia iz]
  apply intervalIntegral.integral_congr
  rw [uIcc_of_le zero_le_one]
  exact fun r hr => remainder_phase_change a he n r m (hn r hr).1 (hn r hr).2

theorem remainder_three_parts (a : ℝ) (A Z T P R : ℝ → ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :
    remainderChange a A Z (T+P+R) n r m =
      remainderChange a A Z T n r m + remainderChange a A Z P n r m +
        remainderChange a A Z R n r m := by
  rw [remainder_change_add, remainder_change_add]

theorem proportional_remainder (a : ℝ) (A Z : ℝ → ℂ) (c : ℂ) (n : ℤ) (r : ℝ) (m : ℕ) :
    remainderChange a A Z (fun x => c*Z x) n r m = 0 := by
  unfold remainderChange
  dsimp only
  simp [mul_comm, mul_left_comm]

theorem real_phase_ratio (a : ℝ) (F : ℝ → ℝ) (n : ℤ) (r : ℝ) (m : ℕ) :
    localPhase a (fun x => (F x : ℂ)) n r m =
      scaledPhase a (isolatedMode 0 1) m *
        (F (latticeBase a n r + 1/(2*a*m)) / F (latticeBase a n r)) := by
  rw [local_phase_ratio, ← local_phase_exact a 0 one_ne_zero n r m, local_phase_ratio]
  simp only [isolatedMode, mul_zero, zero_mul, Complex.exp_zero, mul_one, div_one,
    mul_div_assoc, ← Complex.ofReal_div, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im]
  ring

theorem real_offset_limit {a : ℝ} (ha : 0 < a) {F : ℝ → ℝ} (hf : Continuous F)
    (n : ℤ) (hn : ∀ r ∈ Icc (0:ℝ) 1, F (latticeBase a n r) ≠ 0) :
    Tendsto (offsetMean a (fun x => (F x : ℂ)) n) atTop (𝓝 (-1/(4*a))) := by
  let X := fun r : ℝ => latticeBase a n (max 0 (min 1 r))
  have cx : Continuous X := by unfold X latticeBase; fun_prop
  have hx (r : ℝ) : F (X r) ≠ 0 :=
    hn _ ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
  let G := fun h : ℝ => ∫ r in (0:ℝ)..1, F (X r + h) / F (X r)
  have cg : Continuous G := by
    apply intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
      (f := fun h r => F (X r + h) / F (X r))
    unfold Function.uncurry
    exact Continuous.div (by fun_prop) (by fun_prop) (fun p => hx p.2)
  have g0 : G 0 = 1 := by
    simp [G, hx, intervalIntegral.integral_const]
  have hstep : Tendsto (fun m : ℕ => 1/(2*a*m)) atTop (𝓝 (0:ℝ)) := by
    simpa [div_eq_mul_inv, mul_comm] using
      tendsto_one_div_atTop_nhds_zero_nat.const_mul (1/(2*a))
  have h := (scaled_phase_limit ha 0 1).mul ((cg.tendsto 0).comp hstep)
  rw [g0, mul_one, map_one, Complex.zero_re, one_mul,
    show ((0:ℝ)-1/2)/(2*a) = -1/(4*a) by ring] at h
  apply h.congr
  intro m
  simp only [Function.comp_apply, G, offsetMean, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  rw [uIcc_of_le zero_le_one]
  intro r hr
  simp only [real_phase_ratio, X, min_eq_right hr.2, max_eq_right hr.1]

open MeasureTheory in
theorem local_phase_integrable (a : ℝ) {F : ℝ → ℂ} (hf : Continuous F)
    (n : ℤ) (m : ℕ) (hn : ∀ r ∈ Icc (0:ℝ) 1, F (latticeBase a n r) ≠ 0) :
    IntervalIntegrable (fun r => localPhase a F n r m) volume 0 1 := by
  apply ContinuousOn.intervalIntegrable
  rw [uIcc_of_le zero_le_one]
  unfold localPhase
  apply ContinuousOn.div
  · unfold translatedPhase scaledPhase phaseTest latticeBase
    fun_prop
  · unfold latticeBase
    fun_prop
  · exact fun r hr => (Complex.normSq_pos.mpr (hn r hr)).ne'

theorem real_mode_correction {a : ℝ} (ha : 0 < a) {F : ℝ → ℝ} (hf : Continuous F)
    (n : ℤ) (hn : ∀ r ∈ Icc (0:ℝ) 1, F (latticeBase a n r) ≠ 0)
    (w : ℂ) {b : ℂ} (hb : b ≠ 0) {E : ℝ → ℂ}
    (he : ∀ x, (F x : ℂ) = isolatedMode w b x + E x) :
    Tendsto (fun m => ∫ r in (0:ℝ)..1,
      remainderChange a (fun x => (F x : ℂ)) (isolatedMode w b) E n r m)
      atTop (𝓝 (-w.re/(2*a))) := by
  have hz : Tendsto (offsetMean a (isolatedMode w b) n) atTop (𝓝 ((w.re-1/2)/(2*a))) := by
    unfold offsetMean
    simp only [local_phase_average a w hb]
    simpa only [map_one, one_mul] using scaled_phase_limit ha w 1
  have h := (real_offset_limit ha hf n hn).sub hz
  rw [show -1/(4*a) - (w.re-1/2)/(2*a) = -w.re/(2*a) by ring] at h
  have hnA : ∀ r ∈ Icc (0:ℝ) 1, (F (latticeBase a n r) : ℂ) ≠ 0 :=
    fun r hr => Complex.ofReal_ne_zero.mpr (hn r hr)
  have hnZ : ∀ r ∈ Icc (0:ℝ) 1, isolatedMode w b (latticeBase a n r) ≠ 0 :=
    fun _ _ => mul_ne_zero hb (Complex.exp_ne_zero _)
  apply h.congr
  intro m
  exact remainder_offset_identity a he n m (fun r hr => ⟨hnA r hr, hnZ r hr⟩)
    (local_phase_integrable a (by fun_prop) n m hnA)
    (local_phase_integrable a (by unfold isolatedMode; fun_prop) n m hnZ)

/-- A real envelope with the half-frequency carrier gives zero forward test. -/
theorem carrier_phase_zero (a : ℝ) (g : ℝ → ℝ) (n : ℤ) (r : ℝ) (m : ℕ) :
    localPhase a (fun x => (g x : ℂ) * Complex.exp (Complex.I*x/2)) n r m = 0 := by
  have key (x h : ℝ) :
      Complex.exp (-Complex.I*h/2) * ((g (x+h) : ℂ) * Complex.exp (Complex.I*(↑(x+h):ℂ)/2)) =
        (g (x+h) : ℂ) * Complex.exp (Complex.I*x/2) := by
    rw [mul_left_comm, ← Complex.exp_add, Complex.ofReal_add,
      show -Complex.I*h/2 + Complex.I*((x:ℂ)+h)/2 = Complex.I*x/2 by ring]
  rw [local_phase_ratio]
  dsimp only
  rw [key, mul_div_mul_right _ _ (Complex.exp_ne_zero _), ← Complex.ofReal_div,
    Complex.ofReal_im, mul_zero]

theorem constant_remainder_factor (x : ℝ) :
    isolatedMode 1 1 x + 1 =
      (↑(2*Real.cos (x/2)) : ℂ) * Complex.exp (Complex.I*x/2) := by
  simp only [isolatedMode, mul_one, one_mul, Complex.ofReal_mul, Complex.ofReal_ofNat,
    Complex.ofReal_cos, Complex.ofReal_div, Complex.two_cos, add_mul,
    ← Complex.exp_add]
  rw [show (x:ℂ)/2*Complex.I + Complex.I*x/2 = Complex.I*x by ring,
    show -((x:ℂ)/2)*Complex.I + Complex.I*x/2 = 0 by ring, Complex.exp_zero]

theorem constant_remainder_example {a : ℝ} (ha : 0 < a) (n : ℤ) :
    (∀ m, offsetMean a (fun x => isolatedMode 1 1 x + 1) n m = 0) ∧
    ¬ Tendsto (offsetMean a (isolatedMode 1 1) n) atTop (𝓝 0) := by
  constructor
  · intro m
    unfold offsetMean
    rw [funext constant_remainder_factor]
    simp only [carrier_phase_zero, intervalIntegral.integral_zero]
  · unfold offsetMean
    rw [offset_average_lock ha 1 one_ne_zero n]
    norm_num

/-- Target for the full remainder on a cell where A is real and A,Z never vanish. -/
theorem complete_offset_criterion {a : ℝ} (ha : 0 < a) {F : ℝ → ℝ} (hf : Continuous F)
    {Z T P R : ℝ → ℂ} (hz : Continuous Z)
    (he : ∀ x, (F x : ℂ) = Z x + (T+P+R) x) (n : ℤ)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, F (latticeBase a n r) ≠ 0 ∧ Z (latticeBase a n r) ≠ 0) :
    Tendsto (offsetMean a Z n) atTop (𝓝 0) ↔
    Tendsto (fun m => ∫ r in (0:ℝ)..1,
      remainderChange a (fun x => (F x : ℂ)) Z (T+P+R) n r m)
      atTop (𝓝 (-1/(4*a))) := by
  let A := fun x => (F x : ℂ)
  have hna : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a n r) ≠ 0 :=
    fun r hr => Complex.ofReal_ne_zero.mpr (hn r hr).1
  have hnz := fun r hr => (hn r hr).2
  have hi (m : ℕ) := remainder_offset_identity a he n m
    (fun r hr => ⟨hna r hr, hnz r hr⟩)
    (local_phase_integrable a (by fun_prop) n m hna) (local_phase_integrable a hz n m hnz)
  have h := real_offset_limit ha hf n (fun r hr => (hn r hr).1)
  constructor
  · intro h0
    have H := h.sub h0
    rw [sub_zero] at H
    exact H.congr hi
  · intro hc
    have H := h.sub hc
    rw [sub_self] at H
    apply H.congr
    intro m
    rw [← hi m, sub_sub_cancel]

#print axioms local_phase_ratio
#print axioms remainder_phase_change
#print axioms remainder_change_add
#print axioms remainder_offset_identity
#print axioms remainder_three_parts
#print axioms proportional_remainder
#print axioms real_phase_ratio
#print axioms real_offset_limit
#print axioms local_phase_integrable
#print axioms real_mode_correction
#print axioms carrier_phase_zero
#print axioms constant_remainder_factor
#print axioms constant_remainder_example
#print axioms complete_offset_criterion

/-! Integrate before dividing when the real spatial signal has zeros. -/
def cellEnergy (a : ℝ) (F : ℝ → ℂ) (n : ℤ) :=
  ∫ r in (0:ℝ)..1, Complex.normSq (F (latticeBase a n r))

def cellResponse (a : ℝ) (F : ℝ → ℂ) (n : ℤ) (m : ℕ) :=
  ∫ r in (0:ℝ)..1, translatedPhase a F n r m

theorem real_cell_response {a : ℝ} (ha : 0 < a) {F : ℝ → ℝ} (hf : Continuous F)
    (n : ℤ) :
    Tendsto (cellResponse a (fun x => (F x : ℂ)) n) atTop
      (𝓝 ((-1/(4*a)) * cellEnergy a (fun x => (F x : ℂ)) n)) := by
  let X := latticeBase a n
  have cx : Continuous X := by unfold X latticeBase; fun_prop
  let G := fun h : ℝ => ∫ r in (0:ℝ)..1, F (X r + h) * F (X r)
  have cg : Continuous G := by
    apply intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
      (f := fun h r => F (X r + h) * F (X r))
    unfold Function.uncurry
    fun_prop
  have g0 : G 0 = cellEnergy a (fun x => (F x : ℂ)) n := by
    simp [G, X, cellEnergy, Complex.normSq_apply]
  have hstep : Tendsto (fun m : ℕ => 1/(2*a*m)) atTop (𝓝 (0:ℝ)) := by
    simpa [div_eq_mul_inv, mul_comm] using
      tendsto_one_div_atTop_nhds_zero_nat.const_mul (1/(2*a))
  have h := (scaled_phase_limit ha 0 1).mul ((cg.tendsto 0).comp hstep)
  rw [g0, map_one, Complex.zero_re, one_mul,
    show ((0:ℝ)-1/2)/(2*a) = -1/(4*a) by ring] at h
  apply h.congr
  intro m
  simp only [Function.comp_apply, G, cellResponse, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro r _
  unfold translatedPhase scaledPhase isolatedMode phaseTest
  simp only [X, add_zero, mul_zero, zero_mul, Complex.exp_zero, mul_one, map_one,
    Complex.conj_ofReal, Complex.mul_im, Complex.ofReal_im, Complex.ofReal_re]
  ring

theorem real_energy_limit {a : ℝ} (ha : 0 < a) {F : ℝ → ℝ} (hf : Continuous F)
    (n : ℤ) (hn : cellEnergy a (fun x => (F x : ℂ)) n ≠ 0) :
    Tendsto (fun m => cellResponse a (fun x => (F x : ℂ)) n m /
      cellEnergy a (fun x => (F x : ℂ)) n) atTop (𝓝 (-1/(4*a))) := by
  simpa only [mul_div_cancel_right₀ _ hn] using
    (real_cell_response ha hf n).div_const (cellEnergy a (fun x => (F x : ℂ)) n)

theorem mode_energy_ratio (a : ℝ) (w b : ℂ) (n : ℤ)
    (hn : cellEnergy a (isolatedMode w b) n ≠ 0) (m : ℕ) :
    cellResponse a (isolatedMode w b) n m / cellEnergy a (isolatedMode w b) n =
      scaledPhase a (isolatedMode w 1) m := by
  rw [div_eq_iff hn, cellResponse, cellEnergy, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only [translatedPhase]
  rw [isolated_mode_translate, scaled_phase_factor, mul_comm]

theorem mode_energy_limit {a : ℝ} (ha : 0 < a) (w b : ℂ) (n : ℤ)
    (hn : cellEnergy a (isolatedMode w b) n ≠ 0) :
    Tendsto (fun m => cellResponse a (isolatedMode w b) n m /
      cellEnergy a (isolatedMode w b) n) atTop (𝓝 ((w.re-1/2)/(2*a))) := by
  simp only [mode_energy_ratio a w b n hn]
  simpa only [map_one, one_mul] using scaled_phase_limit ha w 1

theorem six_cell_response (n : ℤ) :
    Tendsto (cellResponse (π/2) sixInput n) atTop
      (𝓝 ((-1/(2*π)) * cellEnergy (π/2) sixInput n)) := by
  have hc : Continuous sixSpatial := by
    unfold sixSpatial
    simp only [six_profile]
    fun_prop
  rw [← show 4*(π/2) = 2*π by ring]
  exact real_cell_response (by positivity) hc n


/-- The two mixed products survive integration even when local division fails. -/
def mixedResponse (Z E : ℝ → ℂ) (x h : ℝ) :=
  (Complex.exp (-Complex.I*h/2) * (Z (x+h)*conj (E x) + E (x+h)*conj (Z x))).im

theorem complete_response_split (a : ℝ) (Z E : ℝ → ℂ) (n : ℤ) (m : ℕ) :
    cellResponse a (Z+E) n m = ∫ r in (0:ℝ)..1,
      (translatedPhase a Z n r m + translatedPhase a E n r m +
        m * mixedResponse Z E (latticeBase a n r) (1/(2*a*m))) := by
  unfold cellResponse
  apply intervalIntegral.integral_congr
  intro r _
  simp only [translatedPhase, scaledPhase, phaseTest, mixedResponse, add_zero,
    Pi.add_apply, map_add]
  rw [← mul_add, ← mul_add, ← Complex.add_im, ← Complex.add_im]
  congr 2
  ring

#print axioms real_cell_response
#print axioms real_energy_limit
#print axioms mode_energy_ratio
#print axioms mode_energy_limit
#print axioms six_cell_response
#print axioms complete_response_split

/-! Theorem 5 parity test. No implication involving RH is assumed. -/
def midpointSym (F : ℝ → ℂ) : Prop := ∀ x, F (1-x) = F x

def oddPart5 (F : ℝ → ℂ) (x : ℝ) := (F x - F (1-x))/2

def correctionMean (a : ℝ) (A Z E : ℝ → ℂ) (n : ℤ) (m : ℕ) :=
  ∫ r in (0:ℝ)..1, remainderChange a A Z E n r m

theorem oddPart5_zero_iff (E : ℝ → ℂ) :
    (∀ x, oddPart5 E x = 0) ↔ midpointSym E := by
  constructor
  · intro h x
    have e := h x
    unfold oddPart5 at e
    exact (sub_eq_zero.mp ((div_eq_zero_iff.mp e).resolve_right (by norm_num))).symm
  · intro h x
    rw [oddPart5, h x, sub_self, zero_div]

theorem parity_sum5 {A Z E : ℝ → ℂ} (he : ∀ x, A x = Z x + E x)
    (ha : midpointSym A) (ho : ∀ x, oddPart5 E x = 0) : midpointSym Z := by
  intro x
  have h := ha x
  rw [he, he, (oddPart5_zero_iff E).mp ho x] at h
  exact add_right_cancel h

/-- Reality alone makes both forward averages tend to the same value. -/
theorem real_correction_zero {a : ℝ} (ha : 0 < a) {F G : ℝ → ℝ}
    (hf : Continuous F) (hg : Continuous G) {T P R : ℝ → ℂ}
    (he : ∀ x, (F x : ℂ) = (G x : ℂ) + (T+P+R) x) (n : ℤ)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, F (latticeBase a n r) ≠ 0 ∧ G (latticeBase a n r) ≠ 0) :
    Tendsto (correctionMean a (fun x => (F x : ℂ)) (fun x => (G x : ℂ)) (T+P+R) n)
      atTop (𝓝 0) := by
  have h := (real_offset_limit ha hf n (fun r hr => (hn r hr).1)).sub
    (real_offset_limit ha hg n (fun r hr => (hn r hr).2))
  rw [sub_self] at h
  apply h.congr
  intro m
  have hF : ∀ r ∈ Icc (0:ℝ) 1, (F (latticeBase a n r) : ℂ) ≠ 0 :=
    fun r hr => Complex.ofReal_ne_zero.mpr (hn r hr).1
  have hG : ∀ r ∈ Icc (0:ℝ) 1, (G (latticeBase a n r) : ℂ) ≠ 0 :=
    fun r hr => Complex.ofReal_ne_zero.mpr (hn r hr).2
  exact remainder_offset_identity a he n m (fun r hr => ⟨hF r hr,hG r hr⟩)
    (local_phase_integrable a (by fun_prop) n m hF)
    (local_phase_integrable a (by fun_prop) n m hG)

/-- Continuous extension of the difference quotient, using the averaged derivative. -/
def stepDeriv5 (D : ℝ → ℂ) (x h : ℝ) := ∫ t in (0:ℝ)..1, D (h*t+x)

theorem stepDeriv5_cont {D : ℝ → ℂ} (hc : Continuous D) :
    Continuous (fun p : ℝ × ℝ => stepDeriv5 D p.1 p.2) := by
  exact intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (f := fun p : ℝ × ℝ => fun t => D (p.2*t+p.1))
    (by unfold Function.uncurry; fun_prop) _ _

theorem stepDeriv5_eq {F D : ℝ → ℂ} (hd : ∀ x, HasDerivAt F (D x) x)
    (hc : Continuous D) (x h : ℝ) :
    (h:ℂ) * stepDeriv5 D x h = F (x+h) - F x := by
  have e := intervalIntegral.smul_integral_comp_mul_add (a := (0:ℝ)) (b := 1) D h x
  rw [mul_zero, zero_add, mul_one, add_comm h x,
    intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => hd y)
      (hc.intervalIntegrable _ _), Complex.real_smul] at e
  exact e

def correctionSlope5 (a : ℝ) (A Z E dZ dE : ℝ → ℂ) (x : ℝ) :=
  ((dE x*Z x - dZ x*E x)/(A x*Z x)).im / (2*a)

def stepCorrection5 (a : ℝ) (A Z E dZ dE : ℝ → ℂ) (x h : ℝ) :=
  (Complex.exp (-Complex.I*h/2) *
    (stepDeriv5 dE x h*Z x - stepDeriv5 dZ x h*E x)/(A x*Z x)).im / (2*a)

theorem stepCorrection5_eq {a : ℝ} (ha : 0 < a) (A : ℝ → ℂ) {Z E dZ dE : ℝ → ℂ}
    (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt E (dE x) x)
    (cz : Continuous dZ) (ce : Continuous dE) (n : ℤ) (r : ℝ) {m : ℕ} (hm : 0 < m) :
    stepCorrection5 a A Z E dZ dE (latticeBase a n r) (1/(2*a*m)) =
      remainderChange a A Z E n r m := by
  let x := latticeBase a n r
  let h := 1/(2*a*m)
  have h1 : (m:ℝ)*h = 1/(2*a) := by unfold h; field_simp
  have key : E (x+h)*Z x-Z (x+h)*E x =
      (h:ℂ)*(stepDeriv5 dE x h*Z x-stepDeriv5 dZ x h*E x) := by
    rw [mul_sub, ← mul_assoc, ← mul_assoc, stepDeriv5_eq he ce, stepDeriv5_eq hz cz]
    ring
  unfold stepCorrection5 remainderChange
  dsimp only
  conv_rhs =>
    rw [key, mul_left_comm (Complex.exp _), mul_div_assoc, Complex.mul_im, Complex.ofReal_im,
      Complex.ofReal_re, zero_mul, add_zero, ← mul_assoc (m:ℝ), h1]
  unfold x h
  ring

def shiftedMean5 (a : ℝ) (A Z E : ℝ → ℂ) (u : ℝ) (m : ℕ) :=
  ∫ r in (0:ℝ)..1, remainderChange a A Z E 0 (u+r) m

theorem shiftedMean5_integer (a : ℝ) (A Z E : ℝ → ℂ) (n : ℤ) :
    shiftedMean5 a A Z E n = correctionMean a A Z E n := by
  funext m
  simp only [shiftedMean5, correctionMean, remainderChange, latticeBase, Int.cast_zero, zero_add]

theorem shiftedMean5_limit {a : ℝ} (ha : 0 < a) {A Z E dZ dE : ℝ → ℂ}
    (ca : Continuous A) (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt E (dE x) x)
    (cz : Continuous dZ) (ce : Continuous dE) (n : ℝ)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a 0 (n+r)) ≠ 0 ∧ Z (latticeBase a 0 (n+r)) ≠ 0) :
    Tendsto (shiftedMean5 a A Z E n) atTop
      (𝓝 (∫ r in (0:ℝ)..1, correctionSlope5 a A Z E dZ dE (latticeBase a 0 (n+r)))) := by
  let X := fun r : ℝ => latticeBase a 0 (n+max 0 (min 1 r))
  have cx : Continuous X := by unfold X latticeBase; fun_prop
  have hx (r : ℝ) : A (X r) * Z (X r) ≠ 0 := by
    obtain ⟨h1,h2⟩ := hn (max 0 (min 1 r)) ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
    exact mul_ne_zero h1 h2
  have cZ : Continuous Z := continuous_iff_continuousAt.mpr fun x => (hz x).continuousAt
  have cE : Continuous E := continuous_iff_continuousAt.mpr fun x => (he x).continuousAt
  let G := fun h : ℝ => ∫ r in (0:ℝ)..1, stepCorrection5 a A Z E dZ dE (X r) h
  have cg : Continuous G := by
    apply intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
      (f := fun h r => stepCorrection5 a A Z E dZ dE (X r) h)
    have uz : Continuous (fun p : ℝ × ℝ => stepDeriv5 dZ (X p.2) p.1) :=
      (stepDeriv5_cont cz).comp ((cx.comp continuous_snd).prodMk continuous_fst)
    have ue : Continuous (fun p : ℝ × ℝ => stepDeriv5 dE (X p.2) p.1) :=
      (stepDeriv5_cont ce).comp ((cx.comp continuous_snd).prodMk continuous_fst)
    unfold Function.uncurry stepCorrection5
    apply Continuous.div_const
    apply Complex.continuous_im.comp
    exact Continuous.div (by fun_prop) (by fun_prop) (fun p => hx p.2)
  have h0 : G 0 = ∫ r in (0:ℝ)..1, correctionSlope5 a A Z E dZ dE (latticeBase a 0 (n+r)) := by
    unfold G
    apply intervalIntegral.integral_congr
    rw [uIcc_of_le zero_le_one]
    intro r hr
    simp [stepCorrection5, stepDeriv5, X, min_eq_right hr.2, max_eq_right hr.1,
      intervalIntegral.integral_const, correctionSlope5]
  have hs : Tendsto (fun m : ℕ => 1/(2*a*m)) atTop (𝓝 (0:ℝ)) := by
    simpa [div_eq_mul_inv, mul_comm] using
      tendsto_one_div_atTop_nhds_zero_nat.const_mul (1/(2*a))
  rw [← h0]
  apply ((cg.tendsto 0).comp hs).congr'
  filter_upwards [eventually_gt_atTop (0:ℕ)] with m hm
  simp only [Function.comp_apply, G, shiftedMean5]
  apply intervalIntegral.integral_congr
  rw [uIcc_of_le zero_le_one]
  intro r hr
  simp only [X, min_eq_right hr.2, max_eq_right hr.1]
  exact stepCorrection5_eq ha A hz he cz ce 0 (n+r) hm

theorem reflected_derivative5 {F D : ℝ → ℂ} (hf : midpointSym F)
    (hd : ∀ x, HasDerivAt F (D x) x) (x : ℝ) : D (1-x) = -D x := by
  have h := (hd (1-x)).scomp x ((hasDerivAt_id' x).const_sub 1)
  rw [show F ∘ (fun y : ℝ => 1-y) = F from funext hf, neg_one_smul] at h
  simpa using congrArg Neg.neg (h.unique (hd x))

theorem correctionSlope5_odd (a : ℝ) {A Z E dZ dE : ℝ → ℂ}
    (hs : ∀ x, A x = Z x + E x) (ha : midpointSym A) (ho : ∀ x, oddPart5 E x = 0)
    (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt E (dE x) x) (x : ℝ) :
    correctionSlope5 a A Z E dZ dE (1-x) = -correctionSlope5 a A Z E dZ dE x := by
  have pz := parity_sum5 hs ha ho
  have pe := (oddPart5_zero_iff E).mp ho
  rw [correctionSlope5, correctionSlope5, ha, pz, pe, reflected_derivative5 pz hz,
    reflected_derivative5 pe he, neg_mul, neg_mul,
    show -(dE x * Z x) - -(dZ x * E x) = -(dE x * Z x - dZ x * E x) by ring,
    neg_div, Complex.neg_im, neg_div]


theorem mirror_cells5 {a : ℝ} (ha : 0 < a) (n k : ℝ)
    (hpair : n+k+1 = 2*a) (r : ℝ) :
    latticeBase a 0 (k+(1-r)) = 1-latticeBase a 0 (n+r) := by
  simp only [latticeBase, Int.cast_zero, zero_add]
  field_simp
  linarith

theorem parity_pair_limit {a : ℝ} (ha : 0 < a) {A Z T P R dZ dE : ℝ → ℂ}
    (hs : ∀ x, A x = Z x + (T+P+R) x) (pa : midpointSym A)
    (po : ∀ x, oddPart5 (T+P+R) x = 0) (ca : Continuous A)
    (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt (T+P+R) (dE x) x)
    (cz : Continuous dZ) (ce : Continuous dE) (n k : ℝ) (hpair : n+k+1 = 2*a)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a 0 (n+r)) ≠ 0 ∧ Z (latticeBase a 0 (n+r)) ≠ 0) :
    Tendsto (fun m => shiftedMean5 a A Z (T+P+R) n m + shiftedMean5 a A Z (T+P+R) k m)
      atTop (𝓝 0) := by
  have hk : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a 0 (k+r)) ≠ 0 ∧ Z (latticeBase a 0 (k+r)) ≠ 0 := by
    intro r hr
    have e := mirror_cells5 ha n k hpair (1-r)
    rw [sub_sub_cancel] at e
    rw [e, pa, parity_sum5 hs pa po]
    exact hn _ ⟨sub_nonneg.mpr hr.2, sub_le_self _ hr.1⟩
  have h := (shiftedMean5_limit ha ca hz he cz ce n hn).add
    (shiftedMean5_limit ha ca hz he cz ce k hk)
  let f := correctionSlope5 a A Z (T+P+R) dZ dE
  have hneg : (∫ r in (0:ℝ)..1, f (latticeBase a 0 (k+r))) =
      -(∫ r in (0:ℝ)..1, f (latticeBase a 0 (n+r))) := by
    have e := intervalIntegral.integral_comp_sub_left (a := (0:ℝ)) (b := 1)
      (fun r => f (latticeBase a 0 (k+r))) 1
    rw [sub_self, sub_zero] at e
    rw [← e, ← intervalIntegral.integral_neg]
    apply intervalIntegral.integral_congr
    intro r _
    dsimp only
    rw [mirror_cells5 ha n k hpair]
    exact correctionSlope5_odd a hs pa po hz he _
  unfold f at hneg
  rw [hneg, add_neg_cancel] at h
  exact h

/-- Three nonzero slots. The oscillatory terms cancel, leaving a constant
    even correction input. The total is calibrated and nonvanishing everywhere. -/
theorem parity_slots_probe {a : ℝ} (ha : 0 < a) :
    let T := fun x : ℝ => (Real.cos (2*a*x) : ℂ)
    let P := fun _ : ℝ => (1/2:ℂ)
    let R := fun x : ℝ => -(Real.cos (2*a*x) : ℂ)
    let A := fun _ : ℝ => (-1/2:ℂ)
    let Z := fun _ : ℝ => (-1:ℂ)
    (∀ x, A x = Z x + (T+P+R) x) ∧ midpointSym A ∧
    (∀ x, oddPart5 (T+P+R) x = 0) ∧
    (∀ n r, A (latticeBase a n r) = -1/2 ∧ Z (latticeBase a n r) ≠ 0) ∧
    (∀ n m, correctionMean a A Z (T+P+R) n m = 0) ∧
    ∀ n, ¬ Tendsto (correctionMean a A Z (T+P+R) n) atTop (𝓝 (-1/(4*a))) := by
  dsimp only
  rw [show ((fun x : ℝ => (Real.cos (2*a*x) : ℂ)) + (fun _ => (1/2:ℂ)) +
      (fun x => -(Real.cos (2*a*x) : ℂ))) = (fun _ => (1/2:ℂ)) by
        funext x; simp only [Pi.add_apply]; ring]
  have h0 (n : ℤ) (m : ℕ) : correctionMean a (fun _ => -1/2) (fun _ => -1)
      (fun _ => 1/2) n m = 0 := by
    simp [correctionMean, remainderChange]
  refine ⟨fun _ => by norm_num, fun _ => rfl, fun _ => by simp [oddPart5],
    fun _ _ => ⟨rfl, by norm_num⟩, h0, ?_⟩
  intro n h
  have ht : Tendsto (correctionMean a (fun _ => -1/2) (fun _ => -1)
      (fun _ => 1/2) n) atTop (𝓝 0) := by
    rw [funext (h0 n)]
    exact tendsto_const_nhds
  exact (div_ne_zero (by norm_num) (by positivity)) (tendsto_nhds_unique h ht)

theorem parity_centered_limit {a : ℝ} (ha : 0 < a) {A Z T P R dZ dE : ℝ → ℂ}
    (hs : ∀ x, A x = Z x + (T+P+R) x) (pa : midpointSym A)
    (po : ∀ x, oddPart5 (T+P+R) x = 0) (ca : Continuous A)
    (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt (T+P+R) (dE x) x)
    (cz : Continuous dZ) (ce : Continuous dE)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a 0 (a-1/2+r)) ≠ 0 ∧
      Z (latticeBase a 0 (a-1/2+r)) ≠ 0) :
    Tendsto (shiftedMean5 a A Z (T+P+R) (a-1/2)) atTop (𝓝 0) := by
  have h := parity_pair_limit ha hs pa po ca hz he cz ce (a-1/2) (a-1/2) (by ring) hn
  have h2 := h.div_const 2
  rw [zero_div] at h2
  apply h2.congr
  intro m
  ring

theorem parity_excludes_common_target {a : ℝ} (ha : 0 < a) {A Z T P R dZ dE : ℝ → ℂ}
    (hs : ∀ x, A x = Z x + (T+P+R) x) (pa : midpointSym A)
    (po : ∀ x, oddPart5 (T+P+R) x = 0) (ca : Continuous A)
    (hz : ∀ x, HasDerivAt Z (dZ x) x) (he : ∀ x, HasDerivAt (T+P+R) (dE x) x)
    (cz : Continuous dZ) (ce : Continuous dE) (u : ℝ)
    (hn : ∀ r ∈ Icc (0:ℝ) 1, A (latticeBase a 0 (u+r)) ≠ 0 ∧
      Z (latticeBase a 0 (u+r)) ≠ 0) :
    ¬ (Tendsto (shiftedMean5 a A Z (T+P+R) u) atTop (𝓝 (-1/(4*a))) ∧
       Tendsto (shiftedMean5 a A Z (T+P+R) (2*a-1-u)) atTop (𝓝 (-1/(4*a)))) := by
  rintro ⟨h1,h2⟩
  have h := parity_pair_limit ha hs pa po ca hz he cz ce u (2*a-1-u) (by ring) hn
  have h0 := tendsto_nhds_unique (h1.add h2) h
  have hnz : -1/(4*a) ≠ 0 := div_ne_zero (by norm_num) (by positivity)
  exact hnz (by linarith)

/-- The separate energy-normalized comparison remains available at isolated
    spatial zeros of real signals if the two cell energies are nonzero. -/
theorem real_energy_difference5 {a : ℝ} (ha : 0 < a) {F G : ℝ → ℝ}
    (hf : Continuous F) (hg : Continuous G) (n : ℤ)
    (nf : cellEnergy a (fun x => (F x : ℂ)) n ≠ 0)
    (ng : cellEnergy a (fun x => (G x : ℂ)) n ≠ 0) :
    Tendsto (fun m =>
      cellResponse a (fun x => (F x : ℂ)) n m / cellEnergy a (fun x => (F x : ℂ)) n -
      cellResponse a (fun x => (G x : ℂ)) n m / cellEnergy a (fun x => (G x : ℂ)) n)
      atTop (𝓝 0) := by
  have h := (real_energy_limit ha hf n nf).sub (real_energy_limit ha hg n ng)
  rw [sub_self] at h
  exact h

#print axioms oddPart5_zero_iff
#print axioms parity_sum5
#print axioms real_correction_zero
#print axioms stepDeriv5_cont
#print axioms stepDeriv5_eq
#print axioms stepCorrection5_eq
#print axioms shiftedMean5_integer
#print axioms shiftedMean5_limit
#print axioms reflected_derivative5
#print axioms correctionSlope5_odd
#print axioms mirror_cells5
#print axioms parity_pair_limit
#print axioms parity_slots_probe
#print axioms parity_centered_limit
#print axioms parity_excludes_common_target
#print axioms real_energy_difference5

/-! Cycle calibration and relative phase. The critical-line reduction uses
    u = sech(πt), for which the reflected cotangent product is 1-u^2. -/
theorem reflection_gap5 {u : ℝ} (hu : u < 1) :
    0 < (π - (1-u^2)) - π*u := by
  rw [show (π - (1-u^2)) - π*u = (1-u)*(π-1-u) by ring]
  exact mul_pos (by linarith) (by linarith [Real.two_le_pi])

theorem critical_gap5 {t : ℝ} (ht : t ≠ 0) :
    π / Real.cosh (π*t) < π - (1-(1 / Real.cosh (π*t))^2) := by
  have h : 1 < Real.cosh (π*t) := Real.one_lt_cosh.mpr (mul_ne_zero Real.pi_ne_zero ht)
  have hu : 1 / Real.cosh (π*t) < 1 := (div_lt_one (by linarith)).mpr h
  simpa only [mul_one_div] using sub_pos.mp (reflection_gap5 hu)

/-- A smooth model with fixed total and variable relative phase. -/
def phaseModel5 (q x : ℝ) : ℂ :=
  Complex.exp (Complex.I * ↑(q * Real.cos (2*π*x)))

def modelSlope5 (q x : ℝ) : ℂ :=
  Complex.I * ↑(-q*(2*π)*Real.sin (2*π*x)) * phaseModel5 q x

def modelTotal5 (_ : ℝ) : ℂ := -1/2
def modelRest5 (q x : ℝ) := modelTotal5 x - phaseModel5 q x

theorem phaseModel5_deriv (q x : ℝ) :
    HasDerivAt (phaseModel5 q) (modelSlope5 q x) x := by
  have h := (((((hasDerivAt_id' x).const_mul (2*π)).cos.const_mul q).ofReal_comp).const_mul
    Complex.I).cexp
  unfold modelSlope5 phaseModel5
  convert h using 1
  push_cast
  ring

theorem modelRest5_deriv (q x : ℝ) :
    HasDerivAt (modelRest5 q) (-modelSlope5 q x) x := by
  exact (phaseModel5_deriv q x).const_sub (-1/2)

theorem phaseModel5_sym (q : ℝ) : midpointSym (phaseModel5 q) := by
  intro x
  rw [phaseModel5, phaseModel5, show 2*π*(1-x) = 2*π-2*π*x by ring, Real.cos_two_pi_sub]

theorem modelRest5_parity (q : ℝ) : ∀ x, oddPart5 (modelRest5 q) x = 0 := by
  rw [oddPart5_zero_iff]
  intro x
  rw [modelRest5, modelRest5, phaseModel5_sym q x]
  rfl

theorem modelSlope5_value (q x : ℝ) :
    correctionSlope5 (π/2) modelTotal5 (phaseModel5 q) (modelRest5 q)
      (modelSlope5 q) (fun y => -modelSlope5 q y) x = 2*q*Real.sin (2*π*x) := by
  have hz : phaseModel5 q x ≠ 0 := Complex.exp_ne_zero _
  have hn : modelTotal5 x ≠ 0 := by unfold modelTotal5; norm_num
  have he : (-modelSlope5 q x * phaseModel5 q x - modelSlope5 q x * modelRest5 q x) /
      (modelTotal5 x * phaseModel5 q x) = Complex.I * ↑(q*(2*π)*Real.sin (2*π*x)) := by
    rw [div_eq_iff (mul_ne_zero hn hz), modelRest5, modelSlope5]
    push_cast
    ring
  rw [correctionSlope5, he, Complex.mul_im]
  simp only [Complex.I_re, Complex.I_im, Complex.ofReal_re, zero_mul, one_mul, zero_add]
  field_simp

theorem modelMean5_limit (q : ℝ) :
    Tendsto (correctionMean (π/2) modelTotal5 (phaseModel5 q) (modelRest5 q) 0)
      atTop (𝓝 (q*(1-Real.cos 2))) := by
  have hc : Continuous (modelSlope5 q) := by unfold modelSlope5 phaseModel5; fun_prop
  have h := shiftedMean5_limit (show 0 < π/2 by positivity) (A := modelTotal5)
    continuous_const (phaseModel5_deriv q) (modelRest5_deriv q) hc hc.neg 0
    (fun _ _ => ⟨by unfold modelTotal5; norm_num, Complex.exp_ne_zero _⟩)
  rw [← shiftedMean5_integer]
  push_cast
  have hd (x : ℝ) : HasDerivAt (fun r => -q*Real.cos (2*r)) (2*q*Real.sin (2*x)) x := by
    convert (((hasDerivAt_id' x).const_mul 2).cos.const_mul (-q)) using 1
    ring
  have hv (r : ℝ) : 2*π*latticeBase (π/2) 0 (0+r) = 2*r := by
    simp only [latticeBase, Int.cast_zero, zero_add]
    field_simp
  simp only [modelSlope5_value, hv] at h
  have hi : (∫ r in (0:ℝ)..1, 2*q*Real.sin (2*r)) = q*(1-Real.cos 2) := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => hd y)
      ((by fun_prop : Continuous (fun r => 2*q*Real.sin (2*r))).intervalIntegrable _ _)]
    simp only [mul_one, mul_zero, Real.cos_zero]
    ring
  rw [hi] at h
  exact h

theorem modelMean5_any (v : ℝ) :
    ∃ q : ℝ, midpointSym (phaseModel5 q) ∧ (∀ x, oddPart5 (modelRest5 q) x = 0) ∧
      (∀ x, phaseModel5 q x ≠ 0) ∧
      Tendsto (correctionMean (π/2) modelTotal5 (phaseModel5 q) (modelRest5 q) 0)
        atTop (𝓝 v) := by
  have hp := Real.sin_pos_of_pos_of_lt_pi (show (0:ℝ) < 1 by norm_num)
    (by linarith [Real.two_le_pi])
  have hn : 1-Real.cos 2 ≠ 0 := by
    rw [show (2:ℝ) = 2*1 by norm_num, Real.cos_two_mul]
    nlinarith [Real.sin_sq_add_cos_sq 1, sq_pos_of_pos hp]
  let q := v/(1-Real.cos 2)
  refine ⟨q, phaseModel5_sym q, modelRest5_parity q, fun _ => Complex.exp_ne_zero _, ?_⟩
  have h := modelMean5_limit q
  unfold q at *
  rwa [div_mul_cancel₀ _ hn] at h

theorem line_sine5 (t : ℝ) :
    Complex.sin (π*line t) = ↑(Real.cosh (π*t)) := by
  rw [line, show (π:ℂ)*(1/2+(t:ℂ)*Complex.I) = π/2+↑(π*t)*Complex.I by push_cast; ring,
    Complex.sin_add, Complex.sin_pi_div_two, Complex.cos_pi_div_two, Complex.cos_mul_I,
    Complex.ofReal_cosh, one_mul, zero_mul, add_zero]

theorem screenshot_strict5 {t : ℝ} (ht : t ≠ 0) :
    ‖Complex.Gamma (line t) * Complex.Gamma (1-line t)‖ <
      ‖cotPair π (line t) - (π:ℂ)‖ := by
  have hc : 0 < Real.cosh (π*t) := Real.cosh_pos _
  have hs : Complex.sin (π*line t) ≠ 0 := by
    rw [line_sine5]
    exact Complex.ofReal_ne_zero.mpr hc.ne'
  have hn := Complex.ofReal_ne_zero.mpr Real.pi_pos.ne'
  have e : ((π:ℂ) / ↑(Real.cosh (π*t))) / π = ↑(1/Real.cosh (π*t)) := by
    rw [div_right_comm, div_self hn, Complex.ofReal_div, Complex.ofReal_one]
  rw [gamma_cot_link _ hs, Complex.Gamma_mul_Gamma_one_sub, line_sine5, e,
    ← Complex.ofReal_div, ← Complex.ofReal_pow, ← Complex.ofReal_one,
    ← Complex.ofReal_sub, ← Complex.ofReal_sub, Complex.norm_real, Complex.norm_real,
    Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos (div_pos Real.pi_pos hc)]
  have h := critical_gap5 ht
  rw [abs_of_neg (by linarith [div_pos Real.pi_pos hc])]
  linarith

/-- The common scale is the mean imaginary resonance per unit L, times one
    lattice spacing. This is a statistic of W, not a phase identity for A/Z. -/
theorem cycle_scale5 {a L : ℝ} (ha : 0 < a) (hL : 0 < L) {n : ℕ}
    (hn : L*a = (n:ℝ)*π) {W : ℂ} (hw : W = -((n:ℂ)*π)*Complex.I) :
    W.im / (2*a*L) = -1/2 ∧ W.im / (2*a*L) * (1/(2*a)) = -1/(4*a) := by
  have hi : W.im = -(L*a) := by rw [hw, hn]; simp
  rw [hi]
  constructor <;> field_simp
  ring

theorem same_gamma_any_phase5 (v : ℝ) :
    height (π/2) = 2 ∧ (∀ n : ℕ, (2*(n:ℝ))*(π/2) = n*π) ∧
    ∃ q : ℝ, midpointSym (phaseModel5 q) ∧ (∀ x, oddPart5 (modelRest5 q) x = 0) ∧
      (∀ x, phaseModel5 q x ≠ 0) ∧
      Tendsto (correctionMean (π/2) modelTotal5 (phaseModel5 q) (modelRest5 q) 0)
        atTop (𝓝 v) := by
  exact ⟨six_half.2, fun n => by ring, modelMean5_any v⟩


theorem screenshot_midpoint5 :
    cotPair π (line 0) - (π:ℂ) = -(π:ℂ) ∧
    ‖Complex.Gamma (line 0) * Complex.Gamma (1-line 0)‖ = π := by
  have hs : Complex.sin (π*line 0) = 1 := by rw [line_sine5]; simp
  have hp := Complex.ofReal_ne_zero.mpr Real.pi_pos.ne'
  rw [gamma_cot_link _ (by rw [hs]; norm_num), Complex.Gamma_mul_Gamma_one_sub, hs,
    div_one, div_self hp, one_pow, sub_self, zero_sub, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos Real.pi_pos]
  exact ⟨rfl,rfl⟩

theorem phaseModel5_decomposition (q : ℝ) :
    (∀ x, modelTotal5 x = phaseModel5 q x + modelRest5 q x) ∧
    midpointSym modelTotal5 ∧ modelTotal5 (1/2) = -1/2 ∧
    ∀ x, phaseModel5 q (x+1) = phaseModel5 q x := by
  refine ⟨fun x => by unfold modelRest5; ring, fun _ => rfl, rfl, ?_⟩
  intro x
  rw [phaseModel5, phaseModel5, show 2*π*(x+1) = 2*π*x+2*π by ring, Real.cos_add_two_pi]

theorem calibrated_resonance_scale5 {a L : ℝ} (ha : 0 < a) (hL : 0 < L) (n : ℕ)
    (hn : L*a = (n:ℝ)*π) :
    (resonanceWeight a L).im / (2*a*L) = -1/2 ∧
    (resonanceWeight a L).im / (2*a*L) * (1/(2*a)) = -1/(4*a) :=
  cycle_scale5 ha hL hn (integer_pi_resonance hL n hn)

theorem midpoint_resonance_match5 :
    (↑(resonanceWeight (π/2) 2).im : ℂ) = cotPair π (line 0) - (π:ℂ) := by
  have h : (2:ℝ)*(π/2) = ((1:ℕ):ℝ)*π := by rw [Nat.cast_one]; ring
  rw [integer_pi_resonance (by norm_num : (0:ℝ) < 2) 1 h, screenshot_midpoint5.1]
  simp

#print axioms reflection_gap5
#print axioms critical_gap5
#print axioms phaseModel5_deriv
#print axioms modelRest5_deriv
#print axioms phaseModel5_sym
#print axioms modelRest5_parity
#print axioms modelSlope5_value
#print axioms modelMean5_limit
#print axioms modelMean5_any
#print axioms line_sine5
#print axioms screenshot_strict5
#print axioms cycle_scale5
#print axioms same_gamma_any_phase5
#print axioms screenshot_midpoint5
#print axioms phaseModel5_decomposition
#print axioms calibrated_resonance_scale5
#print axioms midpoint_resonance_match5

/-! Full-window resonance: L(2a) = nπ counts the periods of the carrier
    exp(-2iLu) on [-a,a]. The former La = kπ grid is the even subsequence. -/
theorem window_cycle_even (a L : ℝ) (k : ℕ) :
    L*(2*a) = ((2*k : ℕ):ℝ)*π ↔ L*a = (k:ℝ)*π := by
  push_cast
  constructor <;> intro h <;> linarith

theorem window_cycle_profile {a L : ℝ} {n : ℕ} (hn : L*(2*a) = (n:ℝ)*π) (x : ℝ) :
    lockTotal L (phase2 a x) = -((-1:ℝ)^n * Real.cos (2*n*π*x) / 2) := by
  rw [lockTotal, (lock_components L _).1, phase2]
  have he : 2*L*(2*a*x-a) = -((n:ℝ)*π - 2*n*π*x) := by
    linear_combination (2*x-1)*hn
  rw [he, Real.cos_neg, Real.cos_nat_mul_pi_sub]

theorem window_cycle_endpoints {a L : ℝ} {n : ℕ} (hn : L*(2*a) = (n:ℝ)*π) :
    lockTotal L (-a) = -((-1:ℝ)^n/2) ∧ lockTotal L a = -((-1:ℝ)^n/2) ∧
    lockTotal L 0 = -1/2 := by
  have h : 2*L*a = (n:ℝ)*π := by linarith
  have hc := Real.cos_nat_mul_pi_sub 0 n
  rw [sub_zero, Real.cos_zero, mul_one] at hc
  simp only [lockTotal, (lock_components L _).1, mul_neg, Real.cos_neg, h, hc, mul_zero,
    Real.cos_zero]
  norm_num

theorem window_weight_formula {a L : ℝ} {n : ℕ} (hn : L*(2*a) = (n:ℝ)*π)
    {W : ℂ} (hr : W.re = 0) (hi : W.im = -L*a + Real.sin (4*L*a)/4) :
    W = -((n:ℂ)*π/2)*Complex.I := by
  have hs : Real.sin (4*L*a) = 0 := by
    rw [show 4*L*a = ((2*n : ℕ):ℝ)*π by push_cast; linarith, Real.sin_nat_mul_pi]
  apply Complex.ext
  · simp [hr]
  · simp [hi, hs]
    linarith

theorem window_weight_scale {a L : ℝ} (ha : 0 < a) (hL : 0 < L)
    {n : ℕ} (hn : L*(2*a) = (n:ℝ)*π) {W : ℂ} (hw : W = -((n:ℂ)*π/2)*Complex.I) :
    -(W.im)/L = a ∧ W.im/(2*a*L) = -1/2 ∧ W.im/(2*a*L)*(1/(2*a)) = -1/(4*a) := by
  have hi : W.im = -(L*a) := by rw [hw]; simp; linarith
  rw [hi, neg_neg, mul_div_cancel_left₀ _ hL.ne']
  refine ⟨rfl, ?_, ?_⟩
  · field_simp
  · field_simp
    ring

theorem window_cot_deriv {x : ℝ} (hx : x ∈ Ioo (0:ℝ) π) :
    HasDerivAt (fun y => y*c y) ((Real.sin x-x)/(2*Real.sin (x/2)^2)) x := by
  have hs := Real.sin_pos_of_pos_of_lt_pi (show 0 < x/2 by linarith [hx.1])
    (by linarith [hx.2, Real.pi_pos])
  have h := (hasDerivAt_id' x).div_const 2
  have hd := (hasDerivAt_id' x).mul (h.cos.div h.sin hs.ne')
  have hc : c = fun y => Real.cos (y/2) / Real.sin (y/2) := by
    funext y
    rw [c, Real.tan_eq_sin_div_cos, inv_div]
  rw [hc]
  convert hd using 1
  rw [show Real.sin x = 2*Real.sin (x/2)*Real.cos (x/2) by
    simpa only [show 2*(x/2) = x by ring] using Real.sin_two_mul (x/2)]
  simp only [Pi.div_apply]
  field_simp
  linear_combination x * (Real.sin_sq_add_cos_sq (x/2))

theorem window_height_decreasing :
    StrictAntiOn (fun x => x * height x) (Ioo (0:ℝ) π) := by
  have hd : StrictAntiOn (fun x => x*c x) (Ioo (0:ℝ) π) := by
    apply strictAntiOn_of_deriv_neg (convex_Ioo _ _)
    · exact fun x hx => (window_cot_deriv hx).continuousAt.continuousWithinAt
    · intro x h
      have hx := interior_subset h
      rw [(window_cot_deriv hx).deriv]
      have hs := Real.sin_pos_of_pos_of_lt_pi (show 0 < x/2 by linarith [hx.1])
        (by linarith [hx.2, Real.pi_pos])
      exact div_neg_of_neg_of_pos (sub_neg.mpr (Real.sin_lt hx.1)) (by positivity)
  intro x hx y hy hxy
  have h1 := hd hx hy hxy
  have h2 : c y < c x := by
    apply inv_strictAnti₀
      (Real.tan_pos_of_pos_of_lt_pi_div_two (by linarith [hx.1] : 0 < x/2) (by linarith [hx.2]))
    exact Real.strictMonoOn_tan
      ⟨by linarith [hx.1, Real.pi_pos], by linarith [hx.2]⟩
      ⟨by linarith [hy.1, Real.pi_pos], by linarith [hy.2]⟩ (by linarith)
  simp only [height]
  rw [← mul_assoc, ← mul_assoc]
  exact mul_lt_mul h1 (add_le_add h2.le (le_refl 1)) (by linarith [c_pos hy])
    (mul_pos hx.1 (c_pos hx)).le

theorem first_window_frequency {a L : ℝ} (ha : a ∈ Ioo (0:ℝ) π) (hc : L*(2*a) = π) :
    height a = 2*L ↔ a = π/2 ∧ L = 1 := by
  constructor
  · intro h
    have he : a = π/2 := by
      apply window_height_decreasing.injOn ha
        (show π/2 ∈ Ioo (0:ℝ) π from ⟨by positivity, by linarith [Real.pi_pos]⟩)
      change a * height a = π/2 * height (π/2)
      rw [h, six_half.2]
      linarith
    rw [he, six_half.2] at h
    exact ⟨he, by linarith⟩
  · rintro ⟨rfl,rfl⟩
    rw [six_half.2, mul_one]

theorem all_window_cycles_any_phase (v : ℝ) :
    height (π/2) = 2*(1:ℝ) ∧ (∀ n : ℕ, (n:ℝ)*(2*(π/2)) = n*π) ∧
    ∃ q : ℝ, midpointSym (phaseModel5 q) ∧ (∀ x, oddPart5 (modelRest5 q) x = 0) ∧
      (∀ x, phaseModel5 q x ≠ 0) ∧
      Tendsto (correctionMean (π/2) modelTotal5 (phaseModel5 q) (modelRest5 q) 0)
        atTop (𝓝 v) := by
  exact ⟨by rw [six_half.2, mul_one], fun n => by ring, modelMean5_any v⟩

theorem window_frequency_unique {a b L M : ℝ} {n : ℕ}
    (ha : a ∈ Ioo (0:ℝ) π) (hb : b ∈ Ioo (0:ℝ) π)
    (h1 : L*(2*a) = n*π) (h2 : M*(2*b) = n*π)
    (h3 : height a = 2*L) (h4 : height b = 2*M) : a = b ∧ L = M := by
  have h : a = b := by
    apply window_height_decreasing.injOn ha hb
    change a * height a = b * height b
    rw [h3, h4]
    linarith
  rw [h] at h3
  exact ⟨h, by linarith⟩

theorem first_weight_match {W : ℂ} (hw : W = -(((1:ℕ):ℂ)*π/2)*Complex.I) :
    (↑(2*W.im) : ℂ) = cotPair π (line 0) - (π:ℂ) := by
  rw [hw, screenshot_midpoint5.1]
  simp
  ring

theorem full_window_resonance {a L : ℝ} (hL : 0 < L) {n : ℕ}
    (hn : L*(2*a) = (n:ℝ)*π) :
    resonanceWeight a L = -((n:ℂ)*π/2)*Complex.I :=
  window_weight_formula hn (resonance_real_zero a hL) (resonance_imag a hL)

theorem full_window_scale {a L : ℝ} (ha : 0 < a) (hL : 0 < L) {n : ℕ}
    (hn : L*(2*a) = (n:ℝ)*π) :
    -(resonanceWeight a L).im/L = a ∧ (resonanceWeight a L).im/(2*a*L) = -1/2 ∧
      (resonanceWeight a L).im/(2*a*L)*(1/(2*a)) = -1/(4*a) :=
  window_weight_scale ha hL hn (full_window_resonance hL hn)

theorem first_window_midpoint_match :
    (↑(2*(resonanceWeight (π/2) 1).im) : ℂ) = cotPair π (line 0) - (π:ℂ) := by
  have h : (1:ℝ)*(2*(π/2)) = ((1:ℕ):ℝ)*π := by rw [Nat.cast_one]; ring
  exact first_weight_match (full_window_resonance (by norm_num : (0:ℝ) < 1) h)

#print axioms window_cycle_even
#print axioms window_cycle_profile
#print axioms window_cycle_endpoints
#print axioms window_weight_formula
#print axioms window_weight_scale
#print axioms window_cot_deriv
#print axioms window_height_decreasing
#print axioms first_window_frequency
#print axioms all_window_cycles_any_phase
#print axioms window_frequency_unique
#print axioms first_weight_match
#print axioms full_window_resonance
#print axioms full_window_scale
#print axioms first_window_midpoint_match
end Theorem11
