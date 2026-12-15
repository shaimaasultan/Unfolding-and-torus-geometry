import PrimeScale

/-! Exact accumulated mean-square losses at arbitrary dyadic depth. -/
noncomputable section
open Finset Filter
namespace Theorem11.Energy

def level (d : ℝ) : ℕ → ℝ
  | 0 => d
  | k+1 => level d k / 2

lemma level_pos {d : ℝ} (hd : 0 < d) (k : ℕ) : 0 < level d k := by
  induction k with
  | zero => exact hd
  | succ k ih => exact half_pos ih

/-- Bring a profile of fine-window energies back to the original offsets. -/
def bring (d : ℝ) : ℕ → (ℝ → ℝ) → (ℝ → ℝ)
  | 0, f => f
  | k+1, f => bring d k (liftE (level d (k+1)) f)

lemma bring_sub (d : ℝ) (k : ℕ) (f g : ℝ → ℝ) :
    bring d k (f-g) = bring d k f - bring d k g := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih =>
    have hl (s : ℝ) : liftE s (f-g) = liftE s f - liftE s g := by
      funext t
      simp only [liftE, smoothE, mixE, translateV, Pi.sub_apply]
      ring
    rw [bring,hl,ih]
    rfl

lemma bring_mono (d : ℝ) (k : ℕ) {f g : ℝ → ℝ} (hf : f ≤ g) :
    bring d k f ≤ bring d k g := by
  induction k generalizing f g with
  | zero => exact hf
  | succ k ih => exact ih (liftE_mono _ hf)

def fineBudget (d h : ℝ) (n k : ℕ) := bring d k (scaleMean (level d k) h n)

theorem budget_mono {d : ℝ} (hd : 0 < d) (h : ℝ) (n k : ℕ) :
    fineBudget d h n k ≤ fineBudget d h n (k+1) := by
  have he := mean_step (level_pos hd (k+1)) h n
  rw [show 2*level d (k+1) = level d k by rw [level]; ring] at he
  exact bring_mono d k he

/-- Squared distance of a translated fine function from a fixed reference. -/
def distanceE (h : ℝ) (n : ℕ) (F H : ℝ → ℂ) (s : ℝ) :=
  energy h (translateV s F - H) n

def affineE (h : ℝ) (n : ℕ) (F H : ℝ → ℂ) :=
  windowV h n F - distanceE h n F H

lemma affine_shift (h : ℝ) (n : ℕ) (F H : ℝ → ℂ) (s : ℝ) :
    affineE h n (translateV s F) H = translateV s (affineE h n F H) := by
  funext x
  unfold affineE windowV distanceE translateV
  simp only [Pi.sub_apply,add_assoc]

lemma affine_mix (h : ℝ) (n : ℕ) {F G H : ℝ → ℂ} (hf : Continuous F)
    (hg : Continuous G) (hh : Continuous H) (a : ℝ) :
    affineE h n (mixV a F G) H = mixE a (affineE h n F H) (affineE h n G H) := by
  funext s
  have hx : Continuous (translateV s F - H) := by apply Continuous.sub _ hh; unfold translateV; fun_prop
  have hy : Continuous (translateV s G - H) := by apply Continuous.sub _ hh; unfold translateV; fun_prop
  have he := window_mix h n hx hy a 0
  have hz (J : ℝ → ℂ) : windowV h n J 0 = energy h J n := by
    unfold windowV translateV
    simp
  have hm : mixV a (translateV s F - H) (translateV s G - H) =
      translateV s (mixV a F G) - H := by
    funext t
    simp only [mixV,translateV,Pi.sub_apply]
    ring
  have hs : translateV s F - H - (translateV s G - H) = translateV s (F-G) := by
    funext t
    simp [translateV]
  simp only [mixE,hz,hm,hs] at he
  simp only [affineE,Pi.sub_apply,window_mix h n hf hg,mixE,distanceE,he]
  unfold windowV
  ring

