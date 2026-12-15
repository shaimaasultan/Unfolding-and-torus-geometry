import PrimeSingle

/-! Dyadic composition for V and the normalized mean-square comparison. -/
noncomputable section
open MeasureTheory
namespace Theorem11.Energy

def translateV {α : Type} (s : ℝ) (F : ℝ → α) (t : ℝ) := F (t+s)
def mixV (a : ℝ) (F G : ℝ → ℂ) (t : ℝ) := (a:ℂ)*F t + (1-(a:ℂ))*G t
def mixE (a : ℝ) (f g : ℝ → ℝ) (s : ℝ) := a*f s + (1-a)*g s
def ratioV (d : ℝ) := forward d / (forward d + 1)
def normV (d t : ℝ) := outgoing d t / ((forward d : ℂ) - 1)

def smoothV (d : ℝ) (F : ℝ → ℂ) :=
  mixV (1/2) (mixV (1/2) (translateV (-d) F) F) (mixV (1/2) F (translateV d F))
def liftV (d : ℝ) (F : ℝ → ℂ) :=
  mixV (ratioV d) (smoothV d F) (translateV d (smoothV d F))
def smoothE (d : ℝ) (f : ℝ → ℝ) :=
  mixE (1/2) (mixE (1/2) (translateV (-d) f) f) (mixE (1/2) f (translateV d f))
def liftE (d : ℝ) (f : ℝ → ℝ) :=
  mixE (ratioV d) (smoothE d f) (translateV d (smoothE d f))

lemma forward_double (d : ℝ) : forward (2*d) = forward d ^ 2 := by
  unfold forward
  rw [pow_two, ← Real.exp_add]
  congr 1
  ring

theorem v_double {d : ℝ} (hd : 0 < d) (t : ℝ) :
    outgoing (2*d) t =
      ((forward d : ℂ) * outgoing d (t-d) + (2*forward d+1 : ℂ) * outgoing d t +
        ((forward d : ℂ)+2) * outgoing d (t+d) + outgoing d (t+2*d))/4 := by
  unfold outgoing
  rw [prime_dyadic hd, prime_dyadic hd, forward_double, Complex.ofReal_pow,
    sub_add_cancel, show t+2*d- d = t+d by ring, show t+d+d = t+2*d by ring]
  ring

theorem normV_double {d : ℝ} (hd : 0 < d) :
    normV (2*d) = liftV d (normV d) := by
  have hp : 1 < forward d := Real.one_lt_exp_iff.mpr (by positivity)
  have ha : (forward d : ℂ) + 1 ≠ 0 := by exact_mod_cast (by linarith : forward d + 1 ≠ 0)
  have hb : (forward d : ℂ) - 1 ≠ 0 := by exact_mod_cast (by linarith : forward d - 1 ≠ 0)
  funext t
  unfold normV liftV smoothV mixV translateV ratioV
  simp only [v_double hd, forward_double, Complex.ofReal_pow, Complex.ofReal_div,
    Complex.ofReal_one, Complex.ofReal_add, Complex.ofReal_ofNat, add_neg_cancel_right,
    show t + -d = t-d by ring, show t+d+d = t+2*d by ring]
  rw [show (forward d : ℂ)^2 - 1 = ((forward d : ℂ)+1)*(forward d-1 : ℂ) by ring]
  field_simp
  ring

theorem normV_quarter {d : ℝ} (hd : 0 < d) :
    normV d = liftV (d/2) (liftV (d/4) (normV (d/4))) := by
  have h1 := normV_double (half_pos hd)
  have h2 := normV_double (show 0 < d/4 by positivity)
  rw [show 2*(d/2) = d by ring] at h1
  rw [show 2*(d/4) = d/2 by ring] at h2
  rw [h1,h2]

def windowV (h : ℝ) (n : ℕ) (F : ℝ → ℂ) (s : ℝ) := energy h (translateV s F) n

lemma window_shift (h : ℝ) (n : ℕ) (F : ℝ → ℂ) (s : ℝ) :
    windowV h n (translateV s F) = translateV s (windowV h n F) := by
  funext x
  unfold windowV translateV
  simp only [add_assoc]

