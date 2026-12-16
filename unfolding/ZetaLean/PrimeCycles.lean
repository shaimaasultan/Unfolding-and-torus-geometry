import GammaCells
import Mathlib.Analysis.Fourier.AddCircle

/-! Integer cycles and the newly entering prime energies. -/
noncomputable section
open Filter MeasureTheory AddCircle
namespace Theorem11.Energy

def cycleCoeff (f : ℝ → ℂ) (k : ℤ) :=
  fourierCoeff (AddCircle.liftIoc (1:ℝ) 0 f) k

theorem cycle_integral (f : ℝ → ℂ) (k : ℤ) :
    cycleCoeff f k = ∫ r in (0:ℝ)..1, fourier (-k) (r : UnitAddCircle) * f r := by
  rw [cycleCoeff, fourierCoeff_eq_intervalIntegral _ _ 0, div_one,one_smul,zero_add]
  apply intervalIntegral.integral_congr_ae
  filter_upwards with r hr
  rw [Set.uIoc_of_le zero_le_one] at hr
  rw [liftIoc_coe_apply (by simpa using hr : r ∈ Set.Ioc (0:ℝ) (0+1)),smul_eq_mul]

theorem cycle_parseval {f : ℝ → ℂ} (hf : Continuous f) :
    HasSum (fun k : ℤ => ‖cycleCoeff f k‖^2) (∫ r in (0:ℝ)..1, ‖f r‖^2) := by
  let g := AddCircle.liftIoc (1:ℝ) 0 f
  have hm : Measurable g := hf.measurable.comp
    (measurable_subtype_coe.comp (AddCircle.measurableEquivIoc 1 0).measurable)
  obtain ⟨C,hC⟩ := (isCompact_Icc (a := (0:ℝ)) (b := 0+1)).exists_bound_of_continuousOn
    hf.continuousOn
  have hg : MemLp g 2 haarAddCircle := by
    apply MemLp.of_bound hm.aestronglyMeasurable C
    filter_upwards with x
    exact hC _ (Set.Ioc_subset_Icc_self (AddCircle.equivIoc (1:ℝ) 0 x).property)
  let G := hg.toLp g
  have he (k : ℤ) : cycleCoeff f k = fourierCoeff G k := by
    unfold cycleCoeff fourierCoeff
    apply integral_congr_ae
    filter_upwards [hg.coeFn_toLp] with x hx
    rw [show G x = g x from hx]
  simp_rw [he]
  have hs : Summable (fun k : ℤ => ‖fourierCoeff G k‖^2) := by
    simp_rw [← fourierBasis_repr]
    simpa using Memℓp.summable (p := 2) (by simp) (fourierBasis.repr G).property
  rw [hs.hasSum_iff, tsum_sq_fourierCoeff]
  have hv : (volume : Measure UnitAddCircle) = haarAddCircle := by
    rw [AddCircle.volume_eq_smul_haarAddCircle]
    simp
  trans ∫ x : UnitAddCircle, ‖g x‖^2 ∂haarAddCircle
  · apply integral_congr_ae
    filter_upwards [hg.coeFn_toLp] with x hx
    rw [show G x = g x from hx]
  rw [← hv, ← AddCircle.intervalIntegral_preimage 1 0, zero_add]
  apply intervalIntegral.integral_congr_ae
  filter_upwards with r hr
  rw [Set.uIoc_of_le zero_le_one] at hr
  dsimp only [g]
  rw [liftIoc_coe_apply (by simpa using hr : r ∈ Set.Ioc (0:ℝ) (0+1))]

def vProfile (d : ℝ) (j : ℕ) (r : ℝ) := outgoing d (cell d j r)
def cyclePower (d : ℝ) (n : ℕ) (k : ℤ) :=
  ((1+overlap d)*‖cycleCoeff (vProfile d (2*n)) k‖^2 +
    ‖cycleCoeff (vProfile d (2*n+1)) k‖^2)/2

theorem fine_parseval (d : ℝ) (j : ℕ) :
    HasSum (fun k => ‖cycleCoeff (vProfile d j) k‖^2) (vFine d j) := by
  apply cycle_parseval
  have hc := v_cont d
  unfold vProfile cell
  fun_prop

theorem fresh_parseval (d : ℝ) (n : ℕ) : HasSum (cyclePower d n) (fresh d n) := by
  exact (((fine_parseval d (2*n)).mul_left (1+overlap d)).add
    (fine_parseval d (2*n+1))).div_const 2

