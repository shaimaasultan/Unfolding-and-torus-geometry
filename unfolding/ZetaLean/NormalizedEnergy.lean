import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Complex.LocallyUniformLimit
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.FieldSimp

noncomputable section
open Set Filter MeasureTheory
open scoped Topology
namespace Theorem11.Energy

def cell (h : ℝ) (n : ℕ) (r : ℝ) := h * (n + r)
def energy (h : ℝ) (S : ℝ → ℂ) (n : ℕ) :=
  ∫ r in (0:ℝ)..1, ‖S (cell h n r)‖ ^ 2
def Controlled (h : ℝ) (S : ℝ → ℂ) :=
  Continuous S ∧ ∃ B : ℝ, 0 ≤ B ∧ ∀ n, energy h S n ≤ B

def weight (h : ℝ) (z : ℂ) :=
  if z = 0 then (1 : ℂ) else (Complex.sinh (h*z/2) / (h*z/2))^2

theorem weight_ne {h : ℝ} (hh : 0 < h) {z : ℂ} (hz : z.re ≠ 0) :
    weight h z ≠ 0 := by
  have h0 : z ≠ 0 := fun e => hz (by simp [e])
  have hn : ((h:ℂ)*z/2).re ≠ 0 := by
    simp [Complex.mul_re, hh.ne', hz]
  have hs : Complex.sinh ((h:ℂ)*z/2) ≠ 0 := by
    intro he
    rw [Complex.sinh, div_eq_zero_iff] at he
    have he' := congrArg norm (sub_eq_zero.mp (he.resolve_right (by norm_num)))
    rw [Complex.norm_exp, Complex.norm_exp, Complex.neg_re, Real.exp_eq_exp] at he'
    exact hn (by linarith)
  rw [weight, if_neg h0]
  exact pow_ne_zero _ (div_ne_zero hs (fun e => hn (by simp [e])))

theorem control_of_bound {h M : ℝ} {S : ℝ → ℂ} (hc : Continuous S)
    (hb : ∀ n r, r ∈ Icc (0:ℝ) 1 → ‖S (cell h n r)‖ ≤ M) : Controlled h S := by
  refine ⟨hc, M^2, sq_nonneg _, fun n => ?_⟩
  unfold energy
  have hi : Continuous (fun r => ‖S (cell h n r)‖ ^ 2) := by unfold cell; fun_prop
  refine (intervalIntegral.integral_mono_on zero_le_one (hi.intervalIntegrable _ _)
    (intervalIntegrable_const (c := M^2)) (fun r hr =>
      pow_le_pow_left₀ (norm_nonneg _) (hb n r hr) 2)).trans ?_
  simp

theorem control_sub {h : ℝ} {F G : ℝ → ℂ} (hf : Controlled h F) (hg : Controlled h G) :
    Controlled h (F-G) := by
  obtain ⟨cf, A, ha, hf⟩ := hf
  obtain ⟨cg, B, hb, hg⟩ := hg
  refine ⟨cf.sub cg, 2*A+2*B, by positivity, fun n => ?_⟩
  have iF : Continuous (fun r => ‖F (cell h n r)‖ ^ 2) := by unfold cell; fun_prop
  have iG : Continuous (fun r => ‖G (cell h n r)‖ ^ 2) := by unfold cell; fun_prop
  have iS : Continuous (fun r => ‖(F-G) (cell h n r)‖ ^ 2) := by simp only [Pi.sub_apply, cell]; fun_prop
  unfold energy at *
  refine (intervalIntegral.integral_mono_on zero_le_one (iS.intervalIntegrable _ _)
    (((continuous_const.mul iF).add (continuous_const.mul iG) :
      Continuous (fun r => 2 * ‖F (cell h n r)‖^2 + 2 * ‖G (cell h n r)‖^2)).intervalIntegrable _ _)
    (fun r _ => ?_)).trans ?_
  · simp only [Pi.sub_apply]
    have he := norm_sub_le (F (cell h n r)) (G (cell h n r))
    nlinarith [pow_le_pow_left₀ (norm_nonneg _) he 2, sq_nonneg (‖F (cell h n r)‖ - ‖G (cell h n r)‖)]
  · rw [intervalIntegral.integral_add ((iF.intervalIntegrable _ _).const_mul _)
        ((iG.intervalIntegrable _ _).const_mul _), intervalIntegral.integral_const_mul,
        intervalIntegral.integral_const_mul]
    linarith [hf n, hg n]

theorem complete_iff {h : ℝ} {A S T P R : ℝ → ℂ} (ha : Controlled h A)
    (he : A = S + (T+P+R)) : Controlled h S ↔ Controlled h (T+P+R) := by
  constructor
  · intro hs
    simpa [he] using control_sub ha hs
  · intro hr
    simpa [he] using control_sub ha hr

def phase (h : ℝ) (S : ℝ → ℂ) (n : ℕ) (w : ℂ) (r : ℝ) :=
  S (cell h n r) * Complex.exp (w * (-(cell h n r : ℂ)))
def block (h : ℝ) (S : ℝ → ℂ) (n : ℕ) (w : ℂ) :=
  ∫ r in (0:ℝ)..1, phase h S n w r
def transform (h : ℝ) (S : ℝ → ℂ) (w : ℂ) :=
  ∑' n : ℕ, block h S n w

theorem block_diff {h : ℝ} {S : ℝ → ℂ} (hc : Continuous S) (n : ℕ) :
    Differentiable ℂ (block h S n) := by
  intro w
  let F := phase h S n
  let D := fun (x : ℂ) (r : ℝ) => F x r * (-(cell h n r : ℂ))
  have cf (x : ℂ) : Continuous (F x) := by unfold F phase cell; fun_prop
  have cd : Continuous (fun p : ℂ × ℝ => D p.1 p.2) := by unfold D F phase cell; fun_prop
  have cdw : Continuous (D w) := by unfold D F phase cell; fun_prop
  obtain ⟨M,hM⟩ := ((isCompact_closedBall w 1).prod (isCompact_Icc (a := (0:ℝ)) (b := 1))).exists_bound_of_continuousOn cd.continuousOn
  apply HasDerivAt.differentiableAt
  refine (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (μ := volume) (a := 0) (b := 1) (F := F) (F' := D) (x₀ := w)
    (bound := fun _ => M) zero_lt_one
    (Eventually.of_forall fun x => (cf x).aestronglyMeasurable)
    ((cf w).intervalIntegrable _ _) cdw.aestronglyMeasurable
    (Eventually.of_forall fun r hr x hx => ?_) intervalIntegrable_const
    (Eventually.of_forall fun r _ x _ => ?_)).2
  · rw [uIoc_of_le zero_le_one] at hr
    exact hM (x,r) ⟨Metric.ball_subset_closedBall hx, hr.1.le, hr.2⟩
  · unfold D F phase
    simpa only [one_mul, mul_assoc] using
      ((((hasDerivAt_id' x).mul_const (-(cell h n r : ℂ))).cexp).const_mul (S (cell h n r)))

theorem block_bound {h d B : ℝ} {S : ℝ → ℂ} (hh : 0 < h) (hd : 0 < d)
    (hc : Continuous S) (n : ℕ) (hb : energy h S n ≤ B) (w : ℂ) (hw : d < w.re) :
    ‖block h S n w‖ ≤ (B+1) * Real.exp (-d*h)^n := by
  let q := Real.exp (-d*h)^n
  have ci : Continuous (fun r => ‖S (cell h n r)‖^2) := by unfold cell; fun_prop
  have cp : Continuous (fun r => ‖phase h S n w r‖) := by unfold phase cell; fun_prop
  have cj : Continuous (fun r => (‖S (cell h n r)‖^2+1)*q) := by fun_prop
  refine (intervalIntegral.norm_integral_le_integral_norm zero_le_one).trans
    ((intervalIntegral.integral_mono_on zero_le_one (cp.intervalIntegrable _ _)
      (cj.intervalIntegrable _ _) (fun r hr => ?_)).trans ?_)
  · rw [phase, norm_mul, Complex.norm_exp]
    apply mul_le_mul _ _ (Real.exp_pos _).le (by positivity)
    · nlinarith [sq_nonneg (‖S (cell h n r)‖ - 1)]
    · unfold q
      rw [← Real.exp_nat_mul, Real.exp_le_exp]
      simp only [Complex.mul_re, Complex.neg_re, Complex.ofReal_re, Complex.neg_im,
        Complex.ofReal_im, neg_zero, mul_zero, sub_zero, cell]
      nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr hw.le) hh.le) (Nat.cast_nonneg (α := ℝ) n),
        mul_nonneg (mul_nonneg (hd.trans hw).le hh.le) hr.1]
  · rw [intervalIntegral.integral_mul_const, intervalIntegral.integral_add
        (ci.intervalIntegrable _ _) intervalIntegrable_const]
    simp only [intervalIntegral.integral_const, sub_zero, one_smul]
    exact mul_le_mul_of_nonneg_right (add_le_add_right hb _) (by positivity)


theorem transform_analytic {h : ℝ} {S : ℝ → ℂ} (hh : 0 < h) (hs : Controlled h S)
    {w : ℂ} (hw : 0 < w.re) : AnalyticAt ℂ (transform h S) w := by
  obtain ⟨hc,B,_,hb⟩ := hs
  let d := w.re/2
  have hd : 0 < d := half_pos hw
  have ho : IsOpen {z : ℂ | d < z.re} := isOpen_lt continuous_const Complex.continuous_re
  have hg := summable_geometric_of_lt_one (Real.exp_pos (-d*h)).le
    (Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (neg_neg_of_pos hd) hh))
  have hdif : DifferentiableOn ℂ (transform h S) {z : ℂ | d < z.re} :=
    Complex.differentiableOn_tsum_of_summable_norm (hg.mul_left (B+1))
      (fun n => (block_diff (h := h) hc n).differentiableOn) ho
      (fun n => block_bound hh hd hc n (hb n))
  exact hdif.analyticOnNhd ho w (half_lt_self hw)

private theorem punctured_open (p : ℂ → Prop) :
    IsOpen {x | ∀ᶠ y in 𝓝[≠] x, p y} := by
  rw [isOpen_iff_mem_nhds]
  intro x hx
  change ∀ᶠ y in 𝓝[≠] x, p y at hx
  rw [eventually_nhdsWithin_iff] at hx
  filter_upwards [eventually_eventually_nhds.mpr hx] with y hy
  by_cases he : y = x
  · subst y
    exact eventually_nhdsWithin_iff.mpr hx
  · exact ((hy.and (eventually_ne_nhds he)).mono fun z hz => hz.1 hz.2).filter_mono
      nhdsWithin_le_nhds

/-- Continue an identity through isolated simple poles, ignoring values assigned at the poles. -/
theorem continue_poles {f : ℂ → ℂ}
    (hf : ∀ x : ℂ, 0 < x.re → ∃ g : ℂ → ℂ, AnalyticAt ℂ g x ∧
      ∀ᶠ y in 𝓝[≠] x, g y = (y-x)*f y)
    (he : ∀ᶠ y in 𝓝 (1:ℂ), f y = 0) :
    ∀ x : ℂ, 0 < x.re → ∀ᶠ y in 𝓝[≠] x, f y = 0 := by
  let U := {x : ℂ | ∀ᶠ y in 𝓝[≠] x, f y = 0}
  let V := {x : ℂ | ∀ᶠ y in 𝓝[≠] x, f y ≠ 0}
  have hdis : Disjoint U V := by
    rw [Set.disjoint_left]
    intro x hx hy
    change ∀ᶠ y in 𝓝[≠] x, f y = 0 at hx
    change ∀ᶠ y in 𝓝[≠] x, f y ≠ 0 at hy
    obtain ⟨_,ha,hb⟩ := (Eventually.and hx hy).exists
    exact hb ha
  have hcover : {x : ℂ | 0 < x.re} ⊆ U ∪ V := by
    intro x hx
    obtain ⟨g,hg,heq⟩ := hf x hx
    rcases hg.eventually_eq_zero_or_eventually_ne_zero with hz | hz
    · left
      filter_upwards [heq, hz.filter_mono nhdsWithin_le_nhds, self_mem_nhdsWithin] with y hy h0 hn
      exact (mul_eq_zero.mp (hy.symm.trans h0)).resolve_left (sub_ne_zero.mpr hn)
    · right
      filter_upwards [heq,hz] with y hy h0
      exact fun he' => h0 (by rw [hy,he',mul_zero])
  exact fun _ hx => (convex_halfSpace_re_gt 0).isPreconnected.subset_left_of_subset_union
    (punctured_open (fun y => f y = 0)) (punctured_open (fun y => f y ≠ 0)) hdis hcover
    ⟨1, by simp, he.filter_mono nhdsWithin_le_nhds⟩ hx



