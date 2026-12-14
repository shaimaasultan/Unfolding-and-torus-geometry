import ArithmeticGrowth
import Mathlib.Tactic.LinearCombination

/-! Exact refinement of the triangular discrepancy, without spectral hypotheses. -/
noncomputable section
open Finset
namespace Theorem11.Energy

def delta (d : ℝ) (f : ℝ → ℂ) (t : ℝ) := f (t+d) - f t
def second (d : ℝ) (f : ℝ → ℂ) (t : ℝ) := f (t+d) - 2*f t + f (t-d)
def pairs (m : ℕ) (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :=
  ∑ i ∈ range m, ∑ j ∈ range m, f (t + i*d - j*d)

lemma telescope (m : ℕ) (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :
    (∑ i ∈ range m, delta d f (t + i*d)) = delta (m*d) f t := by
  induction m with
  | zero => simp [delta]
  | succ m ih =>
    rw [sum_range_succ, ih]
    unfold delta
    push_cast
    ring_nf

theorem second_pairs (m : ℕ) (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :
    pairs m d (second d f) t = second (m*d) f t := by
  have aux (x : ℝ) :
      (∑ j ∈ range m, second d f (x-j*d)) = -delta (m*(-d)) (delta d f) x := by
    rw [← telescope, ← sum_neg_distrib]
    apply sum_congr rfl
    intro j _
    unfold second delta
    ring_nf
  unfold pairs
  simp_rw [aux]
  rw [sum_neg_distrib]
  have swap (x : ℝ) : delta (m*(-d)) (delta d f) x =
      delta d (delta (m*(-d)) f) x := by unfold delta; ring_nf
  simp_rw [swap]
  rw [telescope]
  unfold delta second
  ring_nf

theorem nested_pairs (m n : ℕ) (d : ℝ) (f : ℝ → ℂ) :
    pairs m (n*d) (pairs n d (second d f)) = pairs (m*n) d (second d f) := by
  rw [show pairs n d (second d f) = second (n*d) f from funext (second_pairs n d f)]
  funext t
  rw [second_pairs, second_pairs, Nat.cast_mul, mul_assoc]

def hinge (p : ℕ) (t : ℝ) := vm p / Real.sqrt p * max 0 (t-Real.log p)
def primePrimitive (t : ℝ) : ℝ := ∑' p : ℕ, if Nat.Prime p then hinge p t else 0
def primitive (t : ℝ) : ℂ := 4 * Complex.exp (t/2) - (primePrimitive t : ℂ)

lemma hinge_second {d : ℝ} (hd : 0 < d) (x : ℝ) :
    max 0 (x+d) - 2*max 0 x + max 0 (x-d) = max 0 (d-|x|) := by
  rcases le_total 0 x with h | h
  · rw [abs_of_nonneg h, max_eq_right (by linarith : 0 ≤ x+d), max_eq_right h]
    rcases le_total x d with h' | h'
    · rw [max_eq_left (by linarith : x-d ≤ 0),max_eq_right (by linarith : 0 ≤ d-x)]
      ring
    · rw [max_eq_right (by linarith : 0 ≤ x-d),max_eq_left (by linarith : d-x ≤ 0)]
      ring
  · rw [abs_of_nonpos h, max_eq_left h, max_eq_left (by linarith : x-d ≤ 0)]
    rw [show d - -x = x+d by ring]
    ring

lemma primitive_finite {t : ℝ} {N : ℕ} (hn : Real.exp t < N) :
    primePrimitive t = ∑ p ∈ range N, if Nat.Prime p then hinge p t else 0 := by
  apply tsum_eq_sum
  intro i hi
  have hi' : N ≤ i := le_of_not_gt (by simpa using hi)
  have hl : Real.exp t < i := hn.trans_le (by exact_mod_cast hi')
  have ht := (Real.log_le_iff_le_exp ((Real.exp_pos _).trans hl)).not.mpr (not_le.mpr hl)
  simp [hinge,max_eq_left (by linarith : t - Real.log i ≤ 0)]

lemma prime_second {d : ℝ} (hd : 0 < d) (t : ℝ) {N : ℕ} (hn : Real.exp (t+d) < N) :
    primePrimitive (t+d) - 2*primePrimitive t + primePrimitive (t-d) =
      d^2 * ∑ i ∈ range N, if Nat.Prime i then primeTerm d i t else 0 := by
  have hl : Real.exp t < N := (Real.exp_lt_exp.mpr (by linarith : t < t+d)).trans hn
  have hr : Real.exp (t-d) < N := (Real.exp_lt_exp.mpr (by linarith : t-d < t)).trans hl
  rw [primitive_finite hn, primitive_finite hl, primitive_finite hr,
    mul_sum,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  by_cases hp : Nat.Prime i
  · simp only [if_pos hp,hinge,primeTerm, ← hinge_second hd (t-Real.log i),
      show t+d-Real.log i = t-Real.log i+d by ring,
      show t-d-Real.log i = t-Real.log i-d by ring]
    field_simp
  · simp [hp]

lemma pole_second {d : ℝ} (hd : 0 < d) (t : ℝ) :
    4*Complex.exp (((t+d : ℝ) : ℂ)/2) - 2*(4*Complex.exp ((t:ℂ)/2)) +
      4*Complex.exp (((t-d : ℝ) : ℂ)/2) =
        (d:ℂ)^2 * (weight d (1/2) * (Real.exp (t/2) : ℂ)) := by
  have hd' : (d:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hd.ne'
  rw [weight, if_neg (by norm_num),Complex.sinh,Complex.ofReal_exp]
  push_cast
  rw [show ((t:ℂ)+d)/2 = t/2 + d/4 + d/4 by ring,
      show ((t:ℂ)-d)/2 = t/2 + -(d/4) + -(d/4) by ring,
      show (d:ℂ)*(1/2)/2 = d/4 by ring]
  simp only [Complex.exp_add,Complex.exp_neg]
  have he := Complex.exp_ne_zero ((d:ℂ)/4)
  field_simp
  ring

theorem primitive_second {d : ℝ} (hd : 0 < d) (t : ℝ) :
    second d primitive t = (d:ℂ)^2 * primeOnly d t := by
  obtain ⟨N,hn⟩ := exists_nat_gt (Real.exp (t+d))
  rw [primeOnly_finite hn]
  have hp := congrArg Complex.ofReal (prime_second hd t hn)
  simp only [Complex.ofReal_sub, Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_pow, Complex.ofReal_ofNat] at hp
  unfold second primitive
  linear_combination (pole_second hd t) - hp

#print axioms primitive_second
#print axioms nested_pairs

def average (m : ℕ) (d : ℝ) (f : ℝ → ℂ) (t : ℝ) :=
  pairs m d f t / (m:ℂ)^2

lemma pairs_mul (m : ℕ) (d : ℝ) (c : ℂ) (f : ℝ → ℂ) (t : ℝ) :
    pairs m d (fun x => c*f x) t = c * pairs m d f t := by
  unfold pairs
  simp only [mul_sum]

/-- A fixed triangular window is exactly a translated average of the finer ones. -/
theorem prime_refine {m : ℕ} (hm : 0 < m) {d : ℝ} (hd : 0 < d) :
    primeOnly (m*d) = average m d (primeOnly d) := by
  funext t
  have he := second_pairs m d primitive t
  rw [primitive_second (by positivity : 0 < m*d),
    show second d primitive = fun x => (d:ℂ)^2 * primeOnly d x from funext (primitive_second hd),
    pairs_mul,Complex.ofReal_mul,Complex.ofReal_natCast,mul_pow] at he
  have hn : (m:ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  have hn' : (d:ℂ)^2 ≠ 0 := pow_ne_zero _ (Complex.ofReal_ne_zero.mpr hd.ne')
  unfold average
  apply (eq_div_iff (pow_ne_zero _ hn)).mpr
  apply mul_left_cancel₀ hn'
  rw [he]
  ring

/-- The average of level n averages reproduces the level mn average. -/
theorem prime_successive {m n : ℕ} (hm : 0 < m) (hn : 0 < n) {d : ℝ} (hd : 0 < d) :
    average m (n*d) (average n d (primeOnly d)) = average (m*n) d (primeOnly d) := by
  rw [← prime_refine hn hd, ← prime_refine hm (by positivity : 0 < n*d),
    ← prime_refine (Nat.mul_pos hm hn) hd, Nat.cast_mul, mul_assoc]

theorem prime_dyadic {d : ℝ} (hd : 0 < d) (t : ℝ) :
    primeOnly (2*d) t = (primeOnly d (t-d) + 2*primeOnly d t + primeOnly d (t+d))/4 := by
  have he := congrFun (prime_refine (m := 2) (by decide) hd) t
  norm_num [average,pairs,sum_range_succ] at he
  rw [he]
  ring

def calibration (d : ℝ) := Complex.cosh (d/4)^2
def pole (d t : ℝ) := weight d (1/2) * (Real.exp (t/2) : ℂ)
def primes (d t : ℝ) := pole d t - primeOnly d t
def contrast (d t : ℝ) := primes (2*d) t - calibration d * primes d t

lemma weight_double (d : ℝ) (z : ℂ) :
    weight (2*d) z = Complex.cosh (d*z/2)^2 * weight d z := by
  by_cases hz : z = 0
  · simp [hz,weight]
  rw [weight,weight,if_neg hz,if_neg hz,Complex.ofReal_mul, Complex.ofReal_ofNat,
    show (2:ℂ)*d*z/2 = 2*(d*z/2) by ring,Complex.sinh_two_mul]
  rw [mul_assoc,mul_div_mul_left _ _ (by norm_num : (2:ℂ) ≠ 0)]
  ring

theorem contrast_cancel (d t : ℝ) :
    contrast d t = calibration d * primeOnly d t - primeOnly (2*d) t := by
  unfold contrast primes pole calibration
  rw [weight_double, show (d:ℂ)*(1/2)/2 = d/4 by ring]
  ring

lemma sinh_ne_of_re {z : ℂ} (hz : z.re ≠ 0) : Complex.sinh z ≠ 0 := by
  intro he
  rw [Complex.sinh, div_eq_zero_iff] at he
  have hu := congrArg norm (sub_eq_zero.mp (he.resolve_right (by norm_num)))
  rw [Complex.norm_exp, Complex.norm_exp, Complex.neg_re, Real.exp_eq_exp] at hu
  exact hz (by linarith)

/-- The two-scale difference removes the pole, preserving all off-axis modes in the strip. -/
theorem contrast_detects {d : ℝ} (hd : 0 < d) {z : ℂ} (hl : -1/2 < z.re)
    (hr : z.re < 1/2) (hz : z.re ≠ 0) :
    calibration d * weight d z - weight (2*d) z ≠ 0 := by
  let x := (d:ℂ)/4
  let y := (d:ℂ)*z/2
  have hp : (x+y).re ≠ 0 := by
    simp [x,y,Complex.mul_re]
    nlinarith
  have hn : (x-y).re ≠ 0 := by
    simp [x,y,Complex.mul_re]
    nlinarith
  have he : Complex.cosh x^2 - Complex.cosh y^2 =
      Complex.sinh (x+y) * Complex.sinh (x-y) := by
    rw [Complex.sinh_add,Complex.sinh_sub]
    linear_combination (1 + Complex.sinh y^2) * (Complex.cosh_sq_sub_sinh_sq x) -
      (1 + Complex.sinh x^2) * (Complex.cosh_sq_sub_sinh_sq y)
  rw [weight_double,← sub_mul]
  apply mul_ne_zero _ (weight_ne hd hz)
  change Complex.cosh x^2 - Complex.cosh y^2 ≠ 0
  rw [he]
  exact mul_ne_zero (sinh_ne_of_re hp) (sinh_ne_of_re hn)

#print axioms prime_refine
#print axioms prime_successive
#print axioms prime_dyadic
#print axioms contrast_cancel
#print axioms contrast_detects
theorem primes_finite {d t : ℝ} {N : ℕ} (hn : Real.exp (t+d) < N) :
    primes d t = ↑(∑ i ∈ range N, if Nat.Prime i then primeTerm d i t else (0:ℝ)) := by
  rw [primes,pole,primeOnly_finite hn,sub_sub_cancel]

theorem primes_refine {m : ℕ} (hm : 0 < m) {d : ℝ} (hd : 0 < d) :
    primes (m*d) = average m d (primes d) := by
  let f := fun t : ℝ => ((primePrimitive t : ℝ) : ℂ)
  have hs (u : ℝ) (hu : 0 < u) : second u f = fun t => (u:ℂ)^2 * primes u t := by
    funext t
    have hp := primitive_second hu t
    unfold second primitive at hp
    unfold second f primes pole
    linear_combination (pole_second hu t) - hp
  funext t
  have he := second_pairs m d f t
  rw [hs _ (by positivity : 0 < m*d), hs d hd, pairs_mul, Complex.ofReal_mul,
    Complex.ofReal_natCast, mul_pow] at he
  have hn : (m:ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  unfold average
  apply (eq_div_iff (pow_ne_zero _ hn)).mpr
  apply mul_left_cancel₀ (pow_ne_zero 2 (Complex.ofReal_ne_zero.mpr hd.ne'))
  rw [he]
  ring

theorem primes_successive {m n : ℕ} (hm : 0 < m) (hn : 0 < n) {d : ℝ} (hd : 0 < d) :
    average m (n*d) (average n d (primes d)) = average (m*n) d (primes d) := by
  rw [← primes_refine hn hd, ← primes_refine hm (by positivity : 0 < n*d),
    ← primes_refine (Nat.mul_pos hm hn) hd, Nat.cast_mul, mul_assoc]

#print axioms primes_finite
#print axioms primes_refine
#print axioms primes_successive
end Theorem11.Energy