theorem cycle_nonneg (d : ℝ) (n : ℕ) (k : ℤ) : 0 ≤ cyclePower d n k := by
  unfold cyclePower overlap
  positivity

theorem cycle_lower (d : ℝ) (n : ℕ) (S : Finset ℤ) :
    ∑ k ∈ S, cyclePower d n k ≤ fresh d n :=
  (fresh_parseval d n).summable.sum_le_tsum S (fun i _ => cycle_nonneg d n i)
    |>.trans_eq (fresh_parseval d n).tsum_eq

#print axioms cycle_integral
#print axioms cycle_parseval
#print axioms fine_parseval
#print axioms fresh_parseval
#print axioms cycle_lower

/-- Use the original full-window phase on each normalized fine-cell offset. -/
theorem cycle_carrier {a L : ℝ} {k : ℕ} (hk : L*(2*a) = k*Real.pi) (r : ℝ) :
    Complex.exp (-2*Complex.I*L*phase2 a r) =
      (-1:ℂ)^k * fourier (-(k:ℤ)) (r : UnitAddCircle) := by
  have hc : (L:ℂ)*(2*a) = (k:ℂ)*Real.pi := by exact_mod_cast hk
  rw [fourier_coe_apply, ← Complex.exp_pi_mul_I, ← Complex.exp_nat_mul, ← Complex.exp_add]
  unfold phase2
  push_cast
  congr 1
  linear_combination (1-2*(r:ℂ))*Complex.I*hc