variable {ι : Type} {z c : ι → ℂ}

def modes (z c : ι → ℂ) (t : ℝ) := ∑' i, c i * Complex.exp (z i * t)
def poles (z c : ι → ℂ) (w : ℂ) := ∑' i, c i / (w - z i)
def separated (z : ι → ℂ) := ∀ x : ℂ, 0 < x.re →
  ∃ d : ℝ, 0 < d ∧ ∀ i, z i ≠ x → 2*d ≤ ‖x-z i‖

theorem local_poles (hc : Summable fun i => ‖c i‖) (hs : separated z)
    (x : ℂ) (hx : 0 < x.re) :
    ∃ g : ℂ → ℂ, AnalyticAt ℂ g x ∧
      (∀ᶠ y in 𝓝[≠] x, g y = (y-x)*poles z c y) ∧
      (∀ i, Function.Injective z → z i = x → g x = c i) := by
  classical
  obtain ⟨d,hd,hsep⟩ := hs x hx
  let F := fun (i : ι) (y : ℂ) => if z i = x then c i else (y-x)*(c i/(y-z i))
  have distle (i : ι) (hi : z i ≠ x) (y : ℂ) (hy : y ∈ Metric.ball x d) :
      d ≤ ‖y-z i‖ := by
    rw [Metric.mem_ball,dist_eq_norm] at hy
    have ht := norm_sub_le (y-z i) (y-x)
    rw [show y-z i-(y-x) = x-z i by ring] at ht
    linarith [hsep i hi]
  have df (i : ι) : DifferentiableOn ℂ (F i) (Metric.ball x d) := by
    by_cases he : z i = x
    · simp only [F, if_pos he]; exact differentiableOn_const _
    simp only [F, if_neg he]
    exact (differentiableOn_id.sub_const x).mul ((differentiableOn_const _).div
      (differentiableOn_id.sub_const _) fun y hy => norm_pos_iff.mp (hd.trans_le (distle i he y hy)))
  have bound (i : ι) (y : ℂ) (hy : y ∈ Metric.ball x d) : ‖F i y‖ ≤ ‖c i‖ := by
    unfold F
    split
    · exact le_rfl
    next hi =>
      have h := distle i hi y hy
      rw [Metric.mem_ball,dist_eq_norm] at hy
      rw [norm_mul,norm_div,← mul_div_assoc,div_le_iff₀ (hd.trans_le h),mul_comm]
      exact mul_le_mul_of_nonneg_left (hy.le.trans h) (norm_nonneg _)
  refine ⟨fun y => ∑' i, F i y,
    (Complex.differentiableOn_tsum_of_summable_norm hc df Metric.isOpen_ball bound).analyticOnNhd
      Metric.isOpen_ball x (Metric.mem_ball_self hd), ?_, ?_⟩
  · filter_upwards [self_mem_nhdsWithin] with y hy
    have hn : y-x ≠ 0 := sub_ne_zero.mpr hy
    rw [poles, ← tsum_mul_left]
    apply tsum_congr
    intro i
    by_cases he : z i = x
    · simp [F, he, mul_div_cancel₀ _ hn]
    · simp [F, he]
  · intro i hinj hi
    rw [← hi]
    have ht : (fun j => F j (z i)) = fun j => if j = i then c i else 0 := by
      funext j
      by_cases hj : j = i
      · simp [F, hj, hi]
      · simp [F, ← hi, hj, hinj.eq_iff]
    change (∑' j, F j (z i)) = _
    rw [ht, tsum_ite_eq]

theorem modes_control {h : ℝ} (hc : Summable fun i => ‖c i‖)
    (hz : ∀ i, (z i).re = 0) : Controlled h (modes z c) := by
  have hn (i : ι) (t : ℝ) : ‖c i * Complex.exp (z i * t)‖ = ‖c i‖ := by
    simp [Complex.norm_exp,Complex.mul_re,hz]
  refine control_of_bound (M := ∑' i, ‖c i‖)
    (continuous_tsum (fun i => by fun_prop) hc (fun i t => (hn i t).le)) ?_
  intro n r _
  unfold modes
  exact (norm_tsum_le_tsum_norm (hc.congr (fun i => (hn i _).symm))).trans
    (le_of_eq (tsum_congr fun i => hn i _))

/-- Initial Laplace identity only near 1, where no continuation is required.
The factor h converts offset measure dr to spatial measure dt. -/
def Initial (h : ℝ) (z c : ι → ℂ) :=
  ∀ᶠ w in 𝓝 (1:ℂ), (h:ℂ)*transform h (modes z c) w = poles z c w

theorem no_right_pole {h : ℝ} (hh : 0 < h) (hc : Summable fun i => ‖c i‖)
    (hs : separated z) (hi : Function.Injective z) (he : Initial h z c)
    (hb : Controlled h (modes z c)) (i : ι) (hp : 0 < (z i).re) : c i = 0 := by
  let G := fun w => (h:ℂ)*transform h (modes z c) w
  have hg (x : ℂ) (hx : 0 < x.re) : AnalyticAt ℂ G x :=
    analyticAt_const.mul (transform_analytic hh hb hx)
  have hcont : ∀ x : ℂ, 0 < x.re → ∀ᶠ y in 𝓝[≠] x, poles z c y - G y = 0 := by
    apply continue_poles (f := fun w => poles z c w - G w)
    · intro x hx
      obtain ⟨g,hd,heq,_⟩ := local_poles hc hs x hx
      refine ⟨fun y => g y - (y-x)*G y,
        hd.sub ((analyticAt_id.sub analyticAt_const).mul (hg x hx)), ?_⟩
      filter_upwards [heq] with y hy
      rw [hy, mul_sub]
    · exact he.mono (fun _ hw => sub_eq_zero.mpr hw.symm)
  obtain ⟨g,hd,heq,hr⟩ := local_poles hc hs (z i) hp
  have he' : g =ᶠ[𝓝[≠] z i] fun y => (y-z i)*G y := by
    filter_upwards [heq,hcont _ hp] with y hy hy'
    rw [hy, sub_eq_zero.mp hy']
  have ha : ContinuousAt (fun y => (y-z i)*G y) (z i) :=
    (continuousAt_id.sub continuousAt_const).mul (hg _ hp).continuousAt
  have ht := ((hd.continuousAt.eventuallyEq_nhds_iff_eventuallyEq_nhdsNE ha).mp he').eq_of_nhds
  simpa [hr i hi rfl] using ht

def wave (h : ℝ) (z c w : ℂ) (n : ℕ) (r : ℝ) :=
  c * Complex.exp ((z-w) * (cell h n r : ℂ))

theorem wave_laplace {h : ℝ} (hh : 0 < h) {v w : ℂ} (hw : v.re < w.re) (b : ℂ) :
    (h:ℂ) * (∑' n : ℕ, ∫ r in (0:ℝ)..1, wave h v b w n r) = b/(w-v) := by
  let q := Complex.exp ((v-w)*h)
  have hq : ‖q‖ < 1 := by
    rw [show q = _ from rfl, Complex.norm_exp, Real.exp_lt_one_iff]
    simpa [Complex.mul_re] using mul_neg_of_neg_of_pos (sub_neg.mpr hw) hh
  have hne : 1-q ≠ 0 := sub_ne_zero.mpr (fun e => by rw [← e, norm_one] at hq; exact lt_irrefl _ hq)
  have hv : w-v ≠ 0 := sub_ne_zero.mpr (fun e => hw.ne (congrArg Complex.re e.symm))
  have hh' : (h:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hh.ne'
  have formula (n : ℕ) : (∫ r in (0:ℝ)..1, wave h v b w n r) =
      b / ((w-v)*h) * (1-q) * q^n := by
    let f := fun r : ℝ => Complex.exp ((v-w) * (cell h n r : ℂ))
    have hi : Continuous (wave h v b w n) := by unfold wave cell; fun_prop
    have hd (r : ℝ) : HasDerivAt (fun t => -(b/((w-v)*h)) * f t) (wave h v b w n r) r := by
      have hc : HasDerivAt (cell h n) h r := by
        simpa [cell] using (((hasDerivAt_id' r).const_add (n:ℝ)).const_mul h)
      have ht := (((hc.ofReal_comp.const_mul (v-w)).cexp).const_mul (-(b/((w-v)*h))))
      convert ht using 1
      unfold wave
      field_simp
      ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun r _ => hd r) (hi.intervalIntegrable _ _)]
    have hf0 : f 0 = q^n := by
      unfold f q cell
      rw [← Complex.exp_nat_mul]
      push_cast
      ring_nf
    have hf1 : f 1 = q^n * q := by
      rw [← hf0]
      unfold f q cell
      rw [← Complex.exp_add]
      push_cast
      ring_nf
    rw [hf1,hf0]
    ring
  simp_rw [formula]
  rw [tsum_mul_left, tsum_geometric_of_norm_lt_one hq]
  field_simp

theorem initial_of_strip [Countable ι] {h : ℝ} (hh : 0 < h)
    (hc : Summable fun i => ‖c i‖) (hz : ∀ i, (z i).re ≤ 1/2) :
    Initial h z c := by
  have ho : IsOpen {w : ℂ | 1/2 < w.re} := isOpen_lt continuous_const Complex.continuous_re
  unfold Initial
  filter_upwards [ho.mem_nhds (show (1:ℂ) ∈ {w : ℂ | 1/2 < w.re} by norm_num)] with w hw
  change 1/2 < w.re at hw
  let q := Real.exp ((1/2-w.re)*h)
  have hq : 0 < q := Real.exp_pos _
  have hq1 : q < 1 := Real.exp_lt_one_iff.mpr (mul_neg_of_neg_of_pos (sub_neg.mpr hw) hh)
  let F := fun (i : ι) (n : ℕ) => ∫ r in (0:ℝ)..1, wave h (z i) (c i) w n r
  have hf (i : ι) (n : ℕ) : Continuous (wave h (z i) (c i) w n) := by unfold wave cell; fun_prop
  have hb (i : ι) (n : ℕ) (r : ℝ) (hr : 0 ≤ r) :
      ‖wave h (z i) (c i) w n r‖ ≤ ‖c i‖*q^n := by
    rw [wave, norm_mul, Complex.norm_exp]
    apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
    unfold q
    rw [← Real.exp_nat_mul, Real.exp_le_exp]
    simp only [Complex.mul_re, Complex.sub_re, Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero, cell]
    nlinarith [mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (hz i)) (mul_nonneg hh.le (Nat.cast_nonneg (α := ℝ) n)),
      mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ((hz i).trans hw.le)) (mul_nonneg hh.le hr)]
  have hs : Summable (Function.uncurry F) := by
    apply Summable.of_norm_bounded (hc.mul_of_nonneg (summable_geometric_of_lt_one hq.le hq1)
      (fun _ => norm_nonneg _) (fun _ => pow_nonneg hq.le _))
    rintro ⟨i,n⟩
    change ‖∫ r in (0:ℝ)..1, wave h (z i) (c i) w n r‖ ≤ ‖c i‖*q^n
    refine (intervalIntegral.norm_integral_le_integral_norm zero_le_one).trans
      ((intervalIntegral.integral_mono_on zero_le_one ((hf i n).norm.intervalIntegrable _ _)
        (intervalIntegrable_const (c := ‖c i‖*q^n)) (fun r hr => hb i n r hr.1)).trans ?_)
    simp
  have he (n : ℕ) : block h (modes z c) n w = ∑' i, F i n := by
    symm
    refine (intervalIntegral.hasSum_integral_of_dominated_convergence
      (F := fun i => wave h (z i) (c i) w n) (f := phase h (modes z c) n w)
      (fun i _ => ‖c i‖*q^n) (fun i => (hf i n).aestronglyMeasurable)
      (fun i => Eventually.of_forall fun r hr => hb i n r (by rw [uIoc_of_le zero_le_one] at hr; exact hr.1.le))
      (Eventually.of_forall fun _ _ => hc.mul_right (q^n)) intervalIntegrable_const
      (Eventually.of_forall fun r hr => ?_)).tsum_eq
    rw [uIoc_of_le zero_le_one] at hr
    have hu : Summable (fun i => wave h (z i) (c i) w n r) :=
      Summable.of_norm_bounded (hc.mul_right (q^n)) (fun i => hb i n r hr.1.le)
    unfold phase modes
    rw [← tsum_mul_right]
    convert hu.hasSum using 1
    apply tsum_congr
    intro i
    rw [wave, mul_assoc, ← Complex.exp_add, sub_mul, mul_neg, sub_eq_add_neg]
  unfold transform poles
  simp_rw [he]
  rw [hs.tsum_comm, ← tsum_mul_left]
  exact tsum_congr fun i => wave_laplace hh ((hz i).trans_lt hw) (c i)




/-- An inverse-square mass estimate. It carries no critical-line assumption. -/
def Mass (z : ι → ℂ) (m : ι → ℕ) :=
  Summable fun i => (m i : ℝ) / (max 1 ‖z i‖)^2

variable {m : ι → ℕ}

theorem mass_escape (hm : ∀ i, 0 < m i) (hs : Mass z m) (A : ℝ) (ha : 1 ≤ A) :
    ∀ᶠ i in cofinite, A < ‖z i‖ := by
  unfold Mass at hs
  have hp : 0 < A := zero_lt_one.trans_le ha
  filter_upwards [hs.tendsto_cofinite_zero.eventually_lt_const
    (show (0:ℝ) < 1/A^2 by positivity)] with i hi
  by_contra! hle
  have h1 : (1:ℝ) ≤ m i := by exact_mod_cast hm i
  exact (not_le.mpr hi) (div_le_div₀ (Nat.cast_nonneg _) h1 (by positivity)
    (pow_le_pow_left₀ (by positivity) (max_le ha hle) 2))

theorem mass_separated (hm : ∀ i, 0 < m i) (hs : Mass z m) : separated z := by
  intro x _
  have hf : {i | ¬ ‖x‖+1 < ‖z i‖}.Finite :=
    mass_escape hm hs (‖x‖+1) (by simp)
  let T := z '' {i | ¬ ‖x‖+1 < ‖z i‖} \ {x}
  have ht : T.Finite := (hf.image z).subset diff_subset
  obtain ⟨ε,he,hb⟩ := Metric.isOpen_iff.mp ht.isClosed.isOpen_compl x (by simp [T])
  refine ⟨min ε 1 / 2, by positivity, fun i hi => ?_⟩
  by_contra! h
  have hn : ‖x-z i‖ < min ε 1 := by linarith
  have hz : ‖z i‖ ≤ ‖x‖ + ‖x-z i‖ := by
    simpa using norm_sub_le x (x-z i)
  have hi' : z i ∈ T := ⟨⟨i, show ¬ ‖x‖+1 < ‖z i‖ by linarith [lt_min_iff.mp hn |>.2],rfl⟩,hi⟩
  exact hb (show z i ∈ Metric.ball x ε by
    rw [Metric.mem_ball,dist_comm,dist_eq_norm]; exact (lt_min_iff.mp hn).1) hi'

def coeff (h : ℝ) (z : ι → ℂ) (m : ι → ℕ) (i : ι) := (m i : ℂ) * weight h (z i)

theorem mass_coeff {h : ℝ} (hh : 0 < h) (hm : ∀ i, 0 < m i) (hs : Mass z m)
    (hz : ∀ i, -1/2 ≤ (z i).re ∧ (z i).re ≤ 1/2) :
    Summable fun i => ‖coeff h z m i‖ := by
  have hsum := (show Summable _ from hs).mul_left ((Real.exp h / (h/2))^2)
  apply Summable.of_norm_bounded_eventually hsum
  filter_upwards [mass_escape hm hs 1 le_rfl] with i hi
  have hp : 0 < ‖z i‖ := zero_lt_one.trans hi
  have hn := norm_pos_iff.mp hp
  let u := (h:ℂ)*z i/2
  have hu : -h ≤ u.re ∧ u.re ≤ h := by
    simp only [u, Complex.div_ofNat_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, sub_zero]
    constructor <;> nlinarith [(hz i).1,(hz i).2]
  have hbound : ‖Complex.sinh u‖ ≤ Real.exp h := by
    rw [Complex.sinh, norm_div, Complex.norm_ofNat]
    have ht := norm_sub_le (Complex.exp u) (Complex.exp (-u))
    rw [Complex.norm_exp,Complex.norm_exp,Complex.neg_re] at ht
    linarith [Real.exp_le_exp.mpr hu.2, Real.exp_le_exp.mpr (show -u.re ≤ h by linarith [hu.1])]
  rw [norm_norm, coeff, norm_mul, Complex.norm_natCast, weight, if_neg hn, norm_pow,
    norm_div, max_eq_right hi.le]
  apply le_trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by positivity) (div_le_div_of_nonneg_right hbound (norm_nonneg u)) 2)
    (Nat.cast_nonneg _))
  unfold u
  rw [norm_div, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hh, Complex.norm_ofNat]
  apply le_of_eq
  field_simp

/-- Actual nontrivial zeros, indexed once per point as in Mathlib's RH. -/
abbrev ZeroPoint := {s : ℂ // riemannZeta s = 0 ∧ (¬ ∃ n : ℕ, s = -2 * (n + 1)) ∧ s ≠ 1}
def center (s : ZeroPoint) : ℂ := s.val - 1/2
def Strip := ∀ s : ZeroPoint, 0 < s.val.re ∧ s.val.re < 1

theorem reflect_point (hs : Strip) (s : ZeroPoint) : ∃ t : ZeroPoint, t.val = 1-s.val := by
  have hp := (hs s).1
  have hq := (hs s).2
  have hz : riemannZeta (1-s.val) = 0 := by
    rw [riemannZeta_one_sub _ s.property.2.2, s.property.1, mul_zero]
    intro n hn
    rw [hn, Complex.neg_re, Complex.natCast_re] at hp
    linarith [(Nat.cast_nonneg (α := ℝ) n)]
  refine ⟨⟨_,hz,?_,?_⟩,rfl⟩
  · rintro ⟨n,hn⟩
    have he := congrArg Complex.re hn
    simp [Complex.mul_re] at he
    linarith [(Nat.cast_nonneg (α := ℝ) n)]
  · intro he
    have ht := congrArg Complex.re he
    simp at ht
    linarith

def signal (h : ℝ) (m : ZeroPoint → ℕ) := modes center (coeff h center m)

/-- The mass bound and open strip are explicit independent inputs. -/
theorem rh_iff_energy {h : ℝ} (hh : 0 < h) (hs : Strip)
    {m : ZeroPoint → ℕ} (hm : ∀ i, 0 < m i) (ht : Mass center m) :
    RiemannHypothesis ↔ Controlled h (signal h m) := by
  have hz (i : ZeroPoint) : -1/2 ≤ (center i).re ∧ (center i).re ≤ 1/2 := by
    simp [center]
    constructor <;> linarith [(hs i).1,(hs i).2]
  have hc := mass_coeff hh hm ht hz
  have hi : Function.Injective center := fun _ _ he => Subtype.ext (sub_left_inj.mp he)
  haveI : Countable ZeroPoint := by
    apply countable_univ_iff.mp
    refine (show Summable _ from ht).countable_support.mono ?_
    intro i _
    simp only [Function.mem_support]
    have := hm i
    positivity
  constructor
  · intro rh
    apply modes_control hc
    intro i
    simp [center,rh i.val i.property.1 i.property.2.1 i.property.2.2]
  intro hb
  have up (i : ZeroPoint) : i.val.re ≤ 1/2 := by
    by_contra! h
    have hp : 0 < (center i).re := by simpa [center] using sub_pos.mpr h
    have hn := no_right_pole hh hc (mass_separated hm ht) hi
      (initial_of_strip hh hc (fun j => (hz j).2)) hb i hp
    exact (mul_ne_zero (Nat.cast_ne_zero.mpr (hm i).ne') (weight_ne hh hp.ne')) hn
  intro s h0 hn h1
  let i : ZeroPoint := ⟨s,h0,hn,h1⟩
  obtain ⟨j,hj⟩ := reflect_point hs i
  have ht' := up j
  rw [hj,Complex.sub_re,Complex.one_re] at ht'
  change i.val.re = 1/2
  linarith [up i]

#print axioms rh_iff_energy

theorem control_add {h : ℝ} {F G : ℝ → ℂ} (hf : Controlled h F) (hg : Controlled h G) :
    Controlled h (F+G) := by
  have hn : Controlled h (-G) := by
    obtain ⟨hc,B,hB,hb⟩ := hg
    exact ⟨hc.neg,B,hB,fun n => by simpa [energy] using hb n⟩
  simpa using control_sub hf hn

/-- With a controlled total, the combined correction is exactly the remaining test. -/
theorem rh_iff_complete {a : ℝ} (ha : 0 < a) (hs : Strip)
    {m : ZeroPoint → ℕ} (hm : ∀ i, 0 < m i) (ht : Mass center m)
    {A T P R : ℝ → ℂ}
    (hb : Controlled (1/(2*a)) A)
    (he : A = signal (1/(2*a)) m + (T+P+R)) :
    RiemannHypothesis ↔ Controlled (1/(2*a)) (T+P+R) :=
  (rh_iff_energy (by positivity : 0 < 1/(2*a)) hs hm ht).trans (complete_iff hb he)

/-- If T and P have bounded energy, the remaining requirement is exactly control of R. -/
theorem rh_iff_tail {a : ℝ} (ha : 0 < a) (hs : Strip)
    {m : ZeroPoint → ℕ} (hm : ∀ i, 0 < m i) (ht : Mass center m)
    {A T P R : ℝ → ℂ}
    (hb : Controlled (1/(2*a)) A)
    (he : A = signal (1/(2*a)) m + (T+P+R))
    (hT : Controlled (1/(2*a)) T) (hP : Controlled (1/(2*a)) P) :
    RiemannHypothesis ↔ Controlled (1/(2*a)) R := by
  rw [rh_iff_complete ha hs hm ht hb he]
  exact ⟨fun h => by simpa using control_sub h (control_add hT hP),
    fun hr => control_add (control_add hT hP) hr⟩

/-- A left vertical contour with an integrable majorant gives a controlled signal. -/
theorem control_left {h d M : ℝ} (hh : 0 < h) (hd : 0 ≤ d) (hm : 0 ≤ M)
    {R : ℝ → ℂ} (hc : Continuous R)
    (hr : ∀ t : ℝ, 0 ≤ t → ‖R t‖ ≤ M * Real.exp (-d*t)) : Controlled h R := by
  apply control_of_bound (M := M) hc
  intro n r h
  have ht : 0 ≤ cell _ n r := mul_nonneg hh.le (add_nonneg (Nat.cast_nonneg _) h.1)
  exact (hr _ ht).trans (mul_le_of_le_one_right hm
    (Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hd) ht)))

