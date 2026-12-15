# Half-angle calibration and successive cell remainders

[Cell recurrence](PrimeShift.lean) · [Calibration bridge](GammaCells.lean) · [Numerical check](check_gamma_cells.py)

## What the calibration determines

On $0<a<\pi$ fix $t=\Gamma(a)=\cot^2(a/2)+\cot(a/2)$. The original [ZetaLean.lean](ZetaLean.lean) defines this by **height** and its inverse by **principal**. For $t>0$ put

$$
c(t)=\frac{\sqrt{1+4t}-1}{2},\qquad a(t)=2\arctan(1/c(t)),\qquad
d(t)=\frac{1}{4a(t)},\qquad \lambda(t)=e^{-d(t)}.
$$

Then $h=2d$ and $h(n+r)=(n+r)/(2a)$, checked by **gamma_lattice**. Lean proves $0<\lambda<1$ and that $\lambda$ decreases strictly with $t$. This compares different calibrated widths. At a fixed $a$ the coefficient stays constant as $n$ changes. No assumption that $t$ is a zero height is used.

If one also inserts the phase $e^{it/(2a)}$ at a cell shift, **gamma_unit** and **gamma_shift_energy** show that this rotation preserves the squared norm. We do not assume that the actual prime error on one cell is a rotation of its predecessor.

## Exact overlap

Use the full prime sum of [PrimeSingle.md](PrimeSingle.md) and define

$$
V_d(x)=e^{d/2}P_d(x)-P_d(x+d),\qquad
E_j=\frac1d\int_{jd}^{(j+1)d}|V_d(x)|^2\,dx.
$$

The [invariant remainder](PrimeLoss.md) is
$B_n=\langle |V_d(x)|^2+\lambda |V_d(x-d)|^2\rangle_n$
on $[2nd,2(n+1)d]$. Splitting both integrals at their midpoints gives

$$
B_{n+1}=\frac{\lambda E_{2n+1}+(1+\lambda)E_{2n+2}+E_{2n+3}}2.
$$

Write $H_n=E_{2n+1}/2$ and $F_j=((1+\lambda)E_{2j}+E_{2j+1})/2$. Here $F_j$ denotes an energy contribution indexed by a cell. Lean calls it **fresh**. The names **carried** and **cellB** refer to $H_n$ and $B_n$. Theorems **next_cell**, **carried_le**, **next_upper** and **gamma_next** give, for all $n\ge0$,

$$
B_{n+1}=\lambda H_n+F_{n+1}
=\lambda B_n+F_{n+1}-\lambda(B_n-H_n)
\le\lambda B_n+F_{n+1}.
$$

Only one fine-cell energy is shared. Dropping the nonnegative contribution $\lambda(B_n-H_n)$ weakens the upper estimate. The exact criterion is $F_{n+1}\le8A_{n+1}-\lambda H_n$ where $A_n$ is the [original signed diagonal](PrimeCrossTerms.md).

## Two sufficient tests independent of RH

Define excess $X_n=B_n-8A_n$ and the margin on transition $n\to n+1$ by

$$
m_n=8(A_{n+1}-\lambda A_n)-F_{n+1}.
$$

We have $X_{n+1}\le\lambda X_n-m_n$.

1. **drift_suffices**. If $m_n\ge\delta$ eventually for a fixed $\delta>0$, a positive excess drops by at least $\delta$ per step until it is nonpositive. The inequality then keeps it nonpositive.
2. **weighted_excess** and **weighted_suffices**. For every $N$,
   $$
   X_N\le\lambda^N X_0-\sum_{j=0}^{N-1}\lambda^{N-1-j}m_j.
   $$
   Thus the weighted sum exceeding or equaling $\lambda^N X_0$ for every sufficiently large $N$ suffices. This allows negative individual margins. The test is sufficient and can fail even on cells where the original bound holds.

Both implications are unconditional. Neither proves that actual prime energies meet its hypothesis. For instance, the algebraic overlap relation alone allows $E_j=2^j$, $A_n=n+1$ and the resulting exponentially growing $B_n$ for any $0<\lambda<1$. This abstract example only tests the recurrence. For an arithmetic obstruction to using the refinement identities alone, the [sparse subset argument](PrimeSingle.md) also preserves the same calibration and cell overlap. It changes the prime distribution.

## Strength of the missing estimate

**fresh_iff_control** proves that a uniform upper bound for $F_j$ is equivalent to bounded fine-cell energy of $V_d$ with continuity. Each $E_k$ belongs to an even-odd pair and is at most twice the corresponding $F_j$. Conversely a bound $E_k\le C$ gives $F_j\le(2+\lambda)C/2$.

With **ContourData** and controlled higher powers, **fresh_iff_rh** and **gamma_drift_implies_rh** show why controlling the new prime contribution is substantive. Under those inputs a uniform bound on $F_j$ is equivalent to RH, and an eventual fixed positive margin implies RH. For the converse in **gamma_drift_iff_rh** the extra premise is $A_{n+1}-\lambda A_n\to\infty$. This follows on paper from the earlier diagonal asymptotic $A_n=I_d h(n+1/2)+o(1)$ with $I_d>0$ and $1-\lambda>0$. The forward proof uses no such premise.

## Numerical comparison

Run the linked Python script with NumPy. The calibration values were selected as simple parameters, without consulting a zero table. Fine energies use the complete sieve through the largest required log endpoint. The script checks the recurrence against the separate two-offset calculation and verifies the weighted sum against its recursive update. The following are floating-point observations, with cell 0 included.

| $\Gamma(a)$ | $\lambda$ | Last cell tested | Last failure of $B_n\le8A_n$ | Last nonpositive margin, destination | Last failure of weighted test |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.884367 | 62 | 13 | 56 | 40 |
| 2 | 0.852864 | 44 | 6 | 25 | 20 |
| 6 | 0.763684 | 25 | 0 | none | 0 |
| 12 | 0.678073 | 16 | none | none | none |

At $a=\pi/2$ the half-angle is $\pi/4$, $\Gamma(a)=2$, $h=1/\pi$ and $\lambda=e^{-1/(2\pi)}$. The transition into cell 25 has margin $-0.240427$, but the weighted upper bound on $X_{25}$ is $-15.247800$. The measured $B_{25}=13.959683$ lies below $8A_{25}=67.179630$. This is a concrete case where positive earlier margins offset a negative one. The finite tests do not establish a permanent cutoff.