theorem cycle_projection {a L : ℝ} {k : ℕ} (hk : L*(2*a) = k*Real.pi) (f : ℝ → ℂ) :
    (∫ r in (0:ℝ)..1, Complex.exp (-2*Complex.I*L*phase2 a r) * f r) =
      (-1:ℂ)^k * cycleCoeff f k := by
  rw [cycle_integral,← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro r _
  dsimp only
  rw [cycle_carrier hk,mul_assoc]

theorem projection_power {a L : ℝ} {k : ℕ} (hk : L*(2*a) = k*Real.pi) (f : ℝ → ℂ) :
    ‖∫ r in (0:ℝ)..1, Complex.exp (-2*Complex.I*L*phase2 a r) * f r‖^2 =
      ‖cycleCoeff f k‖^2 := by
  rw [cycle_projection hk,norm_mul,norm_pow]
  simp

theorem constant_cycle (f : ℝ → ℂ) :
    cycleCoeff f 0 = ∫ r in (0:ℝ)..1, f r := by
  simp [cycle_integral]

theorem cycle_bound_iff (d : ℝ) (n : ℕ) (C : ℝ) :
    fresh d n ≤ C ↔ ∀ S : Finset ℤ, ∑ k ∈ S, cyclePower d n k ≤ C := by
  constructor
  · exact fun h S => (cycle_lower d n S).trans h
  · intro h
    rw [← (fresh_parseval d n).tsum_eq]
    exact (fresh_parseval d n).summable.tsum_le_of_sum_le h

theorem cycle_drift {d δ : ℝ} (hd : 0 < d) (hδ : 0 < δ)
    (hc : ∀ᶠ n : ℕ in atTop, ∀ S : Finset ℤ, ∑ k ∈ S, cyclePower d (n+1) k ≤
      8*(cellA d (n+1) - overlap d * cellA d n) - δ) : vTest d := by
  apply drift_suffices hd hδ
  filter_upwards [hc] with n hn
  exact (le_sub_iff_add_le.mp ((cycle_bound_iff _ _ _).mpr hn))

def allCyclesBound (d : ℝ) : Prop :=
  ∃ C : ℝ, ∀ n : ℕ, ∀ S : Finset ℤ, ∑ k ∈ S, cyclePower d n k ≤ C

theorem all_cycles_iff_fresh (d : ℝ) : allCyclesBound d ↔ FreshBound d := by
  unfold allCyclesBound FreshBound
  simp_rw [cycle_bound_iff]

theorem all_cycles_iff_rh {d : ℝ} {m : ZeroPoint → ℕ}
    (D : ContourData d m) (hg : Controlled d (higherPowers d)) :
    allCyclesBound d ↔ RiemannHypothesis :=
  (all_cycles_iff_fresh d).trans (fresh_iff_rh D hg)

#print axioms cycle_carrier
#print axioms cycle_projection
#print axioms projection_power
#print axioms constant_cycle
#print axioms cycle_bound_iff
#print axioms cycle_drift
#print axioms all_cycles_iff_fresh
#print axioms all_cycles_iff_rh
open Finset

def cycleBand (d : ℝ) (n K : ℕ) :=
  ∑ k ∈ Icc (-(K:ℤ)) (K:ℤ), cyclePower d n k

theorem band_step (d : ℝ) (n j : ℕ) :
    cycleBand d n (j+1) = cycleBand d n j +
      (cyclePower d n ((j:ℤ)+1) + cyclePower d n (-((j:ℤ)+1))) := by
  let S := Icc (-(j:ℤ)) (j:ℤ)
  have he : Icc (-((j+1:ℕ):ℤ)) ((j+1:ℕ):ℤ) =
      insert ((j:ℤ)+1) (insert (-((j:ℤ)+1)) S) := by
    ext k
    simp only [S, mem_Icc, mem_insert]
    omega
  have h1 : (j:ℤ)+1 ∉ insert (-((j:ℤ)+1)) S := by
    simp only [S,mem_insert,mem_Icc]; omega
  have h2 : -((j:ℤ)+1) ∉ S := by simp only [S,mem_Icc]; omega
  unfold cycleBand
  rw [he,sum_insert h1,sum_insert h2]
  unfold S
  ring

/-- Paired tail bound, with j starting at the last included frequency. -/
def CycleTail (d : ℝ) (n K : ℕ) (b : ℝ) : Prop :=
  ∀ j : ℕ, K ≤ j →
    cyclePower d n ((j:ℤ)+1) + cyclePower d n (-((j:ℤ)+1)) ≤ b/((j:ℝ)+1)^2

theorem band_upper {d b : ℝ} {n K : ℕ} (hk : 0 < K) (hb : 0 ≤ b)
    (ht : CycleTail d n K b) : fresh d n ≤ cycleBand d n K + b/K := by
  have hu (j : ℕ) (hj : K ≤ j) :
      cycleBand d n j + b/j ≤ cycleBand d n K + b/K := by
    induction j, hj using Nat.le_induction with
    | base => exact le_rfl
    | succ j hj ih =>
      have hp : (0:ℝ) < j := by exact_mod_cast (lt_of_lt_of_le hk hj)
      have ha : b/((j:ℝ)+1)^2 + b/((j:ℝ)+1) ≤ b/j := by
        field_simp
        linarith
      rw [band_step,Nat.cast_succ]
      linarith [ht j hj]
  apply (cycle_bound_iff _ _ _).mpr
  intro S
  obtain ⟨j,hj,hsub⟩ : ∃ j : ℕ, K ≤ j ∧ S ⊆ Icc (-(j:ℤ)) (j:ℤ) := by
    induction S using Finset.induction_on with
    | empty => exact ⟨K,le_rfl,empty_subset _⟩
    | @insert i S _ ih =>
      obtain ⟨j,hj,hs⟩ := ih
      refine ⟨j+i.natAbs,by omega,?_⟩
      intro k hm
      rw [mem_Icc]
      rcases mem_insert.mp hm with rfl | h
      · omega
      · have := mem_Icc.mp (hs h)
        omega
  refine (sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => cycle_nonneg d n i)).trans ?_
  exact (le_add_of_nonneg_right (by positivity : 0 ≤ b/(j:ℝ))).trans (hu j hj)

theorem finite_cycle_drift {d δ : ℝ} (hd : 0 < d) (hδ : 0 < δ)
    (hc : ∀ᶠ n : ℕ in atTop, ∃ K : ℕ, ∃ b : ℝ, 0 < K ∧ 0 ≤ b ∧ CycleTail d (n+1) K b ∧
      cycleBand d (n+1) K + b/K + δ ≤ 8*(cellA d (n+1)-overlap d*cellA d n)) : vTest d := by
  apply drift_suffices hd hδ
  filter_upwards [hc] with n hn
  obtain ⟨K,b,hK,hb,ht,hm⟩ := hn
  linarith [band_upper hK hb ht]

#print axioms band_step
#print axioms band_upper
#print axioms finite_cycle_drift

/-- The common endpoint term cancels on comparing frequency-scaled coefficients.
    The slope-jump estimate supplying this input is derived in PrimeCycles.md. -/
