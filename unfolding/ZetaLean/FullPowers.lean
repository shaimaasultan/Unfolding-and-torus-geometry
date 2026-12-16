import PrimeError

/-! All prime powers on the same lattice and with the same triangle normalization. -/
noncomputable section
open Filter MeasureTheory AddCircle
namespace Theorem11.Energy.FullPowers

def massAt (d t : ℝ) : ℂ := ↑(primeSum d t)

theorem restore (d t : ℝ) : massAt d t = primes d t + higherPowers d t := by
  simp only [massAt,primes,primeOnly,Pi.add_apply,pole,discrepancy]
  ring

theorem split_error (d t : ℝ) :
    massAt d t - pole d t = thetaSmoothed d t + higherPowers d t := by
  rw [restore, primes, thetaSmoothed]
  ring

theorem mass_cont (d : ℝ) : Continuous (massAt d) := by
  have he : massAt d = pole d - discrepancy d := by
    funext t
    simp [massAt,pole,discrepancy]
  rw [he]
  exact (show Continuous (pole d) by unfold pole; fun_prop).sub (continuous_discrepancy d)

lemma term_double {d : ℝ} (hd : 0 < d) (n : ℕ) (t : ℝ) :
    4*primeTerm (2*d) n t = primeTerm d n (t-d) + 2*primeTerm d n t + primeTerm d n (t+d) := by
  unfold primeTerm
  rw [show t-d-Real.log n = t-Real.log n-d by ring,
    show t+d-Real.log n = t-Real.log n+d by ring]
  simp only [← hinge_second hd, ← hinge_second (by positivity : 0 < 2*d),
    sub_add_cancel,add_sub_cancel_right,show ∀ x : ℝ, x-d-d = x-2*d from fun x => by ring,
    show ∀ x : ℝ, x+d+d = x+2*d from fun x => by ring]
  field_simp
  ring