lemma affine_step (h : ℝ) (n : ℕ) {F H : ℝ → ℂ} (hf : Continuous F)
    (hh : Continuous H) (s : ℝ) :
    affineE h n (liftV s F) H = liftE s (affineE h n F H) := by
  have ht (u : ℝ) : Continuous (translateV u F) := by unfold translateV; fun_prop
  have hl : Continuous (mixV (1/2) (translateV (-s) F) F) := by unfold mixV translateV; fun_prop
  have hr : Continuous (mixV (1/2) F (translateV s F)) := by unfold mixV translateV; fun_prop
  have hs : Continuous (smoothV s F) := by unfold smoothV mixV translateV; fun_prop
  have hu : Continuous (translateV s (smoothV s F)) := by unfold translateV; fun_prop
  rw [liftV,affine_mix h n hs hu hh,affine_shift]
  unfold smoothV liftE smoothE
  rw [affine_mix h n hl hr hh,affine_mix h n (ht _) hf hh,affine_mix h n hf (ht _) hh,
    affine_shift,affine_shift]

theorem affine_cycles {d : ℝ} (hd : 0 < d) (h : ℝ) (n k : ℕ)
    {H : ℝ → ℂ} (hh : Continuous H) :
    bring d k (affineE h n (normV (level d k)) H) = affineE h n (normV d) H := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have he := normV_double (level_pos hd (k+1))
    rw [show 2*level d (k+1) = level d k by rw [level]; ring] at he
    rw [bring,← affine_step h n (normV_cont _) hh,← he,ih]

def spread (d h : ℝ) (n k : ℕ) (s : ℝ) :=
  bring d k (distanceE h n (normV (level d k)) (translateV s (normV d))) s

theorem exact_spread {d : ℝ} (hd : 0 < d) (h : ℝ) (n k : ℕ) (s : ℝ) :
    fineBudget d h n k s = scaleMean d h n s + spread d h n k s := by
  have hc := normV_cont d
  have ht : Continuous (translateV s (normV d)) := by unfold translateV; fun_prop
  have he := affine_cycles hd h n k ht
  unfold affineE at he
  rw [bring_sub] at he
  have hv := congrFun he s
  simp only [Pi.sub_apply,distanceE,sub_self,energy,norm_zero,
    ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow,intervalIntegral.integral_zero,sub_zero] at hv
  exact sub_eq_iff_eq_add.mp hv

#print axioms budget_mono
#print axioms affine_mix
#print axioms affine_cycles
#print axioms exact_spread

/-- Each loss is a weighted mean of actual squared differences at that split. -/
def cycleLoss (d h : ℝ) (n j : ℕ) :=
  bring d j (spread (level d j) h n 1)

theorem loss_step {d : ℝ} (hd : 0 < d) (h : ℝ) (n j : ℕ) (s : ℝ) :
    cycleLoss d h n j s = fineBudget d h n (j+1) s - fineBudget d h n j s := by
  have he : spread (level d j) h n 1 =
      fineBudget (level d j) h n 1 - scaleMean (level d j) h n := by
    funext u
    rw [Pi.sub_apply, exact_spread (level_pos hd j)]
    ring
  rw [cycleLoss,he,bring_sub]
  rfl

theorem loss_nonneg {d : ℝ} (hd : 0 < d) (h : ℝ) (n j : ℕ) (s : ℝ) :
    0 ≤ cycleLoss d h n j s := by
  rw [loss_step hd]
  exact sub_nonneg.mpr (budget_mono hd h n j s)

def totalLoss (d h : ℝ) (n k : ℕ) (s : ℝ) :=
  ∑ j ∈ range k, cycleLoss d h n j s

theorem accumulated_loss {d : ℝ} (hd : 0 < d) (h : ℝ) (n k : ℕ) (s : ℝ) :
    totalLoss d h n k s = spread d h n k s := by
  have he : totalLoss d h n k s = fineBudget d h n k s - scaleMean d h n s := by
    induction k with
    | zero => simp [totalLoss,fineBudget,bring,level]
    | succ k ih =>
      unfold totalLoss at *
      rw [sum_range_succ,ih,loss_step hd]
      ring
  rw [he,exact_spread hd]
  ring

