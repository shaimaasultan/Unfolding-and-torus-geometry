# What survives normalization in equation (5.6)?

A zero of the quotient can carry measurable information in its first-order limit. For the compact window in Lemma 19, the ordinary residue of the spectral integrand is zero. For a pair of surviving residues in the [signed level-six model](ResidueLock.md), a common normalization leaves their relative angle unchanged. These statements address different assumptions.

## 1. A spatial input chosen independently of the zeros

Use §5.2 and equation (5.6) on p. 22 of Shaimaa Said Soltan's *A Kernel-Lattice Criterion Equivalent to the Riemann Hypothesis*. Take the compact support in Lemma 19 on p. 25 literally. Write

$$
F(s)=\widehat A_a(s)=\int_0^1 A_a(x)e^{-isx}\,dx,\qquad
L(s)=\xi'(s)/\xi(s),\qquad Q(s)=F(s)/L(s).
$$

Here $Q$ denotes the spectral quotient to distinguish it from the spatial product $N_a D_a$. Choose $A_a$ before using $L$. The contour construction involving $L$ would require a separate independence argument. The Lean proof needs only continuity of the spatial input on the finite window. For a noncompact input the same local argument applies wherever the transform extends continuously. Decay on the real axis alone requires a separate convergence check for complex frequencies.

At any xi zero $\rho$ of multiplicity $m>0$, the limit of $(s-\rho)L(s)$ is $m$. Thus