theorem mass_double {d : ℝ} (hd : 0 < d) (t : ℝ) :
    massAt (2*d) t = (massAt d (t-d) + 2*massAt d t + massAt d (t+d))/4 := by
  obtain ⟨N,hn⟩ := exists_nat_gt (Real.exp (t+2*d))
  have h (x : ℝ) (hx : x ≤ t+d) : Real.exp (x+d) < N :=
    (Real.exp_le_exp.mpr (by linarith : x+d ≤ t+2*d)).trans_lt hn
  have he : 4*primeSum (2*d) t = primeSum d (t-d)+2*primeSum d t+primeSum d (t+d) := by
    rw [primeSum_finite hn, primeSum_finite (h (t-d) (by linarith)),
      primeSum_finite (h t (by linarith)), primeSum_finite (h (t+d) le_rfl),
      Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun n _ => term_double hd n t
  unfold massAt
  rw [eq_div_iff (by norm_num : (4:ℂ) ≠ 0),mul_comm]
  exact_mod_cast he

def residual (d t : ℝ) :=
  4 * (massAt (2*d) t - calibration d * massAt d t)

theorem residual_restore {d : ℝ} (hd : 0 < d) (t : ℝ) :
    residual d t = fineResidual d t +
      4 * (higherPowers (2*d) t - calibration d * higherPowers d t) := by
  rw [residual, restore, restore, fine_identity hd,contrast]
  ring

theorem density_cancel (d t : ℝ) :
    residual d t = 4*(calibration d * discrepancy d t - discrepancy (2*d) t) := by
  have he (h : ℝ) : discrepancy h t = pole h t - massAt h t := rfl
  have hp : pole (2*d) t = calibration d * pole d t := by
    unfold pole calibration
    rw [weight_double,show (d:ℂ)*(1/2)/2=d/4 by ring]
    ring
  rw [residual, he, he, hp]
  ring

theorem centered {d : ℝ} (hd : 0 < d) (t : ℝ) :
    residual d t = massAt d (t-d) + massAt d (t+d) - middle d * massAt d t := by
  rw [residual, mass_double hd,middle]
  ring

def edge (d t : ℝ) := (forward d : ℂ)*massAt d t - massAt d (t+d)

theorem edge_discrepancy (d : ℝ) : edge d = vDiff d (discrepancy d) := by
  funext t
  simp only [edge,vDiff,discrepancy,massAt,forward,
    show (t+d)/2 = t/2+d/2 by ring,Real.exp_add,Complex.ofReal_mul]
  ring

theorem edge_cont (d : ℝ) : Continuous (edge d) := by
  have hc := mass_cont d
  unfold edge
  fun_prop

theorem reciprocal {d : ℝ} (hd : 0 < d) (t : ℝ) :
    residual d t = (backward d : ℂ)*edge d (t-d) - edge d t := by
  have hi : (backward d : ℂ)*forward d = 1 := by
    rw [mul_comm]
    exact_mod_cast (reciprocal_weights d).1
  rw [centered hd,edge,edge,sub_add_cancel,(reciprocal_weights d).2]
  linear_combination -massAt d (t-d)*hi

theorem five_step {d : ℝ} (hd : 0 < d) (t : ℝ) :
    residual (2*d) t =
      (residual d (t-2*d) + (middle d+2)*residual d (t-d) +
       (2*middle d+2)*residual d t + (middle d+2)*residual d (t+d) +
       residual d (t+2*d))/4 := by
  rw [centered (by positivity : 0 < 2*d),double_middle]
  simp_rw [mass_double hd,centered hd]
  ring_nf

theorem step {d : ℝ} (hd : 0 < d) :
    residual (2*d) = flank d (adjacent d (residual d)) := by
  funext t
  rw [five_step hd]
  unfold flank adjacent
  rw [show t-2*d+d=t-d by ring, sub_add_cancel, show t+d+d=t+2*d by ring]
  ring

theorem compose {d : ℝ} (hd : 0 < d) :
    residual (4*d) = flank (2*d) (flank d (blockFour d (residual d))) := by
  rw [show 4*d=2*(2*d) by ring,step (by positivity : 0 < 2*d),step hd, adjacent_flank]
  rfl

def gap (d x : ℝ) := edge d (x+4*d) - (endRatio d : ℂ)*edge d x
def ends (d t : ℝ) := -gap d (t-d)/4
def inside (d t : ℝ) :=
  (((backward d : ℂ)-endRatio d)*edge d (t-d) +
    ((backward d : ℂ)-1)*(edge d t + edge d (t+d) + edge d (t+2*d)))/4

theorem weighted {d : ℝ} (hd : 0 < d) (t : ℝ) :
    let b := (backward d : ℂ)
    b^3*residual d t + b^2*residual d (t+d) + b*residual d (t+2*d) +
      residual d (t+3*d) = -gap d (t-d) := by
  simp only [reciprocal hd,gap,endRatio,Complex.ofReal_pow,add_sub_cancel_right,
    show t+2*d-d=t+d by ring,show t+3*d-d=t+2*d by ring,show t-d+4*d=t+3*d by ring]
  ring

theorem unweighted {d : ℝ} (hd : 0 < d) :
    blockFour d (residual d) = ends d + inside d := by
  funext t
  simp only [block_value,reciprocal hd,Pi.add_apply,ends,inside,gap,add_sub_cancel_right,
    show t+2*d-d=t+d by ring,show t+3*d-d=t+2*d by ring,show t-d+4*d=t+3*d by ring]
  ring

def profile (d h : ℝ) (n : ℕ) (r : ℝ) := residual d (cell h n r)
def budget (d : ℝ) (n : ℕ) :=
  (∑ j ∈ Finset.range 4, lowThree (profile d (2*d) (4*n+j)))/4

theorem projected {d : ℝ} (hd : 0 < d) (n : ℕ) :
    cycleCoeff (profile (4*d) (8*d) n) =
      throughScales d n (ends d) + throughScales d n (inside d) := by
  have hv := edge_cont d
  have h1 : Continuous (ends d) := by unfold ends gap; fun_prop
  have h2 : Continuous (inside d) := by unfold inside; fun_prop
  funext k
  have h0 : cycleCoeff (profile (4*d) (8*d) n) k =
      onParent d n k (residual (4*d)) 0 := by simp [onParent]; rfl
  rw [h0,compose hd,unweighted hd,flank_add,flank_add,Pi.add_apply]
  simp only [throughScales,onParent,cycle_integral,Pi.add_apply,mul_add]
  exact intervalIntegral.integral_add
    ((four_cont d n k (flank_cont (2*d) (flank_cont d h1)) 0).intervalIntegrable _ _)
    ((four_cont d n k (flank_cont (2*d) (flank_cont d h2)) 0).intervalIntegrable _ _)

theorem exact_test {d : ℝ} (hd : 0 < d) (n : ℕ) :
    let x := throughScales d n (ends d)
    let y := throughScales d n (inside d)
    lowThree (profile (4*d) (8*d) n) ≤ budget d n ↔
      threePower x + threePower y + threeCross x y ≤ budget d n := by
  change threePower (cycleCoeff _) ≤ _ ↔ _
  rw [projected hd,three_split]

theorem sufficient {d : ℝ} (hd : 0 < d)
    (hh : ∀ᶠ n : ℕ in atTop,
      2*(threePower (throughScales d n (ends d)) +
         threePower (throughScales d n (inside d))) ≤ budget d n) :
    ∀ᶠ n : ℕ in atTop, lowThree (profile (4*d) (8*d) n) ≤ budget d n := by
  filter_upwards [hh] with n hn
  let x := throughScales d n (ends d)
  let y := throughScales d n (inside d)
  refine le_trans ?_ hn
  unfold lowThree threePower
  rw [projected hd]
  simp only [Pi.add_apply]
  linarith only [two_norm_bound (x 0) (y 0),two_norm_bound (x 1) (y 1),
    two_norm_bound (x (-1)) (y (-1))]

/- With all powers included the separate higher-powers bound is unnecessary. -/
variable {d : ℝ} {m : ZeroPoint → ℕ}

theorem edge_implies_rh (D : ContourData d m) (hv : Subexp d (edge d)) :
    RiemannHypothesis := by
  have htail := v_control D.tail
  have he : vDiff d (discrepancy d - signal d m) =
      edge d - modes center (vCoeff d m) := by
    rw [← v_modes D,edge_discrepancy]
    funext t
    simp only [Pi.sub_apply,vDiff]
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
    have hr : Rate d (edge d) b := by
      unfold Rate
      rw [show 2*b = (center i).re by unfold b; ring]
      exact hv _ hp
    have ht := damp_control D.width hb htail
    rw [damp_sub] at ht
    have hc := control_sub (damp_of_rate D.width hb (edge_cont d) hr) ht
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


theorem edge_subexp_iff (D : ContourData d m) :
    Subexp d (edge d) ↔ RiemannHypothesis := by
  refine ⟨edge_implies_rh D, fun rh ε he => ?_⟩
  have hs := (rh_iff_energy D.width D.strip D.mult D.mass).mp rh
  have hc := control_add D.tail hs
  rw [sub_add_cancel] at hc
  rw [edge_discrepancy]
  obtain ⟨_,B,hB,hb⟩ := v_control hc
  refine ⟨B,hB,Eventually.of_forall fun n => (hb n).trans ?_⟩
  have hd := D.width
  exact le_mul_of_one_le_right hB (Real.one_le_exp_iff.mpr (by positivity))

open scoped Topology in
theorem full_log_regular (hne : riemannZeta (1/2) ≠ 0) :
    Tendsto (fun s : ℂ => s * (-deriv riemannZeta (s+1/2) / riemannZeta (s+1/2)))
      (𝓝 0) (𝓝 0) := by
  have ha : AnalyticAt ℂ riemannZeta (1/2) := by
    apply Complex.analyticAt_of_differentiable_on_punctured_nhds_of_continuousAt
    · filter_upwards [(eventually_ne_nhds (by norm_num : (1:ℂ)/2 ≠ 1)).filter_mono
        nhdsWithin_le_nhds] with s hs
      exact differentiableAt_riemannZeta hs
    · exact (differentiableAt_riemannZeta (by norm_num : (1:ℂ)/2 ≠ 1)).continuousAt
  have hs : Tendsto (fun s : ℂ => s + 1/2) (𝓝 0) (𝓝 (1/2)) := by
    simpa using (tendsto_id (α := ℂ) (x := 𝓝 0)).add
      (tendsto_const_nhds (x := (1:ℂ)/2))
  have hl := ((ha.deriv.continuousAt.tendsto.comp hs).neg).div
    (ha.continuousAt.tendsto.comp hs) hne
  simpa only [Function.comp_def, id_eq,zero_mul] using
    ((tendsto_id (α := ℂ) (x := 𝓝 0)).mul hl)

theorem positive_shift_gain (M c : ℝ) (hm : 2 ≤ M) (hc : 0 < c) :
    1 < fiveGain M c := by
  unfold fiveGain
  nlinarith [mul_nonneg hc.le (show 0 ≤ M by linarith)]

theorem slow_mode_growth {M N c : ℝ} (hm : 2 ≤ M) (hn : 2 ≤ N)
    (hc : 0 < c) (h2 : 0 < 2*c^2-1) :
    1 < fiveGain M c * fiveGain N (2*c^2-1) :=
  one_lt_mul_of_lt_of_le (positive_shift_gain _ _ hm hc)
    (positive_shift_gain _ _ hn h2).le

#print axioms restore
#print axioms split_error
#print axioms mass_cont
#print axioms term_double
#print axioms mass_double
#print axioms residual_restore
#print axioms density_cancel
#print axioms centered
#print axioms edge_discrepancy
#print axioms edge_cont
#print axioms reciprocal
#print axioms five_step
#print axioms step
#print axioms compose
#print axioms weighted
#print axioms unweighted
#print axioms projected
#print axioms exact_test
#print axioms sufficient
#print axioms edge_implies_rh
#print axioms edge_subexp_iff
#print axioms full_log_regular
#print axioms positive_shift_gain
#print axioms slow_mode_growth
end Theorem11.Energy.FullPowers
