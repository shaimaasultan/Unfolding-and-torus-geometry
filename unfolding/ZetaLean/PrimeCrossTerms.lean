import PrimeRefinement

/-! Ordered distinct-prime contributions on a translated two-scale cell. -/
noncomputable section
open Finset MeasureTheory
namespace Theorem11.Energy

def signedTerm (d : ℝ) (p : ℕ) (t : ℝ) : ℝ :=
  if Nat.Prime p then primeTerm (2*d) p t - Real.cosh (d/4)^2 * primeTerm d p t else 0

def diagonal (s : Finset ℕ) (v : ℕ → ℝ) := ∑ p ∈ s, (v p)^2
def cross (s : Finset ℕ) (v : ℕ → ℝ) := ∑ p ∈ s, ∑ q ∈ s.erase p, v p * v q

theorem square_pairs (s : Finset ℕ) (v : ℕ → ℝ) :
    (∑ p ∈ s, v p)^2 = diagonal s v + cross s v := by
  rw [pow_two, sum_mul, diagonal, cross, ← sum_add_distrib]
  apply sum_congr rfl
  intro p hp
  rw [mul_sum, pow_two]
  exact (add_sum_erase _ (fun q => v p * v q) hp).symm

theorem contrast_finite {d t : ℝ} (hd : 0 < d) {N : ℕ} (hn : Real.exp (t+2*d) < N) :
    contrast d t = ↑(∑ p ∈ range N, signedTerm d p t) := by
  have hn' : Real.exp (t+d) < N :=
    (Real.exp_lt_exp.mpr (by linarith : t+d < t+2*d)).trans hn
  rw [contrast, primes_finite hn, primes_finite hn']
  have he : calibration d = ((Real.cosh (d/4)^2 : ℝ) : ℂ) := by
    simp [calibration]
  rw [he, ← Complex.ofReal_mul, ← Complex.ofReal_sub,mul_sum,← sum_sub_distrib]
  congr 1
  apply sum_congr rfl
  intro p _
  by_cases hp : p.Prime <;> simp [signedTerm,hp]

def cellTerm (d h : ℝ) (n : ℕ) (r : ℝ) (p : ℕ) := signedTerm d p (cell h n r)
def diagMean (d h : ℝ) (n N : ℕ) :=
  ∫ r in (0:ℝ)..1, diagonal (range N) (cellTerm d h n r)
def crossMean (d h : ℝ) (n N : ℕ) :=
  ∫ r in (0:ℝ)..1, cross (range N) (cellTerm d h n r)

lemma term_cont (d h : ℝ) (n p : ℕ) : Continuous (fun r => cellTerm d h n r p) := by
  by_cases hp : Nat.Prime p
  · simp only [cellTerm,cell,signedTerm,if_pos hp,primeTerm]
    fun_prop
  · simp [cellTerm,signedTerm,hp,continuous_const]

theorem contrast_energy {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) {N : ℕ}
    (hn : Real.exp (cell h n 1 + 2*d) < N) :
    energy h (contrast d) n = diagMean d h n N + crossMean d h n N := by
  have hc := term_cont d h n
  have hi : Continuous (fun r => diagonal (range N) (cellTerm d h n r)) := by
    unfold diagonal
    exact continuous_finset_sum _ (fun p _ => (hc p).pow 2)
  have hj : Continuous (fun r => cross (range N) (cellTerm d h n r)) := by
    unfold cross
    exact continuous_finset_sum _ (fun p _ => continuous_finset_sum _ (fun q _ => (hc p).mul (hc q)))
  rw [diagMean,crossMean,← intervalIntegral.integral_add (hi.intervalIntegrable _ _)
    (hj.intervalIntegrable _ _)]
  apply intervalIntegral.integral_congr
  intro r hr
  rw [Set.uIcc_of_le zero_le_one] at hr
  have ht : cell h n r ≤ cell h n 1 :=
    mul_le_mul_of_nonneg_left (add_le_add_left hr.2 _) hh.le
  dsimp only
  rw [contrast_finite hd ((Real.exp_le_exp.mpr (add_le_add_right ht (2*d))).trans_lt hn),
    Complex.norm_real,Real.norm_eq_abs,sq_abs]
  exact square_pairs (range N) (cellTerm d h n r)

/-- Bounded degree in both directions controls any selected family of ordered pairs. -/
theorem sparse_pairs (s : Finset ℕ) (v : ℕ → ℝ) (edges : ℕ → Finset ℕ)
    (K : ℕ) (hout : ∀ p ∈ s, (edges p).card ≤ K)
    (hin : ∀ q ∈ s, (s.filter fun p => q ∈ edges p).card ≤ K)
    (hsub : ∀ p ∈ s, edges p ⊆ s) :
    (∑ p ∈ s, ∑ q ∈ edges p, |v p * v q|) ≤ (K:ℝ)*diagonal s v := by
  have h1 : (∑ p ∈ s, ∑ _q ∈ edges p, (v p)^2) ≤ (K:ℝ)*diagonal s v := by
    rw [diagonal,mul_sum]
    apply sum_le_sum
    intro p hp
    rw [sum_const,nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hout p hp) (sq_nonneg _)
  have h2 : (∑ p ∈ s, ∑ q ∈ edges p, (v q)^2) ≤ (K:ℝ)*diagonal s v := by
    rw [show (∑ p ∈ s, ∑ q ∈ edges p, (v q)^2) =
        ∑ p ∈ s, ∑ q ∈ s, if q ∈ edges p then (v q)^2 else 0 by
      apply sum_congr rfl
      intro p hp
      rw [← sum_filter,filter_mem_eq_inter,inter_eq_right.mpr (hsub p hp)]]
    rw [sum_comm,diagonal,mul_sum]
    apply sum_le_sum
    intro q hq
    rw [← sum_filter,sum_const,nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hin q hq) (sq_nonneg _)
  have he : 2 * (∑ p ∈ s, ∑ q ∈ edges p, |v p * v q|) ≤
      (∑ p ∈ s, ∑ _q ∈ edges p, (v p)^2) + (∑ p ∈ s, ∑ q ∈ edges p, (v q)^2) := by
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro p _
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro q _
    rw [abs_mul]
    nlinarith [sq_nonneg (|v p|-|v q|),sq_abs (v p),sq_abs (v q)]
  linarith

#print axioms contrast_energy
#print axioms sparse_pairs

theorem integrated_pairs (d h : ℝ) (n N : ℕ) :
    crossMean d h n N = ∑ p ∈ range N, ∑ q ∈ (range N).erase p,
      ∫ r in (0:ℝ)..1, cellTerm d h n r p * cellTerm d h n r q := by
  have hc := term_cont d h n
  unfold crossMean cross
  rw [intervalIntegral.integral_finset_sum]
  · apply sum_congr rfl
    intro p _
    exact intervalIntegral.integral_finset_sum (fun q _ =>
      ((hc p).mul (hc q)).intervalIntegrable _ _)
  · intro p _
    exact (continuous_finset_sum _ (fun q _ => (hc p).mul (hc q))).intervalIntegrable _ _

open Filter

def UpperSubexp (h : ℝ) (u : ℕ → ℝ) :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ ∀ᶠ n : ℕ in atTop, u n ≤ C * Real.exp (ε*h*n)

theorem linear_subexp {h : ℝ} (hh : 0 < h) {u : ℕ → ℝ} {A B : ℝ}
    (ha : 0 ≤ A) (hb : 0 ≤ B) (hl : ∀ n, u n ≤ A + B*n) : UpperSubexp h u := by
  intro ε he
  have hp := mul_pos he hh
  refine ⟨A+B/(ε*h),by positivity,Eventually.of_forall fun n => ?_⟩
  have ht : 0 ≤ ε*h*n := by positivity
  have h1 := Real.one_le_exp_iff.mpr ht
  have h2 := Real.add_one_le_exp (ε*h*n)
  rw [add_mul]
  apply (hl n).trans
  apply add_le_add (le_mul_of_one_le_right ha h1)
  calc
    _ = B / (ε*h) * (ε*h*n) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (by positivity)

/-- Once the diagonal is controlled only a one-sided bound on the ordered sum is needed. -/
theorem cross_iff {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (N : ℕ → ℕ)
    (hn : ∀ n, Real.exp (cell h n 1 + 2*d) < N n)
    (hb : UpperSubexp h (fun n => diagMean d h n (N n))) :
    Subexp h (contrast d) ↔ UpperSubexp h (fun n => crossMean d h n (N n)) := by
  constructor
  · intro he ε hp
    obtain ⟨C,hC,hEv⟩ := he ε hp
    refine ⟨C,hC,?_⟩
    filter_upwards [hEv] with n hu
    rw [contrast_energy hd hh n (hn n)] at hu
    have hg : 0 ≤ diagMean d h n (N n) :=
      intervalIntegral.integral_nonneg zero_le_one fun _ _ => sum_nonneg (fun _ _ => sq_nonneg _)
    exact (le_add_of_nonneg_left hg).trans hu
  · intro he ε hp
    obtain ⟨C,hC,hc⟩ := he ε hp
    obtain ⟨B,hB,hdg⟩ := hb ε hp
    refine ⟨B+C,add_nonneg hB hC,?_⟩
    filter_upwards [hc,hdg] with n hu hv
    rw [contrast_energy hd hh n (hn n),add_mul]
    exact add_le_add hv hu

#print axioms integrated_pairs
#print axioms linear_subexp
#print axioms cross_iff



def cutoff (d h : ℝ) (n : ℕ) := ⌊Real.exp (cell h n 1 + 2*d)⌋₊ + 1
def cap (d : ℝ) := 1/(2*d) + Real.cosh (d/4)^2 * (1/d)

lemma cutoff_gt (d h : ℝ) (n : ℕ) : Real.exp (cell h n 1 + 2*d) < cutoff d h n := by
  unfold cutoff
  push_cast
  exact Nat.lt_floor_add_one _

lemma tent_bound {b : ℝ} (hb : 0 < b) (x : ℝ) :
    |max 0 (b-|x|) / b^2| ≤ 1/b := by
  rw [abs_of_nonneg (by positivity : 0 ≤ max 0 (b-|x|) / b^2)]
  apply le_trans (div_le_div_of_nonneg_right (max_le hb.le (sub_le_self _ (abs_nonneg x))) (sq_nonneg b))
  exact le_of_eq (by field_simp)

lemma term_square {d t l u : ℝ} (hd : 0 < d) (hl : l ≤ t-2*d)
    (hu : t+2*d ≤ u) (p : ℕ) :
    signedTerm d p t ^2 ≤ (u*cap d)^2 / Real.exp l := by
  unfold signedTerm
  split
  next hp =>
    by_cases hx : 2*d ≤ |t-Real.log p|
    · have h1 : 2*d - |t-Real.log p| ≤ 0 := by linarith
      have h2 : d - |t-Real.log p| ≤ 0 := by linarith
      simp only [primeTerm,max_eq_left h1,max_eq_left h2,zero_div,mul_zero,sub_zero,ne_eq,
        OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow]
      positivity
    have hlog := abs_lt.mp (lt_of_not_ge hx)
    have hp' : 0 < (p:ℝ) := by exact_mod_cast hp.pos
    have hlow : Real.exp l ≤ p := by
      rw [← Real.exp_log hp']
      apply Real.exp_le_exp.mpr
      linarith
    have hm : |vm p| ≤ u := by
      have hpos : 0 ≤ Real.log p := Real.log_nonneg (by exact_mod_cast hp.one_le)
      have hv : 0 ≤ u := by linarith
      unfold vm
      rw [hp.minFac_eq]
      split <;> simp [abs_of_nonneg hpos] <;> linarith
    let x := t-Real.log p
    let K := fun b : ℝ => max 0 (b-|x|)/b^2
    have hk : |K (2*d) - Real.cosh (d/4)^2 * K d| ≤ cap d := by
      apply (abs_sub _ _).trans
      rw [abs_mul,abs_of_nonneg (sq_nonneg (Real.cosh (d/4)))]
      exact add_le_add (tent_bound (by positivity : 0 < 2*d) x)
        (mul_le_mul_of_nonneg_left (tent_bound hd x) (sq_nonneg _))
    have he := mul_le_mul hm hk (abs_nonneg _) (le_trans (abs_nonneg _) hm)
    rw [← abs_mul] at he
    have hs := pow_le_pow_left₀ (abs_nonneg _) he 2
    rw [sq_abs] at hs
    change (vm p / Real.sqrt p * K (2*d) - Real.cosh (d/4)^2 * (vm p / Real.sqrt p * K d))^2 ≤ _
    rw [show vm p / Real.sqrt p * K (2*d) - Real.cosh (d/4)^2 * (vm p / Real.sqrt p * K d) =
        vm p * (K (2*d) - Real.cosh (d/4)^2 * K d) / Real.sqrt p by ring,
      div_pow,Real.sq_sqrt hp'.le]
    exact div_le_div₀ (sq_nonneg _) hs (Real.exp_pos _) hlow
  · simp only [ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow]
    positivity

theorem diag_bound {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) :
    diagMean d h n (cutoff d h n) ≤
      2 * Real.exp (h+4*d) * ((cell h n 1 + 2*d)*cap d)^2 := by
  let u := cell h n 1 + 2*d
  let l := h*n-2*d
  let M := (u*cap d)^2 / Real.exp l
  let N := cutoff d h n
  have hN : (N:ℝ) ≤ 2*Real.exp u := by
    have hu : 0 ≤ u := by unfold u cell; positivity
    change ((⌊Real.exp u⌋₊+1:ℕ):ℝ) ≤ _
    push_cast
    linarith [Nat.floor_le (Real.exp_pos u).le,Real.one_le_exp_iff.mpr hu]
  have hi : Continuous (fun r => diagonal (range N) (cellTerm d h n r)) := by
    unfold diagonal
    exact continuous_finset_sum _ (fun p _ => (term_cont d h n p).pow 2)
  refine (intervalIntegral.integral_mono_on zero_le_one (hi.intervalIntegrable _ _)
    (intervalIntegrable_const (c := (N:ℝ)*M)) (fun r hr => ?_)).trans ?_
  · have hl : l ≤ cell h n r - 2*d := by unfold l cell; nlinarith [hr.1]
    have hu : cell h n r + 2*d ≤ u := by unfold u cell; nlinarith [hr.2]
    have he := sum_le_sum (s := range N) (fun p _ => term_square hd hl hu p)
    rw [sum_const,card_range,nsmul_eq_mul] at he
    exact he
  · simp only [intervalIntegral.integral_const,sub_zero,one_smul]
    refine (mul_le_mul_of_nonneg_right hN (by unfold M; positivity : 0 ≤ M)).trans ?_
    have he : u = (h+4*d)+l := by unfold u l cell; ring
    change 2*Real.exp u * ((u*cap d)^2 / Real.exp l) ≤ 2*Real.exp (h+4*d)*(u*cap d)^2
    rw [show Real.exp u = Real.exp (h+4*d)*Real.exp l by rw [← Real.exp_add,← he]]
    exact le_of_eq (by field_simp)

#print axioms diag_bound

theorem diagonal_subexp {d h : ℝ} (hd : 0 < d) (hh : 0 < h) :
    UpperSubexp h (fun n => diagMean d h n (cutoff d h n)) := by
  intro ε he
  have hp : 0 ≤ cap d := by unfold cap; positivity
  obtain ⟨C,hC,hb⟩ := linear_subexp (u := fun n => (cell h n 1 + 2*d)*cap d)
    (A := (h+2*d)*cap d) (B := h*cap d) hh (by positivity) (by positivity)
    (fun n => le_of_eq (by unfold cell; ring)) (ε/2) (half_pos he)
  refine ⟨2 * Real.exp (h+4*d) * C^2, by positivity, ?_⟩
  filter_upwards [hb] with n hn
  refine (diag_bound hd hh n).trans ?_
  have hu := pow_le_pow_left₀ (by unfold cell; positivity : 0 ≤ (cell h n 1 + 2*d)*cap d) hn 2
  rw [mul_pow C, pow_two (Real.exp _), ← Real.exp_add,
    show ε / 2 * h * n + ε / 2 * h * n = ε*h*n by ring] at hu
  rw [mul_assoc (2 * Real.exp (h+4*d))]
  exact mul_le_mul_of_nonneg_left hu (by positivity)

/-- Unconditional arithmetic reduction, no zero or contour assumptions. -/
theorem prime_cross_criterion {d h : ℝ} (hd : 0 < d) (hh : 0 < h) :
    Subexp h (contrast d) ↔ UpperSubexp h (fun n => crossMean d h n (cutoff d h n)) :=
  cross_iff hd hh (cutoff d h) (cutoff_gt d h) (diagonal_subexp hd hh)

#print axioms diagonal_subexp
#print axioms prime_cross_criterion
def orderedMean (d h : ℝ) (n : ℕ) := crossMean d h n (cutoff d h n)
def sameMean (d h : ℝ) (n : ℕ) := diagMean d h n (cutoff d h n)

/-- An eventual sign alone suffices for the subexponential estimate. -/
theorem sign_suffices {d h : ℝ} (hd : 0 < d) (hh : 0 < h)
    (hs : ∀ᶠ n in atTop, orderedMean d h n ≤ 0) : Subexp h (contrast d) := by
  apply (prime_cross_criterion hd hh).mpr
  intro ε _
  refine ⟨0, le_rfl, ?_⟩
  filter_upwards [hs] with n hn
  rw [zero_mul]
  exact hn

/-- The converse uses diagonal divergence, proved by partial summation in the note. -/
theorem sign_of_bounded {d h : ℝ} (hd : 0 < d) (hh : 0 < h)
    (he : Controlled h (contrast d)) (hg : Tendsto (sameMean d h) atTop atTop) :
    ∀ᶠ n in atTop, orderedMean d h n < 0 := by
  obtain ⟨_,B,_,hb⟩ := he
  filter_upwards [hg.eventually (eventually_gt_atTop B)] with n hn
  have heq : energy h (contrast d) n = sameMean d h n + orderedMean d h n :=
    contrast_energy hd hh n (cutoff_gt d h n)
  linarith [hb n]

#print axioms sign_suffices
#print axioms sign_of_bounded

/-- Split each ordered product before integrating over offsets. -/
def sector (σ : ℝ) (s : Finset ℕ) (v : ℕ → ℝ) :=
  ∑ p ∈ s, ∑ q ∈ s.erase p, max 0 (σ * (v p * v q))

def sectorMean (σ d h : ℝ) (n : ℕ) :=
  ∫ r in (0:ℝ)..1, sector σ (range (cutoff d h n)) (cellTerm d h n r)

theorem sector_split (d h : ℝ) (n : ℕ) :
    orderedMean d h n = sectorMean 1 d h n - sectorMean (-1) d h n := by
  have hc (σ : ℝ) : Continuous (fun r =>
      sector σ (range (cutoff d h n)) (cellTerm d h n r)) := by
    unfold sector
    exact continuous_finset_sum _ (fun p _ => continuous_finset_sum _ (fun q _ =>
      continuous_const.max (continuous_const.mul ((term_cont d h n p).mul (term_cont d h n q)))))
  rw [orderedMean, crossMean, sectorMean, sectorMean,
    ← intervalIntegral.integral_sub ((hc 1).intervalIntegrable _ _) ((hc (-1)).intervalIntegrable _ _)]
  apply intervalIntegral.integral_congr
  intro r _
  unfold cross sector
  dsimp only
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro p _
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro q _
  simp only [one_mul, neg_one_mul]
  generalize cellTerm d h n r p * cellTerm d h n r q = x
  rcases le_total 0 x with hx | hx
  · rw [max_eq_right hx, max_eq_left (neg_nonpos.mpr hx), sub_zero]
  · rw [max_eq_left hx, max_eq_right (neg_nonneg.mpr hx), zero_sub, neg_neg]

/-- Only the fine prime sum occurs in this three-point expression. -/
def fineResidual (d t : ℝ) :=
  primes d (t+d) + primes d (t-d) - (4 * calibration d - 2) * primes d t

theorem fine_identity {d : ℝ} (hd : 0 < d) (t : ℝ) :
    fineResidual d t = 4 * contrast d t := by
  have he := congrFun (primes_refine (m := 2) (by decide) hd) t
  norm_num [average,pairs,sum_range_succ] at he
  unfold fineResidual contrast
  rw [he]
  ring

theorem dominance_iff_fine {d h : ℝ} (hd : 0 < d) (hh : 0 < h) (n : ℕ) :
    sectorMean 1 d h n ≤ sectorMean (-1) d h n ↔
      energy h (fineResidual d) n ≤ 16 * sameMean d h n := by
  have he : energy h (fineResidual d) n = 16 * energy h (contrast d) n := by
    unfold energy
    rw [← intervalIntegral.integral_const_mul]
    apply intervalIntegral.integral_congr
    intro r _
    simp only [fine_identity hd, norm_mul, mul_pow]
    norm_num
  have heq : energy h (contrast d) n = sameMean d h n + orderedMean d h n :=
    contrast_energy hd hh n (cutoff_gt d h n)
  rw [he, heq, sector_split]
  constructor <;> intro ha <;> linarith

theorem dominance_suffices {d h : ℝ} (hd : 0 < d) (hh : 0 < h)
    (hs : ∀ᶠ n in atTop, sectorMean 1 d h n ≤ sectorMean (-1) d h n) :
    Subexp h (contrast d) := by
  apply sign_suffices hd hh
  filter_upwards [hs] with n hn
  rw [sector_split]
  exact sub_nonpos.mpr hn

/-- Two distinct constant channels obey every refinement, including composition. -/
lemma flat_average {m : ℕ} (hm : 0 < m) (d : ℝ) (b : ℂ) :
    average m d (fun _ => b) = fun _ => b := by
  funext t
  simp only [average, pairs, sum_const, card_range, nsmul_eq_mul]
  have hn : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  field_simp

def flatContrast (d : ℝ) (p : ℕ) : ℝ :=
  ((p:ℝ)+1) - Real.cosh (d/4)^2 * ((p:ℝ)+1)

theorem flat_obstruction {d : ℝ} (hd : 0 < d) :
    (∀ m n : ℕ, 0 < m → 0 < n → ∀ u : ℝ, ∀ b : ℂ,
      average m (n*u) (average n u (fun _ => b)) =
        average (m*n) u (fun _ => b)) ∧
    (∀ _h : ℝ, ∀ _n : ℕ,
      (∫ _r in (0:ℝ)..1, sector (-1) (range 2) (flatContrast d)) <
      (∫ _r in (0:ℝ)..1, sector 1 (range 2) (flatContrast d))) := by
  constructor
  · intro m n hm hn u b
    rw [flat_average hn, flat_average hm, flat_average (Nat.mul_pos hm hn)]
  · intro _ _
    have hc : 1 < Real.cosh (d/4) := Real.one_lt_cosh.mpr (by positivity)
    have hs : 1 < Real.cosh (d/4)^2 := by nlinarith
    have hp : 0 < flatContrast d 0 * flatContrast d 1 := by
      apply mul_pos_of_neg_of_neg <;> norm_num [flatContrast] <;>
        linarith [le_abs_self (Real.cosh (d/4))]
    have hq := hp
    rw [mul_comm] at hq
    norm_num [sector, show range 2 = ({0,1} : Finset ℕ) by decide,
      max_eq_left (neg_nonpos.mpr hp.le), max_eq_left (neg_nonpos.mpr hq.le),
      max_eq_right hp.le, max_eq_right hq.le]
    linarith

#print axioms sector_split
#print axioms fine_identity
#print axioms dominance_iff_fine
#print axioms dominance_suffices
#print axioms flat_obstruction
end Theorem11.Energy