theorem mix_loss (a : ℝ) (x y : ℂ) :
    ‖(a:ℂ)*x+(1-(a:ℂ))*y‖^2 =
      a*‖x‖^2+(1-a)*‖y‖^2-a*(1-a)*‖x-y‖^2 := by
  simp [← Complex.normSq_eq_norm_sq,Complex.normSq_apply]
  ring

theorem window_mix (h : ℝ) (n : ℕ) {F G : ℝ → ℂ} (hf : Continuous F)
    (hg : Continuous G) (a s : ℝ) :
    windowV h n (mixV a F G) s = mixE a (windowV h n F) (windowV h n G) s -
      a*(1-a)*windowV h n (F-G) s := by
  have hi (H : ℝ → ℂ) (hh : Continuous H) :
      IntervalIntegrable (fun r => ‖translateV s H (cell h n r)‖^2) volume 0 1 := by
    apply Continuous.intervalIntegrable
    unfold translateV cell
    fun_prop
  unfold mixE windowV energy
  rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul,
    ← intervalIntegral.integral_const_mul,
    ← intervalIntegral.integral_add ((hi F hf).const_mul _) ((hi G hg).const_mul _),
    ← intervalIntegral.integral_sub (((hi F hf).const_mul _).add ((hi G hg).const_mul _))
      ((hi (F-G) (hf.sub hg)).const_mul _)]
  apply intervalIntegral.integral_congr
  intro r _
  exact mix_loss a _ _

#print axioms v_double
#print axioms normV_double
#print axioms normV_quarter
#print axioms mix_loss
#print axioms window_mix
def CoversV (h : ℝ) (n : ℕ) (F : ℝ → ℂ) (f : ℝ → ℝ) :=
  Continuous F ∧ ∀ s, windowV h n F s ≤ f s

variable {h : ℝ} {n : ℕ} {F G : ℝ → ℂ} {f g : ℝ → ℝ}

lemma CoversV.shift (hf : CoversV h n F f) (u : ℝ) :
    CoversV h n (translateV u F) (translateV u f) := by
  have hc := hf.1
  constructor
  · unfold translateV; fun_prop
  · rw [window_shift]
    exact fun s => hf.2 (s+u)

lemma CoversV.mix (hf : CoversV h n F f) (hg : CoversV h n G g)
    {a : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1) :
    CoversV h n (mixV a F G) (mixE a f g) := by
  have hc := hf.1
  have hd := hg.1
  constructor
  · unfold mixV; fun_prop
  intro s
  rw [window_mix h n hc hd]
  refine (sub_le_self _ (mul_nonneg (mul_nonneg ha (sub_nonneg.mpr hb))
    (energy_nonneg h (translateV s (F-G)) n))).trans ?_
  exact add_le_add (mul_le_mul_of_nonneg_left (hf.2 s) ha)
    (mul_le_mul_of_nonneg_left (hg.2 s) (sub_nonneg.mpr hb))

lemma CoversV.mid (hf : CoversV h n F f) (hg : CoversV h n G g) :
    CoversV h n (mixV (1/2) F G) (mixE (1/2) f g) :=
  hf.mix hg (by norm_num) (by norm_num)

theorem CoversV.step (hf : CoversV h n F f) (d : ℝ) :
    CoversV h n (liftV d F) (liftE d f) := by
  have hs : CoversV h n (smoothV d F) (smoothE d f) :=
    ((hf.shift (-d)).mid hf).mid (hf.mid (hf.shift d))
  have hp : 0 < forward d := Real.exp_pos _
  exact hs.mix (hs.shift d) (by unfold ratioV; positivity)
    (by unfold ratioV; exact (div_le_one (by positivity)).mpr (by linarith))

lemma normV_cont (d : ℝ) : Continuous (normV d) := by
  have hc := v_cont d
  unfold normV
  fun_prop

def scaleMean (d h : ℝ) (n : ℕ) := windowV h n (normV d)