def JumpComparison (f : ℝ → ℂ) (K : ℕ) (D : ℝ) : Prop :=
  ∀ j : ℕ, K ≤ j → ∀ σ : ℤ, σ = 1 ∨ σ = -1 →
    ‖((j:ℂ)+1) * cycleCoeff f (σ*((j:ℤ)+1)) -
      (K:ℂ) * cycleCoeff f (σ*(K:ℤ))‖ ≤ 2*D/K

lemma jump_sq {f : ℝ → ℂ} {K j : ℕ} {D : ℝ} (hc : JumpComparison f K D)
    (hj : K ≤ j) {σ : ℤ} (hs : σ = 1 ∨ σ = -1) :
    ((j:ℝ)+1)^2 * ‖cycleCoeff f (σ*((j:ℤ)+1))‖^2 ≤
    2*(K:ℝ)^2 * ‖cycleCoeff f (σ*(K:ℤ))‖^2 + 8*(D/K)^2 := by
  have he := (norm_le_norm_sub_add ((j+1:ℂ)*cycleCoeff f (σ*((j:ℤ)+1)))
    ((K:ℂ)*cycleCoeff f (σ*(K:ℤ)))).trans (add_le_add (hc j hj σ hs) le_rfl)
  rw [norm_mul,norm_mul,Complex.norm_natCast,show ‖(j:ℂ)+1‖ = (j:ℝ)+1 by
    rw [← Nat.cast_succ,Complex.norm_natCast,Nat.cast_succ]] at he
  have hx0 := norm_nonneg (cycleCoeff f (σ*((j:ℤ)+1)))
  generalize ‖cycleCoeff f (σ*((j:ℤ)+1))‖ = x at he hx0 ⊢
  generalize ‖cycleCoeff f (σ*(K:ℤ))‖ = y at he ⊢
  rw [mul_div_assoc] at he
  have hx : 0 ≤ (j+1:ℝ)*x := by positivity
  nlinarith [pow_le_pow_left₀ hx he 2, sq_nonneg (2*(D/K)-(K:ℝ)*y)]

def edgePower (d : ℝ) (n K : ℕ) :=
  cyclePower d n (K:ℤ) + cyclePower d n (-(K:ℤ))

theorem jump_tail {d U V : ℝ} {n K : ℕ}
    (hu : JumpComparison (vProfile d (2*n)) K U)
    (hv : JumpComparison (vProfile d (2*n+1)) K V) :
    CycleTail d n K (2*(K:ℝ)^2*edgePower d n K +
      8*((1+overlap d)*(U/K)^2+(V/K)^2)) := by
  intro j hj
  have h1 := jump_sq hu hj (σ := 1) (Or.inl rfl)
  have h2 := jump_sq hu hj (σ := -1) (Or.inr rfl)
  have h3 := jump_sq hv hj (σ := 1) (Or.inl rfl)
  have h4 := jump_sq hv hj (σ := -1) (Or.inr rfl)
  simp only [one_mul,neg_one_mul] at h1 h2 h3 h4
  apply (le_div_iff₀ (by positivity : 0 < ((j:ℝ)+1)^2)).mpr
  have hp : 0 ≤ 1+overlap d := by unfold overlap; positivity
  unfold edgePower cyclePower
  linarith only [mul_le_mul_of_nonneg_left (add_le_add h1 h2) hp, h3,h4]

theorem jump_upper {d U V : ℝ} {n K : ℕ} (hk : 0 < K)
    (hu : JumpComparison (vProfile d (2*n)) K U)
    (hv : JumpComparison (vProfile d (2*n+1)) K V) :
    fresh d n ≤ cycleBand d n K + 2*K*edgePower d n K +
      8*((1+overlap d)*U^2+V^2)/(K:ℝ)^3 := by
  have hp : 0 ≤ edgePower d n K := add_nonneg (cycle_nonneg _ _ _) (cycle_nonneg _ _ _)
  have ho : 0 < overlap d := Real.exp_pos _
  refine (band_upper hk (by positivity) (jump_tail hu hv)).trans_eq ?_
  field_simp
  ring

#print axioms jump_sq
#print axioms jump_tail
#print axioms jump_upper

/-- An upper bound for the new energy at each destination gives a lower
    bound for the accumulated margin. Individual steps may have negative margin. -/
def cycleMargin (d : ℝ) (U : ℕ → ℝ) (N : ℕ) :=
  ∑ j ∈ range N, overlap d ^ (N-1-j) *
    (8*(cellA d (j+1)-overlap d*cellA d j) - U (j+1))