$$
Q(s)=(s-\rho)\frac{F(s)}{(s-\rho)L(s)},\qquad
\boxed{Q(\rho)=0,\quad mQ'(\rho)=F(\rho)}
$$

for the continuous extension. This corrects the limit following the expansion in Lemma 19. Even at a simple zero the factor $s-\rho$ remains. A real spatial function also needs an extension before one can evaluate $A_a(\rho)$.

The integrand $L(s)Q(s)e^{isx}$ has zero residue there. Its regular value after continuation can still be nonzero. In particular, replacing $Q(\rho)$ by $Q'(\rho)$ in a residue sum would require a new contour argument. For a general numerator $B$ with $\lim_{s\to\rho}(s-\rho)B(s)=\alpha$, the quotient instead has limit $\alpha/m$. A nonzero weight requires a nonzero pole coefficient. Defining $B=L H$ supplies one when $H(\rho)\ne0$ but uses the very logarithmic derivative one wanted to recover independently.

Lean proves these statements in [ZetaLean.lean](ZetaLean.lean) via `window_ratio_at_zero`, `window_mode_residue` and `meromorphic_restore`.

### Measuring the mode as the pole is approached

The pole belongs to $L$. No assigned value at the pole enters the following measurement. For real $x$, keep the Fourier phase from the paper and extract the leading coefficient of the quotient on a punctured neighborhood,

$$
M_\rho(x)=\lim_{s\to\rho}\frac{Q(s)e^{isx}}{s-\rho}
=\frac{F(\rho)}{m}e^{i\rho x}.
$$

This is a proposed refinement of the limit in Lemma 19. For a simple zero it gives exactly $F(\rho)$ at $x=0$. For any multiplicity the transform is recovered as $mM_\rho(0)$. No equality with a separate spatial value $A_a(\rho)$ has been assumed. This observation is different from the centered moment $M(s)$ below.

Write $\rho=\sigma+i t$. If $F(\rho)\ne0$, then $|M_\rho(x)|=|F(\rho)/m|e^{-tx}$, so

$$
\boxed{t=\log\frac{|M_\rho(0)|}{|M_\rho(1)|}.}
$$

The Lean theorems `pole_observation`, `mode_height` and `window_height_from_limits` prove the punctured limit and the height formula. The latter takes a nonzero transform as an explicit hypothesis. The result applies to one isolated mode, even if $\sigma\ne 1/2$. Taking magnitudes loses the real-part phase. It therefore supplies no proof of alignment. The oscillation in $x$ has angular frequency $\sigma$ under the paper's $e^{isx}$ convention.

The numerical test below recovers $14.13472514173469379$ from the two samples along both approach directions. This checks the measurement law at a supplied zero. Locating the pole independently or separating one mode in a sum is another problem. If the transform vanishes there too, this first-order observation cannot give the height.

## 2. What happens if both residue channels are required?

Now add the local identification in `ratio56Near` that $Q$ equals the centered derivative transform $H$ of the signed level-six kernel. This is an additional hypothesis. With $y=(\rho-1/2)^2$, $U=mM(\rho)$ and $M$ the centered moment of $J$, the [residue calculation](ResidueLock.md) gives

$$
\alpha=-yU/2,\qquad \beta=(y-1/4)U/4.
$$

Here $\beta$ belongs to the specific $\Lambda'/\Lambda$ remainder in that calculation. At a nonreal zero $y\ne0$. For the compact numerator $\alpha=0$, so $U=0$ and $\beta=0$ as well. Lean proves this conditional implication in `window_both_silent`. The compact input alone says nothing about the separate remainder without this identification.

## 3. Distinguishing oscillation from alignment

For a nonzero $\alpha$ the weighted sum $\alpha+2\beta=-U/8$ cannot vanish. Normalize by that sum. This is a diagnostic defined from the residues, separate from the spatial normalization $N_a$.

$$
D=\frac{\alpha}{\alpha+2\beta}=4(\rho-1/2)^2,\qquad
\Im D=\frac{2\Im(\alpha\overline\beta)}{|\alpha+2\beta|^2}
=8(\Re\rho-1/2)\Im\rho.
$$

The first and last formulas follow from `normalized_residue_pair` and `normalized_residue_56`. The middle expression follows by multiplying by the conjugate denominator. The multiplicity and the entire oscillating common factor cancel. A nonreal zero with both residues present therefore needs an independent reason for $D$ to be real.

For any nonzero common complex multiplier $c$, the ratio stays fixed and the skew changes by $|c|^2$. In particular, a simultaneous sign flip cannot reverse the skew. If the initial skew is nonzero and the scaled skew tends to zero, both scaled squared magnitudes tend to zero by `skew_decay_suppresses_both`. This applies to a fixed pair under common scaling. A spatial modification that changes the two channels differently needs its own transform calculation. If the skew itself changes sign across refinements, measure the two channels separately and check whether the same factor really multiplies both.

## 4. Reproducible test

Run [check_independent.py](check_independent.py) with Python and mpmath from the workspace root.

    python -B ZetaLean/check_independent.py

As a trial spatial input use $A_a(x)=-J'(\pi(x-1/2))/2$ on the window with $J(u)=\cos^2 u\sin(6u)/6$. It has midpoint value $-1/2$. This choice tests the [signed normalization](SixCellTest.md) without assuming the paper uniquely determines $A_a$ or that $Q=H$.

At $\rho\approx1/2+14.1347251417i$, the numerical transform is about $274.23686-188.50355i$. For a real step $h=10^{-24}$ the quotient magnitude is about $3.33\cdot10^{-22}$ and $|Q(\rho+h)/h-F(\rho)|$ is about $5.93\cdot10^{-22}$. An imaginary step of the same size gives comparable errors. This is a numerical simple-zero check. The Lean argument allows any multiplicity.

At the algebraic probe $w=1/4+i$ with $U_j=(-1)^je^{ij}/j$, the skew is $-1/(64j^2)$ while $D=-3.75-2i$ for every positive $j$. Both amplitudes decay. This probe makes no claim that $w$ is a zeta zero.

## 5. Measuring the real part under successive refinements

For the isolated limit above put $b=F(\rho)/m$ where $m$ is the multiplicity, and write $M_\rho(x)=b e^{i\rho x}$. Keep the same input and pole at each subdivision. In the strip $0<\sigma=\Re\rho<1$, the centered phase is unambiguous for $0<x\le1$. For $b\ne0$ the principal argument of $e^{-ix/2}M_\rho(x)\overline{M_\rho(0)}$ is $(\sigma-1/2)x$, since its absolute angle is less than $1/2$ radian. Lean uses the equivalent test for alignment without an argument function or division,

$$
T(x)=\Im\left(e^{-ix/2}M_\rho(x)\overline{M_\rho(0)}\right)
= |b|^2 e^{-t x}\sin((\sigma-1/2)x).
$$

Thus $T(x)=0$ at **one positive separation** in this range exactly when $\sigma=1/2$. The factor $|b|^2$ preserves both samples and removes the initial phase. The theorems `phase_test_formula`, `phase_test_lock` and `window_phase_from_limits` give the formula, equivalence and connection to the first-order limit in (5.6). Nonvanishing of $F(\rho)$ remains a hypothesis.

### Subdividing a cell

Adjacent nodes $(j+r)/(2a)$ have separation $d=1/(2a)$, independent of $r$. At $a=\pi/2$ this gives $d=1/\pi$. At the first binary subdivision the separation is $d/2$. These are separations in the Fourier variable $x$ when sampled on the spatial lattice. The half-angle $\pi/4$ belongs to the kernel calibration. It does not replace the Fourier phase.

For any real separation $d$ write $D_\rho(d)=e^{i(\rho-1/2)d}$. For positive integers $p,q$,

$$
[D_\rho(d/(pq))^q]^p=D_\rho(d),\qquad
D_\rho(d)D_{1-\rho}(d)=1.
$$

These are `phase_refine`, `phase_refine_twice` and `phase_reciprocal`. They hold for **every** complex parameter. The theorem `phase_refinement_counterexample` uses the probe $1/4+i$ from `reflected_pair_not_lock`. It satisfies both the original reciprocal phase law and the centered Fourier reciprocal law. Its test is nonzero at every $x=1/p$ for every nonzero amplitude. The probe tests the logical strength of the phase laws alone. It is neither a claimed zeta zero nor a construction satisfying every arithmetic hypothesis of the paper.

### A rate test for normalization

A small value on a fine lattice is inconclusive because $T(0)=0$ for every $\rho$. Lean proves in `phase_test_slope` that

$$
T'(0)=|b|^2(\sigma-1/2).
$$

Consequently for fixed $d>0$ and $b\ne0$ the derivative gives

$$
\lim_{p\to\infty}\frac{p\,T(d/p)}{d\,|M_\rho(0)|^2}=\sigma-\tfrac12.
$$

This last sequence formula follows by taking the difference quotient along $d/p$. The Lean theorem proves the derivative. For the next step one would need an independent estimate $T(d/p)=o(1/p)$ at each actual zero with nonzero amplitude. A bound proportional to $1/p$ holds even off the line. If the input changes with the refinement, control the amplitude separately or divide by its squared magnitude at each step.

The [numerical check](check_independent.py) tests the supplied first zero and probes $1/4+i$ and $3/4+i$. With $d=1$, $b=2-3i$ and a million subdivisions, the two probes give raw values near $\mp3.25\cdot10^{-6}$ and scaled values near $\mp0.24999975$. Their sum cancels although neither probe locks individually.