theorem mean_step {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    scaleMean (2*d) h n ≤ liftE d (scaleMean d h n) := by
  have hf : CoversV h n (normV d) (scaleMean d h n) := ⟨normV_cont d,fun _ => le_rfl⟩
  unfold scaleMean
  rw [normV_double hd]
  exact (hf.step d).2

theorem liftE_mono (d : ℝ) (hle : f ≤ g) : liftE d f ≤ liftE d g := by
  have hp : 0 < forward d := Real.exp_pos _
  have ha : 0 ≤ ratioV d := by unfold ratioV; positivity
  have hb : 0 ≤ 1-ratioV d := sub_nonneg.mpr ((div_le_one (by positivity :
    0 < forward d + 1)).mpr (by linarith))
  have hs (s : ℝ) : smoothE d f s ≤ smoothE d g s := by
    unfold smoothE mixE translateV
    linarith [hle (s + -d),hle s,hle (s+d)]
  intro s
  exact add_le_add (mul_le_mul_of_nonneg_left (hs s) ha)
    (mul_le_mul_of_nonneg_left (hs (s+d)) hb)

theorem three_scale_chain {d : ℝ} (hd : 0 < d) (h : ℝ) (n : ℕ) :
    scaleMean d h n ≤ liftE (d/2) (scaleMean (d/2) h n) ∧
    liftE (d/2) (scaleMean (d/2) h n) ≤
      liftE (d/2) (liftE (d/4) (scaleMean (d/4) h n)) := by
  have h1 := mean_step (half_pos hd) h n
  have h2 := mean_step (show 0 < d/4 by positivity) h n
  rw [show 2*(d/2) = d by ring] at h1
  rw [show 2*(d/4) = d/2 by ring] at h2
  exact ⟨h1, liftE_mono _ h2⟩

#print axioms CoversV.step
#print axioms mean_step
#print axioms liftE_mono
#print axioms three_scale_chain

theorem scaleMean_raw (d h : ℝ) (n : ℕ) (s : ℝ) :
    scaleMean d h n s = windowV h n (outgoing d) s / (forward d - 1)^2 := by
  unfold scaleMean windowV energy
  rw [← intervalIntegral.integral_div]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only [translateV,normV]
  rw [norm_div,div_pow, ← Complex.ofReal_one, ← Complex.ofReal_sub, Complex.norm_real,
    Real.norm_eq_abs,sq_abs]

theorem liftV_constant (d : ℝ) (c : ℂ) :
    liftV d (fun _ => c) = fun _ => c := by
  funext t
  unfold liftV smoothV translateV mixV
  ring

#print axioms scaleMean_raw
#print axioms liftV_constant

/-- A common window beginning at log 2. All primes are included by primes_finite. -/
def smallWindow := Real.log 2 / 128

lemma log_margin : Real.log 2 < 2 * Real.log (3/2) := by
  have hl := Real.log_lt_log (by norm_num : (0:ℝ) < 2)
    (by norm_num : (2:ℝ) < (3/2)^2)
  rw [Real.log_pow] at hl
  norm_num at hl
  exact hl

lemma only_two {t s : ℝ} (hu : t+s < Real.log 3) :
    primes s t = (primeTerm s 2 t : ℂ) := by
  have hx : Real.exp (t+s) < (↑(3:ℕ):ℝ) := by
    push_cast
    exact (Real.lt_log_iff_exp_lt (by norm_num : (0:ℝ) < 3)).mp hu
  rw [primes_finite hx]
  norm_num [Finset.sum_range_succ,Nat.not_prime_zero,Nat.not_prime_one,Nat.prime_two]

lemma isolated_value {t s : ℝ} (hs : 0 < s) (hl : Real.log 2 ≤ t)
    (ht : t - Real.log 2 ≤ s) (hu : t+2*s < Real.log 3) :
    ‖outgoing s t‖ =
      Real.log 2 / Real.sqrt 2 * (forward s * (s - (t-Real.log 2)) / s^2) := by
  have hv : vm 2 = Real.log 2 := by
    have hp : IsPrimePow (2:ℕ) := (Nat.prime_iff.mp Nat.prime_two).isPrimePow
    simp [vm,hp,Nat.prime_two.minFac_eq]
  have hz : primeTerm s 2 (t+s) = 0 := by
    unfold primeTerm
    push_cast
    rw [abs_of_nonneg (by linarith : 0 ≤ t+s-Real.log 2),
      max_eq_left (by linarith : s-(t+s-Real.log 2) ≤ 0),zero_div,mul_zero]
  rw [(edges_prime_only s t).2,only_two (by linarith : t+s < Real.log 3),
    only_two (by linarith : t+s+s < Real.log 3),hz,Complex.ofReal_zero, sub_zero,
    ← Complex.ofReal_mul,Complex.norm_real,Real.norm_eq_abs]
  unfold primeTerm
  rw [hv]
  push_cast
  rw [abs_of_nonneg (sub_nonneg.mpr hl), max_eq_right (sub_nonneg.mpr ht)]
  have hlog := Real.log_pos (by norm_num : (1:ℝ) < 2)
  have hp : 0 < forward s := Real.exp_pos _
  have hw := sub_nonneg.mpr ht
  rw [abs_of_nonneg (by positivity)]
  ring

theorem small_increase {s : ℝ} (hs : 4*smallWindow ≤ s) (hb : s ≤ 8*smallWindow) :
    energy smallWindow (outgoing (2*s)) 128 < energy smallWindow (outgoing s) 128 := by
  have hlog := Real.log_pos (by norm_num : (1:ℝ) < 2)
  have hw : 0 < smallWindow := by unfold smallWindow; positivity
  have he : Real.log 2 = 128*smallWindow := by unfold smallWindow; ring
  have hp : 0 < s := by linarith
  have hm := log_margin
  rw [Real.log_div (by norm_num : (3:ℝ) ≠ 0) (by norm_num : (2:ℝ) ≠ 0)] at hm
  have hq : forward s < 3/2 := by
    rw [forward,← Real.lt_log_iff_exp_lt (by norm_num : (0:ℝ) < 3/2),
      Real.log_div (by norm_num : (3:ℝ) ≠ 0) (by norm_num : (2:ℝ) ≠ 0)]
    linarith
  have hlt (r : ℝ) (hr : r ∈ Set.Icc (0:ℝ) 1) :
      ‖outgoing (2*s) (cell smallWindow 128 r)‖^2 <
        ‖outgoing s (cell smallWindow 128 r)‖^2 := by
    let t := cell smallWindow 128 r
    have ht : Real.log 2 ≤ t ∧ t ≤ Real.log 2 + smallWindow := by
      unfold t cell
      push_cast
      constructor <;> nlinarith [hr.1,hr.2]
    apply pow_lt_pow_left₀ _ (norm_nonneg _) (by decide)
    change ‖outgoing (2*s) t‖ < ‖outgoing s t‖
    rw [isolated_value (by positivity : 0 < 2*s) ht.1 (by linarith) (by linarith),
      isolated_value hp ht.1 (by linarith) (by linarith),forward_double]
    apply mul_lt_mul_of_pos_left _ (by positivity)
    have hpos : 0 < forward s := Real.exp_pos _
    have hh : forward s * (2*s-(t-Real.log 2)) < 4*(s-(t-Real.log 2)) := by
      nlinarith [mul_lt_mul_of_pos_right hq (by linarith : 0 < 2*s-(t-Real.log 2))]
    field_simp
    linarith
  have hc (u : ℝ) : Continuous (fun r => ‖outgoing u (cell smallWindow 128 r)‖^2) := by
    have hv := v_cont u
    unfold cell
    fun_prop
  exact intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    zero_lt_one (hc _).continuousOn (hc _).continuousOn
    (fun r hr => (hlt r ⟨hr.1.le,hr.2⟩).le)
    ⟨0,⟨le_rfl,zero_le_one⟩,hlt 0 ⟨le_rfl,zero_le_one⟩⟩

theorem prime_scale_counterexample :
    ∃ d h : ℝ, 0 < d ∧ 0 < h ∧ energy h (outgoing d) 128 < energy h (outgoing (d/2)) 128 ∧
      energy h (outgoing (d/2)) 128 < energy h (outgoing (d/4)) 128 := by
  have hw : 0 < smallWindow := by unfold smallWindow; exact div_pos (Real.log_pos (by norm_num)) (by norm_num)
  let d := 16*smallWindow
  refine ⟨d,smallWindow,by unfold d; positivity,hw,?_,?_⟩
  · simpa only [show 2*(d/2) = d by ring] using
      (small_increase (s := d/2) (by unfold d; linarith) (by unfold d; linarith))
  · simpa only [show 2*(d/4) = d/2 by ring] using
      (small_increase (s := d/4) (by unfold d; linarith) (by unfold d; linarith))

#print axioms isolated_value
#print axioms small_increase
#print axioms prime_scale_counterexample
end Theorem11.Energy