theorem lower_cycle_margin {d : ℝ} {U : ℕ → ℝ}
    (hu : ∀ n : ℕ, fresh d (n+1) ≤ U (n+1)) (N : ℕ) :
    cycleMargin d U N ≤ weightedMargin d N := by
  unfold cycleMargin weightedMargin shiftMargin
  have hp : 0 < overlap d := Real.exp_pos _
  exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left
    (sub_le_sub_left (hu j) _) (by positivity)

theorem weighted_cycle_test {d : ℝ} {K : ℕ → ℕ} {b : ℕ → ℝ}
    (hk : ∀ n, 0 < K (n+1)) (hb : ∀ n, 0 ≤ b (n+1))
    (ht : ∀ n, CycleTail d (n+1) (K (n+1)) (b (n+1)))
    (hw : ∀ᶠ N : ℕ in atTop, overlap d ^ N * (cellB d 0 - 8*cellA d 0) ≤
      cycleMargin d (fun j => cycleBand d j (K j) + b j / K j) N) : vTest d := by
  apply weighted_suffices
  filter_upwards [hw] with N hN
  exact hN.trans (lower_cycle_margin (U := fun j => cycleBand d j (K j) + b j / K j)
    (fun n => band_upper (hk n) (hb n) (ht n)) N)

#print axioms lower_cycle_margin
#print axioms weighted_cycle_test

lemma band_block (d : ℝ) (n M m : ℕ) :
    cycleBand d n (M+m) = cycleBand d n M +
      ∑ j ∈ range m, edgePower d n (M+j+1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [← Nat.add_assoc, band_step, ih, sum_range_succ, edgePower]
    push_cast
    ring

theorem small_edge (d : ℝ) (n : ℕ) {M : ℕ} (hm : 0 < M) :
    ∃ K : ℕ, M < K ∧ K ≤ 2*M ∧
      (M:ℝ)*edgePower d n K ≤ cycleBand d n (2*M) := by
  by_contra! h
  have he : (∑ _j ∈ range M, cycleBand d n (2*M)) <
      ∑ j ∈ range M, (M:ℝ)*edgePower d n (M+j+1) := by
    apply sum_lt_sum_of_nonempty (nonempty_range_iff.mpr hm.ne')
    intro j hj
    have := mem_range.mp hj
    exact h _ (by omega) (by omega)
  rw [sum_const,card_range,nsmul_eq_mul,← mul_sum] at he
  have hx := lt_of_mul_lt_mul_left he (Nat.cast_nonneg M)
  have hp : 0 ≤ cycleBand d n M := sum_nonneg (fun k _ => cycle_nonneg d n k)
  rw [show 2*M = M+M by omega,band_block] at hx
  linarith

/-- A fixed finite band controls the entire power, given the explicit
    slope comparison for the two profiles. No endpoint matching is required. -/
theorem finite_reduction {d U V : ℝ} {n M : ℕ} (hm : 0 < M)
    (hu : ∀ K, M < K → K ≤ 2*M → JumpComparison (vProfile d (2*n)) K U)
    (hv : ∀ K, M < K → K ≤ 2*M → JumpComparison (vProfile d (2*n+1)) K V) :
    fresh d n ≤ 5*cycleBand d n (2*M) +
      8*((1+overlap d)*U^2+V^2)/(M:ℝ)^3 := by
  obtain ⟨K,hk,hk',he⟩ := small_edge d n hm
  have hp : 0 ≤ edgePower d n K := add_nonneg (cycle_nonneg _ _ _) (cycle_nonneg _ _ _)
  have ha : cycleBand d n K ≤ cycleBand d n (2*M) := by
    unfold cycleBand
    apply sum_le_sum_of_subset_of_nonneg _ (fun k _ _ => cycle_nonneg _ _ _)
    intro k h
    rw [mem_Icc] at h ⊢
    omega
  have hb : (K:ℝ) ≤ 2*M := by exact_mod_cast hk'
  have ho : 0 < overlap d := Real.exp_pos _
  refine (jump_upper (hm.trans hk) (hu K hk hk') (hv K hk hk')).trans (add_le_add ?_ ?_)
  · linarith [mul_le_mul_of_nonneg_right hb hp]
  · apply div_le_div_of_nonneg_left (by positivity) (by positivity)
    exact pow_le_pow_left₀ (by positivity) (by exact_mod_cast hk.le) 3

#print axioms band_block
#print axioms small_edge
#print axioms finite_reduction
end Theorem11.Energy