theorem loss_fraction {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) (s : ℝ)
    (ht : Tendsto (fun k => fineBudget d h n k s) atTop atTop) :
    Tendsto (fun k => totalLoss d h n k s / fineBudget d h n k s) atTop (nhds 1) := by
  have hz := (tendsto_const_nhds (x := (1:ℝ))).sub
    (tendsto_const_nhds (x := scaleMean d h n s) |>.div_atTop ht)
  rw [sub_zero] at hz
  apply hz.congr'
  filter_upwards [ht.eventually (eventually_gt_atTop 0)] with k hk
  rw [accumulated_loss hd]
  have he := exact_spread hd h n k s
  field_simp
  linarith

/-- Convert the two offsets back to the original units of the single-function test. -/
def pairBudget (d : ℝ) (f : ℝ → ℝ) :=
  (forward d - 1)^2 * (f 0 + Real.exp (-d) * f (-d))

theorem original_units {d : ℝ} (hd : 0 < d) (n : ℕ) :
    pairBudget d (scaleMean d (2*d) n) =
      energy (2*d) (incoming d) n + energy (2*d) (outgoing d) n := by
  have hp : 1 < forward d := Real.one_lt_exp_iff.mpr (by positivity)
  have hn : forward d - 1 ≠ 0 := by linarith
  rw [pairBudget,scaleMean_raw,scaleMean_raw,single_window]
  unfold windowV translateV
  simp only [add_zero,← sub_eq_add_neg]
  field_simp
  ring

theorem exact_remainder {d : ℝ} (hd : 0 < d) (n k : ℕ) :
    pairBudget d (fineBudget d (2*d) n k) - pairBudget d (totalLoss d (2*d) n k) =
      energy (2*d) (incoming d) n + energy (2*d) (outgoing d) n := by
  rw [← original_units hd]
  unfold pairBudget
  rw [exact_spread hd,exact_spread hd,accumulated_loss hd,accumulated_loss hd]
  ring

def lossTest (d : ℝ) (depth : ℕ → ℕ) : Prop :=
  ∀ᶠ n : ℕ in atTop, pairBudget d (fineBudget d (2*d) n (depth n)) - 8*sameMean d (2*d) n ≤
    pairBudget d (totalLoss d (2*d) n (depth n))

theorem loss_iff_v {d : ℝ} (hd : 0 < d) (depth : ℕ → ℕ) :
    lossTest d depth ↔ vTest d := by
  unfold lossTest vTest
  apply eventually_congr
  exact Eventually.of_forall fun n => by
    rw [← exact_remainder hd n (depth n)]
    constructor <;> intro he <;> linarith

theorem loss_implies_rh {d : ℝ} {m : ZeroPoint → ℕ} (D : ContourData d m)
    (hg : Controlled d (higherPowers d)) {depth : ℕ → ℕ} (hl : lossTest d depth) :
    RiemannHypothesis :=
  v_test_implies_rh D hg ((loss_iff_v D.width depth).mp hl)

theorem loss_iff_rh {d : ℝ} {m : ZeroPoint → ℕ} (D : ContourData d m)
    (hg : Controlled d (higherPowers d)) (ha : Tendsto (sameMean d (2*d)) atTop atTop)
    (depth : ℕ → ℕ) : lossTest d depth ↔ RiemannHypothesis :=
  (loss_iff_v D.width depth).trans (v_test_iff_rh D hg ha)

#print axioms loss_step
#print axioms loss_nonneg
#print axioms accumulated_loss
#print axioms loss_fraction
#print axioms original_units
#print axioms exact_remainder
#print axioms loss_iff_v
#print axioms loss_implies_rh
#print axioms loss_iff_rh
end Theorem11.Energy