/-- Evenness alone does not bound cell energy. -/
theorem even_uncontrolled {h : ℝ} (hh : 0 < h) :
    ∃ F : ℝ → ℂ, (∀ t, F (-t) = F t) ∧ ¬ Controlled h F := by
  refine ⟨fun t => (↑|t| : ℂ), fun t => by simp, ?_⟩
  rintro ⟨_, B, hB, hb⟩
  obtain ⟨n,hn⟩ := exists_nat_gt ((B+1)/h)
  have hm := (div_lt_iff₀ hh).mp hn
  have hi : Continuous (fun r => ‖(↑|cell h n r| : ℂ)‖^2) := by unfold cell; fun_prop
  have ge : (B+1)^2 ≤ energy h (fun t => (↑|t| : ℂ)) n := by
    have he := intervalIntegral.integral_mono_on (μ := volume) (a := (0:ℝ)) (b := 1)
      zero_le_one (intervalIntegrable_const (c := (B+1)^2)) (hi.intervalIntegrable _ _)
      (fun r hr => by
        simp only [Complex.norm_real, Real.norm_eq_abs, abs_abs]
        exact pow_le_pow_left₀ (by positivity) (le_trans
          (show B+1 ≤ cell h n r by unfold cell; nlinarith [mul_nonneg hh.le hr.1])
          (le_abs_self _)) 2)
    simpa [energy] using he
  nlinarith [hb n]

#print axioms initial_of_strip
#print axioms no_right_pole
#print axioms rh_iff_complete
#print axioms rh_iff_tail
#print axioms control_left
#print axioms even_uncontrolled
end Theorem11.Energy
