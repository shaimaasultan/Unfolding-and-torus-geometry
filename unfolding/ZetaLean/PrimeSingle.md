# The single translated prime difference

[Lean proofs](PrimeSingle.lean) · [Finite checks](check_prime_single.py) · [Reciprocal factorization](PrimeCorrelation.md)

Fix $d=1/(4a)>0$ and $h=2d$. Use the full prime sum $P_d$, the pole $M_d$ and $F_d=M_d-P_d$ from [PrimeRefinement.md](PrimeRefinement.md). Write $p=e^{d/2}$ and $q=1/p$. The function **outgoing** in Lean is

$$
V(t)=pP_d(t)-P_d(t+d)=F_d(t+d)-pF_d(t).
$$

For the mean on $[nh,(n+1)h]$ and the original signed diagonal $A_n$ from [PrimeCrossTerms.md](PrimeCrossTerms.md), the proposed **vTest** is

$$
B_n=\langle |V(t)|^2+e^{-d}|V(t-d)|^2\rangle_n\le 8A_n
\quad\text{for all sufficiently large }n.
$$

**single_window** verifies the exact shifted term using $U(t)=qV(t-d)$. The two terms are nonnegative. Each fine cell $k=2n$ or $2n+1$ therefore has mean square of $V$ at most $2B_n\le16A_n$ once the test holds. The unconditional polynomial diagonal estimate gives **v_subexp_of_test**. No zero or contour assumptions enter this implication.

## What survives the reciprocal difference?

For a centered exponent $z=\rho-1/2$, the translated difference acts on $e^{zt}$ by multiplication by $e^{dz}-p$. It kills the pole mode $z=1/2$. For every $0<\Re z<1/2$,

$$
|e^{dz}|=e^{d\Re z}<p,\qquad
W_d(z)(e^{dz}-p)\ne0.
$$

**v_detects** proves this without any hypothesis on the zero set. **v_mass** and **v_modes** justify taking the difference through the spectral sum under the contour inputs. The resulting coefficient is $m_\rho W_d(z)(e^{dz}-p)$. **v_control** shows that the translated difference preserves bounded fine-cell energy, so the controlled tail and higher powers stay controlled.

## Assumptions in the two directions

The Lean input **ContourData d m** includes positive width, the open strip for the nontrivial zeros, positive multiplicities, weighted summability and a bounded-energy remainder after subtracting the spectral sum from the all-power discrepancy. The additional input **Controlled d (higherPowers d)** includes continuity and bounded fine-cell energy. See [ArithmeticEnergy.md](ArithmeticEnergy.md) for the paper arguments. Those inputs remain explicit in Lean.

* **v_implies_rh** and **v_test_implies_rh**. Under those two inputs, even subexponential fine-cell energy of $V$ forces RH. Given a right-hand exponent $z$, damp by $e^{-bt}$ with $b=\Re z/2>0$. The damped signal has bounded energy, yet its shifted exponent still has positive real part. The existing **no_right_pole** theorem forces its coefficient to vanish, contradicting **v_detects**. Reflection then gives the critical line. No diagonal lower bound is needed.
* **v_control_iff_rh** and **v_subexp_iff_rh**. Under the same inputs RH gives bounded fine-cell energy of $V$, hence subexponential energy. These two criteria each characterize RH under the stated inputs.
* **v_test_of_control**. If every fine-cell energy of $V$ is at most $M$, subdivision gives $B_n\le(1+e^{-d})M$ for $n\ge1$. The extra condition $A_n\to\infty$ now gives the eventual test. The diagonal asymptotic is derived on paper in [PrimeCrossTerms.md](PrimeCrossTerms.md).
* **v_test_iff_rh** combines the directions. Its diagonal divergence hypothesis is used only for RH implying the test.

This proves a conditional equivalence. The eventual inequality for the full sequence remains open.

## Why reciprocal symmetry alone falls short

The sparse prime construction in [PrimeCrossTerms.md](PrimeCrossTerms.md) also obstructs this particular inequality. Keep the same subset at every refinement and compute its own diagonal. The individual pole cancellations and $U=qV(t-d)$ still hold. For that subset the signed energy satisfies

$$
A_n+\text{ordered cross term}=\langle |U-V|^2\rangle_n/16\le B_n/8.
$$

The isolated close pairs give a strictly positive ordered cross term on arbitrarily late cells. Hence $B_n>8A_n$ on those cells. This paper argument rules out deduction solely from the translation and refinement identities. The subset lacks the full prime distribution.

## Numerical check

Run the linked Python script with NumPy. It uses the prime sieve and piecewise affine integration in [check_prime_correlation.py](check_prime_correlation.py). The comparison tolerance is $10^{-9}$ on $B_n/8-A_n$.

| Width $h$ | Tested indices | Last observed failure | Subsequent tested indices passing |
|---|---|---:|---|
| $1/\pi$ | 0–44 | 6 | 7–44 |
| 0.2 | 0–70 | 23 | 24–70 |
| 0.4 | 0–35 | 5 | 6–35 |
| 0.6 | 0–23 | 0 | 1–23 |

For the six-prime subset at $h=1/\pi$, the failures occurred on cells 13–15, 27–29 and 42–44. These finite floating-point checks do not identify a permanent cutoff.
